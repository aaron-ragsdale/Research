"""Summarize raw rotation and game exports. Run from analysis/ with the two file paths."""
import sys, hashlib, json
from pathlib import Path
import pandas as pd
from summarize_camera_game import summarize
game, rotation = map(Path, sys.argv[1:])
d = pd.read_csv(rotation)
assert not d.duplicated(['frame','side','method']).any()
f = d.drop_duplicates('frame')
assert len(d)==14*len(f)
a = d.dropna(subset=['x','y'])
r = dict(filename=rotation.name,sha256=hashlib.sha256(rotation.read_bytes()).hexdigest(),
    frames=len(f),config=f[['image_w','image_h','pose_model','delegate','task','preprocess']].drop_duplicates().to_dict('records'),
    duration_ms=float(f.media_ms.max()-f.media_ms.min()),
    available=a.groupby(['side','method']).size().unstack(fill_value=0).to_dict(),
    labels=len(d.dropna(subset=['reference_x','reference_y'])),
    totals=f[['full_candidates','roi_candidates','roi_calls']].sum().to_dict(),
    median_ms=f[['pose_ms','full_hand_ms','roi_hand_ms']].median().to_dict())
print(json.dumps(dict(game=summarize(game), rotation=r),indent=2,allow_nan=False))
