"""Summarize a matched spatial lighting comparison CSV (pandas/numpy)."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

def analyze(p):
    d=pd.read_csv(p)
    d["step"]=np.hypot(d.groupby(["preprocess","method","side"]).x.diff(),d.groupby(["preprocess","method","side"]).y.diff())
    dt=d.groupby(["preprocess","method","side"]).media_ms.diff()
    d.loc[~dt.between(1,250),"step"]=np.nan
    common={}
    for m,g in d.groupby("method",sort=False):
        a=g.pivot(index=["frame","side"],columns="preprocess",values="step").dropna()
        common[m]={"pairs":len(a),"p95_px":a.quantile(.95).to_dict(),"steps_gt60":{k:int(v) for k,v in a.gt(60).sum().items()}}
    out={}
    for mode,g in d.groupby("preprocess",sort=False):
        f=g.drop_duplicates("frame")
        timing=["pose_ms","full_hand_ms","roi_hand_ms","preprocess_ms"]
        light=["raw_luma","output_luma","raw_p02","raw_p98","output_p02","output_p98","raw_dark_fraction","output_dark_fraction","raw_bright_fraction","output_bright_fraction"]
        roi_calls=int(f.roi_calls.sum())
        modes={}
        for m,a in g.groupby("method",sort=False):
            v=a[["x","y"]].notna().all(axis=1)
            l=a[["reference_x","reference_y"]].notna().all(axis=1)
            modes[m]={"valid":int(v.sum()),"possible":len(a),"side_valid":{k:int(n) for k,n in a[v].side.value_counts().items()},"labels":int(l.sum()),"own_p95_step":float(a.step.quantile(.95))}
        out[mode]={"frames":len(f),"elapsed_ms":float(f.media_ms.max()-f.media_ms.min()),"source_size":[int(f.image_w.iloc[0]),int(f.image_h.iloc[0])],"timing_p50":f[timing].median().to_dict(),"timing_p95":f[timing].quantile(.95).to_dict(),"pose_plus_preprocessing_p50_ms":float((f.pose_ms+f.preprocess_ms).median()),"luma_window_medians":f[light].median().to_dict(),"full_detection_counts":{str(k):int(v) for k,v in f.full_candidates.value_counts().items()},"roi_detection_counts":{str(k):int(v) for k,v in f.roi_candidates.value_counts().items()},"full_candidates_total":int(f.full_candidates.sum()),"roi_candidates_total":int(f.roi_candidates.sum()),"roi_calls":roi_calls,"methods":modes}
    matched=d.drop_duplicates(["frame","preprocess"]).pivot(index="frame",columns="preprocess",values="raw_luma")
    return {"filename":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"raw_luma_matches_all_conditions":bool(matched.nunique(axis=1).eq(1).all()),"conditions":out,"common_steps_by_method":common}
if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__);arg.add_argument("csv",type=Path)
    print(json.dumps(analyze(arg.parse_args().csv),indent=2,allow_nan=False))
