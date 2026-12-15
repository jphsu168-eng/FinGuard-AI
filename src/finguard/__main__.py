import argparse
import json
import sqlite3
from pathlib import Path

from . import VERSION, remediation
from .console import review, inspect_case
from .aml import analyze, experiment, FEATURES, MODEL
from .audit import import_journal, ACTIONS, ROLE
from .data import canonical, digest, generate, integrate, profile, require, utc
from .investigation import report, triggers, verify


def build(folder: Path, n=1000, seed=73):
    folder.mkdir(parents=True,exist_ok=False)
    generate(folder/"sources",n,seed)
    db = sqlite3.connect(folder/"bank.sqlite")
    try:
        meta = integrate(folder/"sources",db)
        ids = [r[0] for r in db.execute("SELECT id FROM records WHERE source='customer' ORDER BY id")]
        features = {cid:analyze(profile(db,cid)) for cid in ids}
        labels = json.loads((folder/"evaluation_labels.json").read_text())
        require(set(features)==set(labels))
        model,center,scores,run = experiment(features,labels,seed)
        artifact = dict(trees=model.trees,median=center,size=model.size,features=FEATURES,
                        version=MODEL,seed=seed,threshold=run["threshold"])
        (folder/"forest.json").write_text(canonical(artifact))
        meta.update(seed=seed,model=MODEL,artifact=digest(artifact),created=utc(),app=VERSION,
                    fit_seconds=run["fit_seconds"],inference_ms=run["inference_ms"],
                    split={k:len(v) for k,v in run["groups"].items()},results=run["results"])
        cases = []
        for cid in run["groups"]["development"]:
            if not triggers(features[cid],scores[cid],run["threshold"]):
                continue
            item = report(profile(db,cid),model,center,run["threshold"],meta["version"],meta["created"])
            sha = verify(db,item,model,center,run["threshold"],meta["version"],meta["created"])
            db.execute("INSERT INTO alerts VALUES(?,?,?,?)",(item["id"],cid,canonical(item),sha))
            cases.append((len(item["flags"]),item["score"],dict(raw=canonical(item),sha=sha)))
        db.commit()
        require(cases,"No development alerts for this seed")
        meta["alerts"]=len(cases)
        (folder/"evaluation.json").write_text(json.dumps(dict(meta,groups=run["groups"]),indent=2))
        ui = Path(__file__).parent/"ui"
        packets = [c[2] for c in sorted(cases,key=lambda c:c[:2],reverse=True)]
        payload = canonical(dict(meta=meta,cases=packets,actions=ACTIONS,role=ROLE,features=FEATURES))
        page = (ui/"index.html").read_text().replace("/*STYLE*/",(ui/"style.css").read_text())
        page = page.replace("/*APP*/",(ui/"controls.js").read_text()+"\n"+(ui/"app.js").read_text()+"\n"+(ui/"actions.js").read_text()).replace("/*DATA*/",payload.replace("<","\\u003c"))
        (folder/"FinGuard-AI.html").write_text(page)
        return meta
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description="FinGuard AI synthetic banking research")
    commands = parser.add_subparsers(dest="command",required=True)
    remediation.register(commands)
    b = commands.add_parser("build")
    b.add_argument("folder",type=Path)
    b.add_argument("--customers",type=int,default=1000)
    b.add_argument("--seed",type=int,default=73)
    a = commands.add_parser("import-review")
    a.add_argument("folder",type=Path)
    a.add_argument("journal",type=Path)
    for name in ("queue","show","review"):
        command = commands.add_parser(name)
        command.add_argument("folder",type=Path)
        if name!="queue":
            command.add_argument("alert")
        if name=="review":
            command.add_argument("--role",required=True)
    args = parser.parse_args()
    if args.command=="build":
        print(json.dumps(build(args.folder,args.customers,args.seed),indent=2))
    else:
        if args.command=="import-review":
            require(args.journal.stat().st_size<=10000000,"Journal too large")
        db = sqlite3.connect((args.folder/"bank.sqlite").resolve().as_uri()+"?mode=rw",uri=True)
        try:
            if args.command in ("kyc", "kyc-event"):
                try:
                    remediation.run(db, args)
                except (ValueError, KeyError, OSError, sqlite3.Error) as error:
                    parser.error(str(error))
            elif args.command=="import-review":
                print(*import_journal(db,json.loads(args.journal.read_text())))
            elif args.command=="queue":
                for row, in db.execute("SELECT report FROM alerts ORDER BY id"):
                    c=json.loads(row)
                    print(c["id"],c["priority"],c["customer"]["name"])
            elif args.command=="show":
                item, sha, events, locked = inspect_case(db,args.alert)
                print(json.dumps(dict(original=item,sha256=sha,journal=events,locked=locked),indent=2))
            else:
                print(*review(db,args.alert,args.role))
        finally:
            db.close()


if __name__=="__main__":
    main()
