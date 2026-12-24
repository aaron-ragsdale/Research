"""Summarize scheduled hand inference calls and timing on one matched capture."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
def analyze(p):
    d=pd.read_csv(p)
    d["step"]=np.hypot(d.groupby(["policy","side"]).fused_x.diff(),d.groupby(["policy","side"]).fused_y.diff())
    dt=d.groupby(["policy","side"]).media_ms.diff()
    d.loc[~dt.between(1,250),"step"]=np.nan
    common=d.pivot(index=["frame","side"],columns="policy",values="step").dropna()
    result={}
    for k,g in d.groupby("policy",sort=False):
        f=g.drop_duplicates("frame");valid=g.fused_x.notna() & g.fused_y.notna()
        call=g.call.astype(str).str.lower().eq("true");h=g.source.eq("hand")
        timing=["pose_ms","roi_ms","total_ms"]
        result[k]={"frames":len(f),"sample_interval_median_ms":float(f.media_ms.diff().median()),
                   "span_ms":float(f.media_ms.max()-f.media_ms.min()),
                   "possible":len(g),"valid":int(valid.sum()),"calls":int(call.sum()),"hand_used":int(h.sum()),
                   "call_reasons":{str(k):int(n) for k,n in g[call].reason.value_counts().items()},
                   "hand_used_by_side":{str(k):int(n) for k,n in g[h].side.value_counts().items()},
                   "roi_total_ms":float(f.roi_ms.sum()),"timing_p50":f[timing].median().to_dict(),
                   "timing_p95":f[timing].quantile(.95).to_dict(),"labels":int(g.reference_x.notna().sum())}
    return {"filename":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"source_size":[int(d.image_w.iloc[0]),int(d.image_h.iloc[0])],"policies":result,"common_step_pairs":len(common),"common_step_p95_px":common.quantile(.95).to_dict()}
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("csv",type=Path)
    print(json.dumps(analyze(a.parse_args().csv),indent=2,allow_nan=False))
