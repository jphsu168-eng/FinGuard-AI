"""Offline analyst console. Read the original draft before entering a review."""
import json
import secrets

from .audit import ACTIONS, ROLE, import_journal, validate
from .data import digest, require, utc


def inspect_case(db, alert):
    found = db.execute("SELECT report,sha FROM alerts WHERE id=?",(alert,)).fetchone()
    require(found,"Unknown alert. Run the queue command to list alerts.")
    item = json.loads(found[0])
    require(digest(item)==found[1],"Report integrity failure")
    events = []
    for data, sha in db.execute("SELECT payload,sha FROM events ORDER BY seq"):
        event = json.loads(data)
        require(event["sha"]==sha,"Journal mismatch")
        if event["row"][2]==alert:
            events.append(event)
    locked = validate(events,alert,found[1]) if events else False
    return item, found[1], events, locked


def review(db, alert, role, ask=input, output=print):
    require(role==ROLE,"Only the simulated Compliance Reviewer may record a decision.")
    item,sha,events,locked = inspect_case(db,alert)
    require(not locked,"Decision already recorded")
    output("Synthetic data | Experimental model | Human review required")
    output(json.dumps(item,indent=2))
    output(json.dumps(events,indent=2))
    actor = ask("Reviewer alias (fictional): ").strip()
    for i,action in enumerate(ACTIONS,1):
        output(f"{i}. {action}")
    choice = ask("Select a disposition number: ")
    require(choice in [str(i) for i in range(1,len(ACTIONS)+1)],"Invalid disposition")
    action = ACTIONS[int(choice)-1]
    note = ask("English rationale or correction: ").strip()
    require(ask(f"Confirm {action} after reviewing evidence. Enter REVIEWED: ")=="REVIEWED","Canceled")
    row = [secrets.token_hex(16),utc(),alert,role,action,actor,note,"Evidence reviewed",
           events[-1]["sha"] if events else sha]
    return import_journal(db,events+[dict(row=row,sha=digest(row))])
