import json
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))

from finguard.__main__ import build
from finguard.aml import IsolationForest,adjustment,analyze,experiment,metrics,path,split
from finguard.audit import ROLE,import_journal,validate
from finguard.console import inspect_case,review
from finguard.data import canonical,digest,generate,integrate,profile
from finguard.investigation import report,verify,triggers


class Analytics(unittest.TestCase):
    def test_exact_paths(self):
        self.assertEqual(adjustment(2),1)
        self.assertAlmostEqual(adjustment(3),5/3)
        self.assertEqual(path((0,4,1,2),[4]),1)
        self.assertEqual(path((0,4,1,2),[5]),2)

    def test_constant(self):
        self.assertAlmostEqual(IsolationForest().fit([[1]]*50).score([1]),.5)

    def test_outlier(self):
        rows=[[i%10,i%3] for i in range(125)]+[[500,500]]
        self.assertGreater(IsolationForest().fit(rows).score([500,500]),.7)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            IsolationForest().fit([[1],[float("nan")]])

    def test_splits(self):
        ids=list(range(100))
        parts=split(ids,11)
        self.assertEqual(parts,split(reversed(ids),11))
        self.assertEqual(sorted(sum(parts.values(),[])),ids)

    def test_metrics(self):
        m=metrics(dict(a=.9,b=.8,c=.3,d=.1),dict(a=1,b=0,c=1,d=0),.5,k=2)
        self.assertEqual([m[k] for k in ("tp","tn","fp","fn")],[1]*4)
        self.assertAlmostEqual(m["pr_auc_ap"],5/6)
        self.assertEqual(m["roc_auc"],.75)
        self.assertEqual(m["recall_at_k"],.5)

    def test_ties(self):
        m=metrics(dict(a=.5,b=.5),dict(a=0,b=1),.5)
        self.assertEqual(m["roc_auc"],.5)
        self.assertEqual(m["pr_auc_ap"],.5)

    def test_rule_boundary(self):
        self.assertEqual(triggers({"features":[2],"z":3},.5,.5),["Volume","Deviation","Anomaly"])

    def test_features(self):
        rows=[dict(day=f"2026-0{m}-02",payee=str(m),cents=v) for m,v in enumerate([100,100,100,300],1)]
        a=analyze(dict(kyc=[dict(expected_cents=200)],payment=rows))
        self.assertEqual(a["features"],[1.5,3,1,1,1])
        self.assertAlmostEqual(a["z"],200/15)

    def test_english(self):
        for f in ROOT.rglob("*"):
            if f.suffix in {".py",".js",".md",".css",".html",".toml"} and not any(x.startswith(".") for x in f.parts):
                self.assertIsNone(re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\u0400-\u04ff]",f.read_text()),f)


class Feeds(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder=Path(tmp.name)/"sources"
        generate(self.folder,100,73)
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_duplicate(self):
        p=self.folder/"customer.csv"
        p.write_text(p.read_text()+p.read_text().splitlines()[1]+"\n")
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            integrate(self.folder,self.db)

    def test_orphan(self):
        p=self.folder/"payment.csv"
        p.write_text(p.read_text().replace("A-00001","A-99999",1))
        with self.assertRaisesRegex(ValueError,"Orphan"):
            integrate(self.folder,self.db)

    def test_ownership(self):
        p=self.folder/"ownership.json"
        rows=json.loads(p.read_text())
        rows[0]["percentage"]+=1
        p.write_text(canonical(rows))
        with self.assertRaisesRegex(ValueError,"Ownership"):
            integrate(self.folder,self.db)

    def test_missing_field(self):
        p=self.folder/"kyc.json"
        rows=json.loads(p.read_text())
        del rows[0]["expected_cents"]
        p.write_text(canonical(rows))
        with self.assertRaisesRegex(ValueError,"schema"):
            integrate(self.folder,self.db)

    def test_quality(self):
        meta=integrate(self.folder,self.db)
        self.assertGreater(meta["missing"],0)
        self.assertGreater(meta["conflicts"],0)
        with self.assertRaises(ValueError):
            profile(self.db,"unknown")


class Workflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.folder=Path(cls.tmp.name)/"run"
        cls.meta=build(cls.folder)
        cls.evaluation=json.loads((cls.folder/"evaluation.json").read_text())

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        db=sqlite3.connect(self.folder/"bank.sqlite")
        db.backup(self.db)
        db.close()
        self.alert,self.cid=self.db.execute("SELECT id,customer FROM alerts LIMIT 1").fetchone()
        self.item,self.sha,_,_=inspect_case(self.db,self.alert)

    def decide(self,choice="4",role=ROLE,confirmation="REVIEWED"):
        answers=iter(["Test Reviewer",choice,"Test only. Check payment records.",confirmation])
        return review(self.db,self.alert,role,lambda _:next(answers),lambda _:None)

    def test_reproducible(self):
        other=build(Path(self.tmp.name)/"other")
        for key in ("version","artifact","results","alerts"):
            self.assertEqual(self.meta[key],other[key])

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            build(self.folder)

    def test_snapshot(self):
        self.assertEqual(self.meta["counts"]["payment"],9714)
        self.assertEqual(self.meta["alerts"],167)
        self.assertEqual(self.meta["results"]["Isolation Forest"]["tp"],20)
        self.assertEqual(self.meta["results"]["Volume rule"]["fp"],12)

    def test_separation(self):
        test=set(self.evaluation["groups"]["test"])
        labels=json.loads((self.folder/"evaluation_labels.json").read_text())
        x={i:analyze(profile(self.db,i)) for i in labels}
        for cid in test:
            labels[cid]=1-labels[cid]
        model,_,_,run=experiment(x,labels,73)
        self.assertEqual(run["threshold"],self.evaluation["results"]["Isolation Forest"]["threshold"])
        self.assertEqual(json.loads(canonical(model.trees)),json.loads((self.folder/"forest.json").read_text())["trees"])

    def test_all_references(self):
        for cid,raw,sha in self.db.execute("SELECT customer,report,sha FROM alerts"):
            self.assertIn(cid,self.evaluation["groups"]["development"])
            c=json.loads(raw)
            self.assertEqual(digest(c),sha)
            for finding in c["findings"]:
                self.assertTrue(finding["refs"])
                for ref in finding["refs"]+finding["contrary"]:
                    self.assertEqual(self.db.execute("SELECT sha FROM records WHERE id=?",(ref,)).fetchone()[0],c["evidence"][ref]["sha256"])

    def test_semantic_check(self):
        artifact=json.loads((self.folder/"forest.json").read_text())
        model=IsolationForest()
        model.trees,model.size,model.width=artifact["trees"],artifact["size"],5
        args=[model,artifact["median"],artifact["threshold"],self.meta["version"],self.meta["created"]]
        self.assertEqual(verify(self.db,self.item,*args),self.sha)
        self.item["findings"][0]["text"]="An unsupported assertion with valid references."
        with self.assertRaises(ValueError):
            verify(self.db,self.item,*args)

    def test_review_lock(self):
        self.assertEqual(self.decide("5")[1],"Evidence requested")
        self.assertEqual(self.decide()[1],"Decision recorded")
        original,_,events,locked=inspect_case(self.db,self.alert)
        self.assertTrue(locked)
        self.assertEqual(len(events),2)
        self.assertEqual(original,self.item)
        with self.assertRaises(ValueError):
            self.decide()
        with self.assertRaises(ValueError):
            import_journal(self.db,events[:1])

    def test_role(self):
        for role in ("AI","System Administrator","Financial Crime Investigator","Internal Auditor"):
            with self.assertRaises(ValueError):
                self.decide(role=role)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM events").fetchone()[0],0)

    def test_confirmation(self):
        with self.assertRaises(ValueError):
            self.decide(confirmation="NO")

    def test_tamper(self):
        self.decide()
        events=inspect_case(self.db,self.alert)[2]
        events[0]["row"][6]="Changed rationale"
        with self.assertRaises(ValueError):
            validate(events,self.alert,self.sha)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("DELETE FROM events")

    def test_spoofed_role(self):
        self.decide()
        events=inspect_case(self.db,self.alert)[2]
        events[0]["row"][3]="Agent"
        events[0]["sha"]=digest(events[0]["row"])
        with self.assertRaises(ValueError):
            validate(events,self.alert,self.sha)

    def test_source_change(self):
        self.db.execute("UPDATE records SET payload='{}' WHERE customer=?",(self.cid,))
        with self.assertRaises(ValueError):
            self.decide()

    def test_no_outbound_connections(self):
        html=(self.folder/"FinGuard-AI.html").read_text()
        self.assertIn("connect-src 'none'",html)
        self.assertNotIn("https://",html)
        self.assertNotIn("evaluation_labels",html)
        self.assertNotIn("/*APP*/",html)

if __name__=="__main__":
    unittest.main()
