"""Summarize matched capture ROI runs; no raw motion coordinates in output."""
import hashlib,json,sys
from pathlib import Path
import pandas as pd
import numpy as np
p=Path(sys.argv[1]); d=pd.read_csv(p)
assert not d.duplicated(['policy','frame','side']).any()
assert d.groupby(['policy','frame']).size().eq(2).all()
f=d.drop_duplicates(['policy','frame']).copy()
f['pixels']=f.pose_input_w*f.pose_input_h
out={'filename':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'camera_labels':d.camera_label.unique().tolist(),'config':d[['image_w','image_h','pose_model','delegate','task','pose_mode']].drop_duplicates().to_dict('records'),'runs':{}}
for policy,a in f.groupby('policy'):
    b=d[d.policy==policy]; t=a[['resize_ms','pose_ms','roi_ms','total_ms','round_trip_ms']]
    out['runs'][policy]={'frames':len(a),'clip_duration_ms':float(a.media_ms.max()-a.media_ms.min()),'possible':len(b),'available':int(b[['fused_x','fused_y']].notna().all(axis=1).sum()),'pose_available':int(b[['pose_x','pose_y']].notna().all(axis=1).sum()),'labels':int(b[['reference_x','reference_y']].notna().all(axis=1).sum()),'hand_calls':int(a.roi_calls.sum()),'hand_used':int(b.source.eq('hand').sum()),'mean_pose_pixels':float(a.pixels.mean()),'global_frames':int(a.global_frame.sum()),'p50_ms':t.median().to_dict(),'p95_ms':t.quantile(.95).to_dict(),'first_total_ms':float(t.iloc[0].total_ms),'median_total_excluding_first':float(t.iloc[1:].total_ms.median())}
n=f[f.policy=='native'].set_index('frame'); b=f[f.policy=='bodyROI'].set_index('frame'); ids=b.index[~b.global_frame]
out['crop_subset']={'frames':len(ids),'mean_pose_pixels':float(b.loc[ids].pixels.mean()),'body_roi_median_total_ms':float(b.loc[ids].total_ms.median()),'native_same_frames_median_total_ms':float(n.loc[ids].total_ms.median())}
w=d.pivot(index=['frame','side'],columns='policy',values=['fused_x','fused_y'])
delta=np.hypot(w['fused_x'].native-w['fused_x'].downsample,w['fused_y'].native-w['fused_y'].downsample)
out['native_downsample_shared']={'count':int(delta.count()),'max_difference_px':float(delta.max())}
out['native_reference_disagreement']={}
for policy in ['downsample','bodyROI','hybrid']:
    delta=np.hypot(w['fused_x'].native-w['fused_x'][policy],w['fused_y'].native-w['fused_y'][policy]).dropna()
    out['native_reference_disagreement'][policy]={'paired':len(delta),'median_px':float(delta.median()) if len(delta) else None,'p95_px':float(delta.quantile(.95)) if len(delta) else None,'rmse_px':float(np.sqrt((delta*delta).mean())) if len(delta) else None}
if 'requested_width' in d:
    out['requested_dimensions']=d[['requested_width','requested_height']].drop_duplicates().to_dict('records')
print(json.dumps(out,indent=2,allow_nan=False))

