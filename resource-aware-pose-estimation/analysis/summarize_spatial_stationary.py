"""Summarize matched spatial stationary CSV; requires pandas and numpy."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

def analyze(path):
    d=pd.read_csv(path)
    f=d.drop_duplicates("frame")
    d["step"]=np.hypot(d.groupby(["method","side"]).x.diff(),d.groupby(["method","side"]).y.diff())
    dt=d.groupby(["method","side"]).media_ms.diff()
    d.loc[~dt.between(1,250),"step"]=np.nan
    g=d.pivot(index=["frame","side"],columns="method",values="step")
    methods={}
    for cols in [["poseWrist","wristEuro","wristKalman","fullWrist","roiWrist"],["fullPalm","roiPalm"]]:
        common=g[cols].dropna()
        for m in cols:
            a=d[d.method==m]
            valid=a[["x","y"]].notna().all(axis=1)
            labels=a[["reference_x","reference_y"]].notna().all(axis=1)
            methods[m]={"valid":int(valid.sum()),"possible":len(a),
                        "per_side_valid":{k:int(v) for k,v in a[valid].side.value_counts().items()},
                        "common_step_pairs":len(common),"common_step_p95_px":float(common[m].quantile(.95)),
                        "labels":int(labels.sum())}
    differences={}
    for side,a in d.groupby("side"):
        x=a.pivot(index="frame",columns="method",values="x")
        y=a.pivot(index="frame",columns="method",values="y")
        differences[side]={}
        for m,n in [("poseWrist","fullWrist"),("poseWrist","fullPalm"),("fullWrist","roiWrist"),("fullPalm","roiPalm")]:
            z=np.hypot(x[m]-x[n],y[m]-y[n])
            differences[side][m+"_"+n]={"pairs":int(z.count()),"median_px":float(z.median())}
        b=a[a.method=="fullWrist"]
        differences[side]["assigned_full_wrist_outside_roi"]=int(((b.x<b.roi_x)|(b.x>b.roi_x+b.roi_w)|(b.y<b.roi_y)|(b.y>b.roi_y+b.roi_h)).sum())
    return {"file":path.name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "frames":len(f),"source_size":[int(f.image_w.iloc[0]),int(f.image_h.iloc[0])],
            "duration_ms":float(f.media_ms.max()-f.media_ms.min()),"methods":methods,
            "candidate_counts":{c:{str(k):int(v) for k,v in f[c].value_counts().items()} for c in ["full_candidates","roi_candidates","roi_calls"]},
            "timing_ms":{c:{"p50":float(f[c].median()),"p95":float(f[c].quantile(.95)),"first_frame":float(f[c].iloc[0])} for c in ["pose_ms","full_hand_ms","roi_hand_ms"]},
            "differences":differences}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv",type=Path);a=p.parse_args()
    print(json.dumps(analyze(a.csv),indent=2))
