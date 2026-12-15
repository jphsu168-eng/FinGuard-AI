"""Verify an offline review journal against an independent SQLite snapshot."""
import json
import re
from datetime import datetime

from .data import canonical, digest, require

ACTIONS = ("Accept assessment","Reject assessment","Correct assessment","Escalate","Request evidence")
ROLE = "Compliance Reviewer"


def validate(events, alert, sha):
    require(isinstance(events,list) and 0 < len(events)<=5000,"Empty or oversized journal")
    prev = sha
    seen = set()
    final = False
    for event in events:
        require(not final,"Decision already recorded")
        row = event["row"]
        require(isinstance(row,list) and len(row)==9 and all(isinstance(x,str) for x in row))
        uid,ts,case,role,action,actor,note,confirmed,parent = row
        require(re.fullmatch(r"[a-f0-9]{32}",uid) and uid not in seen,"Invalid event ID")
        seen.add(uid)
        require(ts.endswith("Z") and datetime.fromisoformat(ts[:-1]),"Invalid timestamp")
        require(parent==prev and alert==case and digest(row)==event["sha"],"Journal integrity failure")
        require(role==ROLE and action in ACTIONS and confirmed=="Evidence reviewed","Authorization failed")
        require(re.fullmatch(r"[A-Za-z][A-Za-z .'-]{1,39}",actor) and len(actor.strip())>=2)
        require(12<=len(note.strip())<=1000 and note.isascii() and note.isprintable(),"Invalid rationale")
        prev = event["sha"]
        final = action!="Request evidence"
    return final


def import_journal(db, events):
    require(isinstance(events,list) and events)
    alert = events[0]["row"][2]
    found = db.execute("SELECT report,sha FROM alerts WHERE id=?",(alert,)).fetchone()
    require(found and digest(json.loads(found[0]))==found[1],"Unknown or corrupted alert")
    item = json.loads(found[0])
    for ref,source in item["evidence"].items():
        row = db.execute("SELECT payload,sha FROM records WHERE id=?",(ref,)).fetchone()
        require(row and digest(json.loads(row[0]))==row[1]==source["sha256"],"Source mismatch")
    final = validate(events, alert, found[1])
    with db:
        db.execute("BEGIN IMMEDIATE")
        existing = [json.loads(r[0]) for r in db.execute("SELECT payload FROM events ORDER BY seq")]
        previous = [e for e in existing if e["row"][2]==alert]
        require(previous==events[:len(previous)],"Journal fork or rollback")
        db.executemany("INSERT INTO events(payload,sha) VALUES(?,?)",
                       [(canonical(e),e["sha"]) for e in events[len(previous):]])
    return alert, "Decision recorded" if final else "Evidence requested"
