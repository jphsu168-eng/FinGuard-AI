"""Small, inspectable Isolation Forest and evaluation routines. No binary dependencies."""
import math
import random
import statistics
from functools import lru_cache
from time import perf_counter

from .data import require

FEATURES = ("Expected volume ratio","Historical volume ratio","Frequency ratio","New payee share","Top payee share")
MODEL = "IF-1.0"
RULE = 2.0
STAT = 3.0


def analyze(data: dict) -> dict:
    rows = data["payment"]
    monthly = [[p for p in rows if int(p["day"][5:7])==m] for m in range(1,5)]
    totals = [sum(p["cents"] for p in group) for group in monthly]
    prior = statistics.mean(totals[:3])
    expected = data["kyc"][0]["expected_cents"]
    history = {p["payee"] for m in monthly[:3] for p in m}
    amounts = {}
    for p in monthly[3]:
        amounts[p["payee"]] = amounts.get(p["payee"],0)+p["cents"]
    novel = sum(v for name,v in amounts.items() if name not in history)
    counts = [len(m) for m in monthly]
    values = [totals[3]/expected, totals[3]/prior, counts[3]/statistics.mean(counts[:3]),
              novel/totals[3], max(amounts.values())/totals[3]]
    deviation = (totals[3]-prior)/max(statistics.stdev(totals[:3]),.15*prior)
    return dict(totals=totals,counts=counts,expected=expected,prior=round(prior),
                features=values,z=deviation)


@lru_cache(maxsize=512)
def adjustment(n: int) -> float:
    return 2*sum(1/i for i in range(1,n))-2*(n-1)/n if n>1 else 0.0


def grow(rows, depth, rng):
    if depth==0 or len(rows)<2:
        return len(rows)
    spans = [(j,min(col),max(col)) for j,col in enumerate(zip(*rows)) if min(col)<max(col)]
    if not spans:
        return len(rows)
    j,low,high = rng.choice(spans)
    split = min(math.nextafter(high,low), low+rng.random()*(high-low))
    left = [row for row in rows if row[j]<=split]
    right = [row for row in rows if row[j]>split]
    return (j,split,grow(left,depth-1,rng),grow(right,depth-1,rng))


def path(tree, row):
    depth = 0
    while isinstance(tree,(tuple,list)):
        j,cut,left,right = tree
        tree = left if row[j]<=cut else right
        depth += 1
    return depth + adjustment(tree)


class IsolationForest:
    def __init__(self, seed=73, trees=100, sample=128):
        self.seed, self.n, self.sample = seed,trees,sample
        self.trees = []

    def fit(self, rows):
        require(len(rows)>=2 and self.n>0 and self.sample>1)
        self.width = len(rows[0])
        require(self.width and all(len(r)==self.width and all(map(math.isfinite,r)) for r in rows))
        self.size = min(len(rows),self.sample)
        rng = random.Random(self.seed)
        limit = math.ceil(math.log2(self.size))
        self.trees = [grow(rng.sample(rows,self.size),limit,rng) for _ in range(self.n)]
        return self

    def score(self,row):
        require(self.trees and len(row)==self.width and all(map(math.isfinite,row)))
        length = sum(path(t,row) for t in self.trees)/len(self.trees)
        return 2**(-length/adjustment(self.size))


def split(ids, seed):
    ids = sorted(ids)
    random.Random(seed+1).shuffle(ids)
    a,b = int(.6*len(ids)),int(.8*len(ids))
    return {"development":ids[:a],"validation":ids[a:b],"test":ids[b:]}


def metrics(scores, labels, threshold, k=20):
    ranked = sorted(scores,key=lambda i:(-scores[i],i))
    n = len(ranked)
    k = min(k,n)
    pos = sum(labels[i] for i in ranked)
    neg = n-pos
    tp = fp = hit = 0
    area = pairs = 0.
    from itertools import groupby
    for score,items in groupby(ranked,key=scores.get):
        group = list(items)
        count = sum(labels[i] for i in group)
        zeros = len(group)-count
        pairs += zeros*(tp+.5*count)
        tp += count
        fp += zeros
        area += count*tp/(tp+fp)
        if score>=threshold:
            hit = tp
    alerts = sum(v>=threshold for v in scores.values())
    tp,fp = hit, alerts-hit
    fn,tn = pos-tp, neg-fp
    top = sum(labels[i] for i in ranked[:k])
    return dict(n=n,threshold=threshold,alerts=alerts,tp=tp,fp=fp,fn=fn,tn=tn,
                precision=tp/alerts if alerts else 0.,recall=tp/pos if pos else None,
                f1=2*tp/(pos+alerts) if pos+alerts else 0.,
                fpr=fp/neg if neg else None,fnr=fn/pos if pos else None,
                pr_auc_ap=area/pos if pos else None,roc_auc=pairs/(pos*neg) if pos*neg else None,
                k=k,precision_at_k=top/k,recall_at_k=top/pos if pos else None)


def experiment(features, labels, seed):
    groups = split(features,seed)
    train = [features[i]["features"] for i in groups["development"]]
    start = perf_counter()
    model = IsolationForest(seed=seed).fit(train)
    fit = perf_counter()-start
    center = list(map(statistics.median,zip(*train)))
    start = perf_counter()
    scores = {i:model.score(r["features"]) for i,r in features.items()}
    latency = (perf_counter()-start)*1000/len(scores)
    val = {i:scores[i] for i in groups["validation"]}
    # Prefer the more conservative cutoff for an exact F1 tie.
    cutoff = max(set(val.values()),key=lambda t:(metrics(val,labels,t)["f1"],t))
    test = groups["test"]
    results = {}
    for name, source, threshold in (
        ("Volume rule",{i:features[i]["features"][0] for i in test},RULE),
        ("Statistical",{i:features[i]["z"] for i in test},STAT),
        ("Isolation Forest",scores,cutoff)):
        results[name] = metrics({i:source[i] for i in test},labels,threshold)
    return model,center,scores,dict(groups=groups,results=results,fit_seconds=fit,
                                    inference_ms=latency,threshold=cutoff)
