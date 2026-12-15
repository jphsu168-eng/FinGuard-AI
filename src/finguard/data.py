"""Generate independent synthetic feeds and reconcile them into a local snapshot."""
import csv
import hashlib
import json
import random
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path


def canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(obj) -> str:
    return hashlib.sha256(canonical(obj).encode()).hexdigest()


def utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def require(condition, message="Invalid record"):
    if not condition:
        raise ValueError(message)


SCHEMA = {
    "customer": "id name kind industry rating",
    "kyc": "id customer name expected_cents documents explanation",
    "account": "id customer currency",
    "payment": "id account day payee channel cents",
    "ownership": "id customer owner percentage",
}
INDUSTRIES = [
    ("Medical supply distribution", "Medical Supply", 84000),
    ("Commercial printing", "Printworks", 35000),
    ("Freight forwarding", "Logistics", 125000),
    ("Food distribution", "Foods", 67000),
    ("Architectural services", "Studio", 42000),
]
NAMES = "Harbor Cedar Falcon Willow Granite Birch Summit Silver Meadow Oak River Alpine Orchard Vista Laurel Delta Elm Blue Copper Pine".split()
ENDS = "Field Ridge Point Hill Creek Grove Bay Lake Trail Bridge Rock Peak Park Springs Heights Coast Valley Harbor Falls Bend".split()


def generate(folder: Path, n: int, seed: int):
    require(100 <= n <= 20000, "Choose 100 to 20,000 customers.")
    folder.mkdir()
    rng = random.Random(seed)
    feeds = {key: [] for key in SCHEMA}
    labels = {}
    for i in range(n):
        cid, aid = f"C-{i+1:05}", f"A-{i+1:05}"
        company = rng.random() < .72
        industry, suffix, base = rng.choice(INDUSTRIES)
        if company:
            name = f"{NAMES[i%20]} {ENDS[i//20%20]} {suffix} {i//400+1} LLC"
            pct = rng.randint(50, 90)
            for j, share in enumerate([pct, 100-pct]):
                feeds["ownership"].append([f"O-{i+1:05}-{j+1}", cid, f"Person {i*2+j+1:05}", share])
        else:
            name = f"{rng.choice(['Alex','Sam','Jamie','Drew','Evan','Taylor'])} Testperson {i+1:05}"
            industry, base = "Personal banking", 4200
        rating = rng.choices(["Standard", "Elevated", "High"], [70, 25, 5])[0]
        feeds["customer"].append([cid, name, "Business" if company else "Individual", industry, rating])
        expected = round(rng.uniform(.55, 1.6)*base)*100
        docs = "Missing identity document" if rng.random() < .10 else "Complete"
        alias = name.replace(" LLC", " Inc.") if company and rng.random() < .065 else name
        # Latent scenario labels are held outside the integrated bank records.
        signal = rng.random() < .13
        labels[cid] = int(signal)
        seasonal = not signal and rng.random() < .09
        explanation = ("Seasonal inventory purchase reported" if company else "Home renovation reported") if seasonal else ""
        feeds["kyc"].append(["K"+cid[1:], cid, alias, expected, docs, explanation])
        feeds["account"].append([aid, cid, "USD"])
        typical = rng.uniform(.68, 1.25)
        for month in range(1, 5):
            current = month == 4
            count = rng.choice([1,2,2,3,3]) if not current else rng.choice([1,2,3,4,5])
            multiplier = rng.lognormvariate(0, .26)
            if current and (signal or seasonal):
                multiplier *= rng.uniform(1.0, 4.8) if signal else rng.uniform(1.6, 3.6)
                if signal and rng.random() < .48:
                    count += 3
            total = round(expected * typical * multiplier)
            weights = [rng.uniform(.4, 2) for _ in range(count)]
            for weight in weights:
                new = current and rng.random() < (.65 if signal else .16)
                party = rng.randint(5, 10) if new else rng.randint(1, 4)
                feeds["payment"].append([f"T-{len(feeds['payment'])+1:07}", aid,
                    date(2026,month,rng.randint(1,28)).isoformat(), f"Vendor {i*10+party:06}",
                    rng.choice(["ACH","Wire","ACH","Card"]), round(total*weight/sum(weights))])
    for source, rows in feeds.items():
        fields = SCHEMA[source].split()
        if source in ("kyc","ownership"):
            (folder/f"{source}.json").write_text(canonical([dict(zip(fields,r)) for r in rows]))
        else:
            with (folder/f"{source}.csv").open("w",newline="") as f:
                writer = csv.writer(f)
                writer.writerow(fields)
                writer.writerows(rows)
    (folder.parent/"evaluation_labels.json").write_text(canonical(labels))


def read_feed(folder, key):
    if key in ("kyc", "ownership"):
        rows = json.loads((folder/f"{key}.json").read_text())
    else:
        with (folder/f"{key}.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
    seen = set()
    for row in rows:
        require(set(row) == set(SCHEMA[key].split()), f"Unexpected {key} schema")
        for field, value in row.items():
            if field in ("percentage", "expected_cents", "cents"):
                require(str(value).isascii() and str(value).isdigit() and 0 < int(value) < 10**13)
                row[field] = int(value)
            else:
                require(isinstance(value,str) and (value.strip() or field=="explanation") and value.isascii())
        require(row["id"] not in seen, f"Duplicate {key} ID")
        seen.add(row["id"])
    return rows


def integrate(folder: Path, db: sqlite3.Connection) -> dict:
    feeds = {k: read_feed(folder,k) for k in SCHEMA}
    customers = {r["id"]:r for r in feeds["customer"]}
    require(customers, "No customers")
    for key in ("kyc","account"):
        require(sorted(r["customer"] for r in feeds[key]) == sorted(customers), "Expected one record per customer")
    require(all(r["currency"]=="USD" for r in feeds["account"]))
    accounts = {r["id"]:r["customer"] for r in feeds["account"]}
    months = {aid:set() for aid in accounts}
    for r in feeds["payment"]:
        require(r["account"] in accounts, "Orphan payment")
        day = date.fromisoformat(r["day"])
        require(day.year==2026 and 1 <= day.month <= 4)
        months[r["account"]].add(day.month)
    require(all(len(m)==4 for m in months.values()), "Incomplete month coverage")
    shares = {cid:0 for cid,r in customers.items() if r["kind"]=="Business"}
    for r in feeds["ownership"]:
        require(r["customer"] in shares)
        shares[r["customer"]] += r["percentage"]
    require(all(v==100 for v in shares.values()), "Ownership does not reconcile")
    version = digest(feeds)
    db.executescript("""
    CREATE TABLE records(id TEXT PRIMARY KEY, source TEXT, customer TEXT, payload TEXT, sha TEXT);
    CREATE INDEX by_customer ON records(customer);
    CREATE TABLE alerts(id TEXT PRIMARY KEY, customer TEXT UNIQUE, report TEXT, sha TEXT);
    CREATE TABLE events(seq INTEGER PRIMARY KEY, payload TEXT, sha TEXT UNIQUE);
    CREATE TRIGGER no_update BEFORE UPDATE ON events BEGIN SELECT RAISE(ABORT,'Append only'); END;
    CREATE TRIGGER no_delete BEFORE DELETE ON events BEGIN SELECT RAISE(ABORT,'Append only'); END;
    """)
    with db:
        for key, rows in feeds.items():
            for r in rows:
                cid = accounts[r["account"]] if key=="payment" else r.get("customer",r["id"])
                db.execute("INSERT INTO records VALUES(?,?,?,?,?)",(r["id"],key,cid,canonical(r),digest(r)))
    return dict(version=version, counts={k:len(v) for k,v in feeds.items()},
                missing=sum(r["documents"]!="Complete" for r in feeds["kyc"]),
                conflicts=sum(r["name"]!=customers[r["customer"]]["name"] for r in feeds["kyc"]))


def profile(db, cid: str) -> dict:
    result = {key:[] for key in SCHEMA}
    for source, payload, sha in db.execute("SELECT source,payload,sha FROM records WHERE customer=? ORDER BY id",(cid,)):
        row = json.loads(payload)
        require(digest(row)==sha, "Evidence digest mismatch")
        result[source].append(row)
    require(result["customer"],"Unknown customer")
    return result
