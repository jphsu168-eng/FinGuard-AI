"""Route development KYC exceptions independently of transaction monitoring."""
import json
import re
from pathlib import Path

from .aml import split
from .audit import ROLE
from .data import canonical, digest, profile, require, utc

TRANSITIONS = {
    "Open": {"request": "Requested", "escalate": "Escalated"},
    "Requested": {"receive": "Received", "escalate": "Escalated"},
    "Received": {"resolve": "Resolved", "request": "Requested", "escalate": "Escalated"},
    "Escalated": {"request": "Requested"},
    "Resolved": {"reopen": "Open"},
}


def queue(db, meta):
    ids = [r[0] for r in db.execute("SELECT id FROM records WHERE source='customer'")]
    groups = split(ids, meta["seed"])
    require(groups == meta["groups"], "Unexpected customer split")
    alerts = dict(db.execute("SELECT customer,id FROM alerts"))
    cases = {}
    for cid in sorted(groups["development"]):
        data = profile(db, cid)
        customer, = data["customer"]
        kyc, = data["kyc"]
        require(customer["id"] == kyc["customer"] == cid, "Customer link mismatch")
        reasons = {}
        if kyc["documents"] != "Complete":
            reasons["documents"] = kyc["documents"]
        if customer["name"] != kyc["name"]:
            reasons["name"] = kyc["name"]
        if reasons:
            cases[cid] = dict(customer=cid, master_name=customer["name"], kyc_id=kyc["id"],
                              alert=alerts.get(cid), rule="KYC-1", reasons=reasons,
                              snapshot=digest([meta["version"], customer, kyc]))
    return cases


def apply(issue, event):
    action = event["action"]
    allowed = TRANSITIONS[issue["status"]]
    require(action in allowed, "Invalid transition from " + issue["status"])
    require(event["role"] == ROLE and event["confirmed"] is True, "Reviewer confirmation required")
    require(re.fullmatch(r"[A-Za-z0-9 ._-]{2,40}", event["alias"].strip()), "Invalid alias")
    require(12 <= len(event["note"].strip()) <= 500, "Rationale must contain 12-500 characters")
    if action == "receive":
        require(re.fullmatch(r"SYN-[A-Za-z0-9_-]{1,48}", event["reference"]),
                "Provide a synthetic evidence reference beginning with SYN-")
    else:
        require(not event["reference"], "Evidence references belong to receive events")
    issue["status"] = allowed[action]
    issue["history"].append(event)


def inspect(db, meta):
    cases = queue(db, meta)
    issues = {}
    for cid, case in cases.items():
        case["issues"] = []
        for reason, value in case.pop("reasons").items():
            key = cid + "/" + reason
            issue = dict(id=key, observed=value, status="Open", history=[])
            issues[key] = issue
            case["issues"].append(issue)
    parent = digest(cases)
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='kyc_history'").fetchone():
        for raw, sha in db.execute("SELECT payload,sha FROM kyc_history ORDER BY seq"):
            event = json.loads(raw)
            require(event["parent"] == parent and digest(event) == sha, "KYC journal mismatch")
            require(event["id"] in issues, "Unknown KYC exception")
            apply(issues[event["id"]], event)
            parent = sha
    return cases, issues, parent


def record(db, meta, key, action, alias, note, role, confirmed, reference, revision):
    with db:
        db.execute("BEGIN IMMEDIATE")
        _, issues, parent = inspect(db, meta)
        require(key in issues, "Unknown KYC exception")
        issue = issues[key]
        require(len(issue["history"]) == revision, "Stale revision. Read the case again.")
        event = dict(id=key, action=action, alias=alias, note=note, role=role,
                     confirmed=confirmed, reference=reference, at=utc(), parent=parent)
        apply(issue, event)
        db.execute("""CREATE TABLE IF NOT EXISTS kyc_history(
            seq INTEGER PRIMARY KEY, payload TEXT NOT NULL, sha TEXT UNIQUE NOT NULL)""")
        for operation in ("UPDATE", "DELETE"):
            db.execute(f"""CREATE TRIGGER IF NOT EXISTS kyc_no_{operation}
                BEFORE {operation} ON kyc_history BEGIN SELECT RAISE(ABORT,'Append only'); END""")
        db.execute("INSERT INTO kyc_history(payload,sha) VALUES(?,?)", (canonical(event), digest(event)))
        return issue


def register(commands):
    cmd = commands.add_parser("kyc", help="Inspect synthetic exceptions or record reviewer follow-up")
    cmd.add_argument("folder", type=Path)
    cmd.add_argument("--customer")
    cmd.add_argument("--status", choices=TRANSITIONS)
    cmd.add_argument("--standalone", action="store_true")
    cmd.add_argument("--json", action="store_true")
    update = commands.add_parser("kyc-event", help="Record a simulated human KYC review event")
    update.add_argument("folder", type=Path)
    update.add_argument("exception")
    update.add_argument("action", choices=sorted({a for row in TRANSITIONS.values() for a in row}))
    update.add_argument("--revision", type=int, required=True)
    update.add_argument("--role", required=True)
    update.add_argument("--alias", required=True)
    update.add_argument("--note", required=True)
    update.add_argument("--reference", default="")
    update.add_argument("--confirm", action="store_true", required=True)


def run(db, args):
    meta = json.loads((args.folder / "evaluation.json").read_text())
    if args.command == "kyc-event":
        print(canonical(record(db, meta, args.exception, args.action, args.alias, args.note,
                               args.role, args.confirm, args.reference, args.revision)))
        return
    cases, _, _ = inspect(db, meta)
    selected = [c for c in cases.values()
                if (not args.customer or c["customer"] == args.customer)
                and (not args.standalone or not c["alert"])
                and (not args.status or any(i["status"] == args.status for i in c["issues"]))]
    if args.json or args.customer:
        print(json.dumps(selected, indent=2))
        return
    print(f"{len(selected)} synthetic customers | {sum(not c['alert'] for c in selected)} without AML alert")
    for c in selected:
        for i in c["issues"]:
            print(i["id"], i["status"], "rev", len(i["history"]), c["alert"] or "-", c["master_name"],
                  "|", c["kyc_id"], i["observed"])
