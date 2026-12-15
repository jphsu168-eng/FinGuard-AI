"""Regression checks for the independent synthetic KYC queue."""
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from finguard.__main__ import build
from finguard.audit import ROLE
from finguard.remediation import inspect, record


class Remediation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        path = Path(tmp.name) / "run"
        build(path)
        cls.meta = json.loads((path / "evaluation.json").read_text())
        cls.source = sqlite3.connect(path / "bank.sqlite")
        cls.addClassCleanup(cls.source.close)

    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.source.backup(self.db)

    def event(self, action, rev, key="C-00023/documents", role=ROLE, confirm=True, ref=""):
        return record(self.db, self.meta, key, action, "Test Reviewer",
                      "Synthetic evidence reviewed.", role, confirm, ref, rev)

    def test_coverage(self):
        cases, issues, _ = inspect(self.db, self.meta)
        self.assertEqual(len(cases), 96)
        self.assertEqual(sum(not c["alert"] for c in cases.values()), 61)
        self.assertEqual(sum(k.endswith("/name") for k in issues), 29)
        self.assertEqual(sum(k.endswith("/documents") for k in issues), 67)
        self.assertTrue(set(cases) <= set(self.meta["groups"]["development"]))
        self.assertFalse(self.db.execute("SELECT 1 FROM sqlite_master WHERE name='kyc_history'").fetchone())

    def test_lifecycle_preserves_alerts(self):
        alerts = list(self.db.execute("SELECT * FROM alerts ORDER BY id"))
        self.assertEqual(len(alerts), 167)
        self.event("request", 0)
        self.event("receive", 1, ref="SYN-123")
        self.event("resolve", 2)
        self.assertEqual(inspect(self.db, self.meta)[1]["C-00023/documents"]["status"], "Resolved")
        self.event("reopen", 3)
        self.event("escalate", 4)
        self.assertEqual(len(inspect(self.db, self.meta)[1]["C-00023/documents"]["history"]), 5)
        self.assertEqual(alerts, list(self.db.execute("SELECT * FROM alerts ORDER BY id")))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM events").fetchone()[0], 0)

    def test_invalid_events(self):
        for kwargs in [dict(role="Analyst"), dict(confirm=False), dict(key="unknown")]:
            with self.assertRaises(ValueError):
                self.event("request", 0, **kwargs)
        self.event("request", 0)
        for action, rev in [("resolve", 1), ("receive", 1), ("escalate", 0)]:
            with self.assertRaises(ValueError):
                self.event(action, rev)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM kyc_history").fetchone()[0], 1)

    def test_integrity(self):
        self.event("request", 0)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("DELETE FROM kyc_history")
        self.db.execute("DROP TRIGGER kyc_no_UPDATE")
        self.db.execute("UPDATE kyc_history SET sha='changed'")
        with self.assertRaisesRegex(ValueError, "journal mismatch"):
            inspect(self.db, self.meta)

    def test_holdout_and_source_guards(self):
        with self.assertRaisesRegex(ValueError, "customer split"):
            inspect(self.db, dict(self.meta, seed=74))
        self.db.execute("UPDATE records SET sha='changed' WHERE id='K-00022'")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            inspect(self.db, self.meta)
