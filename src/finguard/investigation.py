"""Build reproducible findings. The workflow has no decision authority."""
from .aml import analyze, FEATURES, MODEL, RULE, STAT
from .data import canonical, digest, profile, require


def usd(cents):
    return f"${cents/100:,.2f}"


def triggers(a,score,threshold):
    return [label for label,hit in (("Volume",a["features"][0]>=RULE),
            ("Deviation",a["z"]>=STAT),("Anomaly",score>=threshold)) if hit]


def report(data, model, center, threshold, version, timestamp):
    c,k,acc = (data[key][0] for key in ("customer","kyc","account"))
    a = analyze(data)
    x = a["features"]
    score = model.score(x)
    flags = triggers(a,score,threshold)
    require(flags, "No monitoring trigger")
    priority = ["Standard","Elevated","High"][len(flags)-1]
    owners = data["ownership"]
    payments = data["payment"]
    ids = [p["id"] for p in payments]
    april = [p["id"] for p in payments if p["day"].startswith("2026-04")]
    evidence = {r["id"]:dict(source=source,record=r,sha256=digest(r),status="VERIFIED",
                            reference=f"{source}/"+r["id"])
                for source,rows in data.items() for r in rows}
    findings = []
    def add(kind,description,refs,method,status="VERIFIED",opposed=None,limit="Synthetic records only."):
        require(refs and set(refs+(opposed or []))<=evidence.keys())
        findings.append(dict(id=f"F-{len(findings)+1:02}",kind=kind,text=description,refs=refs,
                        contrary=opposed or [],method=method,status=status,uncertainty=limit,
                        review="Pending at generation",model=MODEL if kind=="Model Prediction" else None,
                        prompt=None,relevance="Investigation triage"))
    add("Verified Fact",f"{c['name']} holds {acc['id']}. Recorded customer risk is {c['rating'].lower()}.",
        [c["id"],acc["id"]],"Exact customer ID join")
    if k["name"]!=c["name"]:
        add("Contradictory Evidence",f"KYC lists {k['name']}. Resolve the name discrepancy.",
            [k["id"]],"Compare legal names","CONTRADICTED",[c["id"]],"Identity needs confirmation.")
    add("Verified Fact" if k["documents"]=="Complete" else "Missing Information",
        "KYC file status: "+k["documents"]+".",[k["id"]],"Read document status",
        "VERIFIED" if k["documents"]=="Complete" else "INSUFFICIENT EVIDENCE")
    if owners:
        add("Verified Fact","Direct ownership: "+", ".join(f"{o['owner']} ({o['percentage']}%)" for o in owners)+".",
            [o["id"] for o in owners],"Check direct shares sum to 100%","VERIFIED",None,"Indirect control is outside this snapshot.")
    add("Derived Fact",f"April outflows of {usd(a['totals'][3])} were {x[0]:.2f} times the declared monthly amount of {usd(a['expected'])}.",
        [k["id"]]+april,"Sum April payments in cents and divide by KYC expectation")
    add("Derived Fact",f"January through March averaged {usd(a['prior'])} per month. April deviation was {a['z']:.2f} standardized units.",
        ids,"Compare April with the sample mean and floored standard deviation","VERIFIED",None,"Only three historical months.")
    if k["explanation"]:
        add("Verified Fact",k["explanation"]+". Verify supporting invoices or receipts.",[k["id"]],
            "Read customer explanation","VERIFIED",None,"The statement is recorded but has not been corroborated.")
    deltas = [score-model.score(x[:i]+[value]+x[i+1:]) for i,value in enumerate(center)]
    j = max(range(len(deltas)),key=lambda i:abs(deltas[i]))
    add("Model Prediction",f"Isolation Forest scored {score:.4f} against a {threshold:.4f} cutoff. Replacing {FEATURES[j].lower()} with its development median changes the score by {-deltas[j]:+.4f}.",
        [k["id"]]+ids,"Mean isolation depth and one-feature sensitivity","PARTIALLY SUPPORTED",None,
        "Reproducible model output. Sensitivity does not establish cause or misconduct.")
    origin = dict(event=digest([version,timestamp,c["id"],MODEL])[:32],utc=timestamp,
                  actor="Local monitoring workflow",action="Draft prepared",case="INV"+c["id"][1:],
                  evidence=list(evidence),model=MODEL,prompt=None,priority=priority,indicators=flags)
    return dict(origin=origin,id="ALT"+c["id"][1:],case="INV"+c["id"][1:],customer=c,kyc=k,account=acc,
        priority=priority,flags=flags,score=score,threshold=threshold,analysis=a,findings=findings,
        evidence=evidence,dataset=version,retrieved=timestamp,model=MODEL,prompt=None,
        scope="April 2026 outbound payments compared with January through March.",
        assessment=f"{priority} review priority based on {len(flags)} of 3 monitoring indicators. The indicators may overlap. No conclusion about misconduct.",
        regulatory="No regulatory source has been ingested. No legal determination is available.",
        recommendation=("Reconcile the legal name and documents. " if k["name"]!=c["name"] or k["documents"]!="Complete" else "")+
            "Confirm the purpose of the payments and check supporting records before disposition.",
        status="Human review required")


def verify(db, item, model, center, threshold, version, timestamp):
    original = profile(db,item["customer"]["id"])
    rebuilt = report(original,model,center,threshold,version,timestamp)
    require(canonical(rebuilt)==canonical(item),"Finding or evidence mismatch")
    return digest(item)
