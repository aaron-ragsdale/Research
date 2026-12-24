"""Aggregate private temporal CSV exports, without exporting coordinates."""
import argparse
import collections
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path

POLICIES = ("raw", "euro", "kalman", "hybrid")
SIDES = ("left", "right")

def point(row):
    return (float(row["x"]), float(row["y"])) if row["x"] and row["y"] else None

def percentile(values, p):
    return sorted(values)[math.ceil(len(values)*p)-1] if values else None

def step_values(rows, indices):
    return [math.dist(point(rows[i-1]), point(rows[i])) for i in indices]

def summary(values):
    return dict(n=len(values), median=percentile(values,.5), p95=percentile(values,.95),
                maximum=max(values, default=None), over60=sum(x>60 for x in values))

def investigate(path):
    rows=list(csv.DictReader(path.open(newline="")))
    d={(side,policy):sorted((r for r in rows if r["side"]==side and r["policy"]==policy),key=lambda r:int(r["frame"]))
       for side in SIDES for policy in POLICIES}
    base=d["left","raw"]
    frames=[r["frame"] for r in base]
    if any([r["frame"] for r in v]!=frames for v in d.values()) or len(rows)!=len(base)*8:
        raise ValueError(f"Invalid matched frame grid: {path}")
    span=float(base[-1]["media_ms"])-float(base[0]["media_ms"])
    inference=[float(r["inference_ms"]) for r in base]
    result=dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),task=base[0]["task"],
                model=base[0]["model"],delegate_requested=base[0]["delegate"],frames=len(base),span_ms=span,
                media_sample_rate=(len(base)-1)*1000/span,inference_median_ms=percentile(inference,.5),
                inference_p95_ms=percentile(inference,.95),sides={})
    for side in SIDES:
        groups={policy:d[side,policy] for policy in POLICIES}
        def valid_steps(v):
            return {i for i in range(1,len(v)) if point(v[i]) and point(v[i-1])
                    and 0<float(v[i]["media_ms"])-float(v[i-1]["media_ms"])<=100}
        common=set.intersection(*(valid_steps(v) for v in groups.values()))
        result["sides"][side]={}
        for policy,v in groups.items():
            disagreement=[math.dist(point(r),(float(r["raw_x"]),float(r["raw_y"]))) for r in v if point(r) and r["raw_x"] and r["raw_y"]]
            refs=[math.dist(point(r),(float(r["reference_x"]),float(r["reference_y"]))) for r in v if point(r) and r["reference_x"] and r["reference_y"]]
            result["sides"][side][policy]=dict(valid=sum(point(r) is not None for r in v),
                sources=dict(collections.Counter(r["source"] for r in v)), reasons=dict(collections.Counter(r["reason"] for r in v)),
                missing_predictions=sum(r["source"]=="predicted" and r["reason"]=="missing" for r in v),
                steps=summary(step_values(v,valid_steps(v))), common_steps=summary(step_values(v,common)),
                rms_disagreement_raw=math.sqrt(statistics.mean(x*x for x in disagreement)) if disagreement else None,
                reference_count=len(refs),rms_reference=math.sqrt(statistics.mean(x*x for x in refs)) if refs else None)
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files",nargs="+",type=Path)
    args=parser.parse_args()
    trials=[investigate(path) for path in args.files]
    if len({r["sha256"] for r in trials})!=len(trials): raise ValueError("Duplicate capture")
    totals={}
    for p in POLICIES:
        cells=[r["sides"][side][p] for r in trials for side in SIDES]
        totals[p]={"valid":sum(c["valid"] for c in cells),"possible":sum(2*r["frames"] for r in trials),
                   "own_steps":sum(c["steps"]["n"] for c in cells),"own_over60":sum(c["steps"]["over60"] for c in cells),
                   "common_steps":sum(c["common_steps"]["n"] for c in cells),"common_over60":sum(c["common_steps"]["over60"] for c in cells),
                   "predictions":sum(c["sources"].get("predicted",0) for c in cells),
                   "missing_predictions":sum(c["missing_predictions"] for c in cells),
                   "gated":sum(c["reasons"].get("extreme innovation",0)+c["reasons"].get("anatomy+innovation",0) for c in cells)}
    print(json.dumps({"trials":trials,"totals":totals},indent=2,sort_keys=True))
if __name__=="__main__":
    main()
