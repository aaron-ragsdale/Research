"""Analyze the matched face-crossing spatial CSV, without treating absence as error."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
def analyze(p):
    d=pd.read_csv(p);d["valid"]=d.x.notna()&d.y.notna()
    d["step"]=np.hypot(d.groupby(["method","side"]).x.diff(),d.groupby(["method","side"]).y.diff())
    dt=d.groupby(["method","side"]).media_ms.diff();d.loc[~dt.between(1,250),"step"]=np.nan
    f=d.drop_duplicates("frame").set_index("frame")
    v=d.pivot(index=["frame","side"],columns="method",values="valid")
    both=v.poseWrist.groupby("frame").sum()
    methods={}
    for m,g in d.groupby("method",sort=False):
        sides={}
        for side,a in g.groupby("side"):
            runs=[];start=None
            for row in a.itertuples():
                if not row.valid:
                    if start is None:start=row
                    end=row
                elif start is not None:
                    runs.append({"start":int(start.frame),"end":int(end.frame),"missing_frames":int(end.frame-start.frame+1),"to_next_valid_ms":float(row.media_ms-start.media_ms)});start=None
            if start is not None:runs.append({"start":int(start.frame),"end":int(end.frame),"missing_frames":int(end.frame-start.frame+1),"to_next_valid_ms":None})
            sides[side]={"valid":int(a.valid.sum()),"runs":runs}
        methods[m]={"valid":int(g.valid.sum()),"possible":len(g),"side":sides,"labels":int(g.reference_x.notna().sum())}
    step=d.pivot(index=["frame","side"],columns="method",values="step")
    common={}
    for group,cols in [("pose",["poseWrist","wristEuro","wristKalman"]),("all_wrist",["poseWrist","wristEuro","wristKalman","fullWrist","roiWrist"]),("palm",["fullPalm","roiPalm"])]:
        a=step[cols].dropna();common[group]={"pairs":len(a),"p95_px":a.quantile(.95).to_dict()}
    return {"filename":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"frames":len(f),"source_size":[int(f.image_w.iloc[0]),int(f.image_h.iloc[0])],"elapsed_ms":float(f.media_ms.max()-f.media_ms.min()),"methods":methods,"pose_hands_available_per_frame":{str(k):int(n) for k,n in both.value_counts().items()},"candidate_totals":{k:int(n) for k,n in f[["full_candidates","roi_candidates","roi_calls"]].sum().items()},"candidate_totals_when_no_pose_wrists":{k:int(n) for k,n in f.loc[both==0,["full_candidates","roi_candidates"]].sum().items()},"roi_ms_median_by_calls":{str(k):float(g.roi_hand_ms.median()) for k,g in f.groupby("roi_calls")},"timing_medians":f[["preprocess_ms","pose_ms","full_hand_ms","roi_hand_ms"]].median().to_dict(),"common":common}
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("csv",type=Path);print(json.dumps(analyze(a.parse_args().csv),indent=2,allow_nan=False))
