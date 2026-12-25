"""Aggregate input-pipeline CSV, retaining no raw coordinates."""
import sys,json,hashlib
from pathlib import Path
import pandas as pd
import numpy as np
p=Path(sys.argv[1]);d=pd.read_csv(p)
assert not d.duplicated(['policy','frame','side']).any()
assert d.groupby(['policy','frame']).size().eq(2).all()
f=d.drop_duplicates(['policy','frame'])
out={'filename':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'config':d[['camera_label','image_w','image_h','requested_width','requested_height','pose_model','delegate','pose_mode','task']].drop_duplicates().to_dict('records'),'runs':{}}
cols=['decode_ms','post_sync_ms','rpc_ms','draw_ms','snapshot_ms','resize_ms','pose_ms','total_ms','round_trip_ms']
w=d.pivot(index=['frame','side'],columns='policy',values=['fused_x','fused_y'])
for k,a in f.groupby('policy'):
 b=d[d.policy==k];delta=np.hypot(w['fused_x'].nativeBitmap-w['fused_x'][k],w['fused_y'].nativeBitmap-w['fused_y'][k]).dropna() if 'nativeBitmap' in w['fused_x'] else pd.Series(dtype=float)
 labeled=b.dropna(subset=['reference_x','reference_y']);paired=labeled.dropna(subset=['fused_x','fused_y'])
 out['runs'][k]={'order':int(a.run_order.iloc[0]),'frames':len(a),'duration_ms':float(a.media_ms.max()-a.media_ms.min()),'dimensions':a[['transfer_w','transfer_h','pose_input_w','pose_input_h']].drop_duplicates().to_dict('records'),'possible':len(b),'available':int(b[['fused_x','fused_y']].notna().all(axis=1).sum()),'labels':len(labeled),'paired_labels':len(paired),'p50_ms':a[cols].median().to_dict(),'p95_ms':a[cols].quantile(.95).to_dict(),'ack_probe_p50_ms':float(a.ack_probe_p50_ms.iloc[0]),'worker_total_over_33_333ms':int((a.total_ms>1000/30).sum()),'thirds_median':a.groupby((a.frame-1)//50)[['pose_ms','decode_ms','total_ms','round_trip_ms']].median().to_dict('records'),'native_disagreement':{'paired':int(delta.count()),'max_px':float(delta.max()) if len(delta) else None,'rmse_px':float(np.sqrt((delta**2).mean())) if len(delta) else None}}
print(json.dumps(out,indent=2,allow_nan=False))
