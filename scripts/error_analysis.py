"""Re-score only the frozen test partition for descriptive error analysis."""
import csv
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from finguard.aml import analyze,IsolationForest
from finguard.data import digest,profile,require

folder=Path(sys.argv[1])
run=json.loads((folder/"evaluation.json").read_text())
labels=json.loads((folder/"evaluation_labels.json").read_text())
artifact=json.loads((folder/"forest.json").read_text())
require(digest(artifact)==run["artifact"],"Forest digest mismatch")
model=IsolationForest()
model.trees,model.width,model.size=artifact["trees"],len(artifact["features"]),artifact["size"]
db=sqlite3.connect((folder/"bank.sqlite").resolve().as_uri()+"?mode=ro",uri=True)
out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow(["customer","label","reported_reason","ratio","z","isolation","rule_result","stat_result","forest_result"])
for i in run["groups"]["test"]:
    data=profile(db,i)
    a=analyze(data)
    scores=[a["features"][0],a["z"],model.score(a["features"])]
    codes=[]
    for name,v in zip(("Volume rule","Statistical","Isolation Forest"),scores):
        hit=v>=run["results"][name]["threshold"]
        codes.append(("T" if hit==labels[i] else "F")+("P" if hit else "N"))
    out.writerow([i,labels[i],data["kyc"][0]["explanation"],*scores,*codes])
db.close()
