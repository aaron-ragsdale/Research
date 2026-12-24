"""Regenerate public aggregate pilot summary from locally held CSV exports.

Usage: python summarize_pilot.py /path/to/private/exports > pilot-summary.json
No network, no raw coordinates, or identifying browser/device fields in output.
"""
import csv
import hashlib
import json
import math
import statistics as st
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sources = {}
def read(name):
    path = ROOT / name
    data = path.read_bytes()
    rows = list(csv.DictReader(data.decode("utf-8-sig").splitlines()))
    sources[name] = {"sha256": hashlib.sha256(data).hexdigest(), "rows": len(rows)}
    return rows

def items(rows, key):
    return [float(r[key]) for r in rows if r.get(key) not in ("", None)]

def pct(values, p=.95):
    return sorted(values)[math.ceil(len(values)*p)-1] if values else None

def med(values):
    return st.median(values) if values else None

def mean(values):
    return st.mean(values) if values else None

def unique_frames(rows):
    return list({r["frame"]: r for r in rows}.values())

def by(rows, key, value):
    return [r for r in rows if r[key] == value]

def nvalid(rows, key):
    return sum(r.get(key) not in ("", None) for r in rows)

def rms(values):
    return math.sqrt(mean([v*v for v in values])) if values else None

def positions(rows, x, y):
    return [(float(r[x]), float(r[y])) for r in rows if r.get(x) and r.get(y)]

def spatial_spread(points):
    if len(points)<3: return None
    cx, cy = map(st.mean, zip(*points))
    return rms([math.hypot(x-cx,y-cy) for x,y in points])

old=read("camera-baselines (2).csv")
camera=read("camera-baselines (3).csv")
assert old==camera[:len(old)], "Earlier camera export was not a prefix; inspect before pooling"
camera_summary=[{k:r[k] for k in ["run","requested","reported","observed_fps","p95_ms","mean_luma","max_gap_ms"]} for r in camera]

replay=[]
for clip,name in [("A","tracking-replay.csv"),("B","tracking-replay (1).csv")]:
    rows=read(name)
    for model in dict.fromkeys(r["model"] for r in rows):
        rr=by(rows,"model",model); frames=unique_frames(rr)
        times=items(frames[1:],"inference_ms")
        entry={"clip":clip,"model":model,"frames":len(frames),"wrist_valid_fraction":nvalid(rr,"wrist_x")/len(rr),"median_ms_excluding_first":med(times),"mean_ms_excluding_first":mean(times),"p95_ms_excluding_first":pct(times),"reference_count":nvalid(rr,"wrist_error_px"),"reference_errors_px":items(rr,"wrist_error_px")}
        entry["hold_spread_px"]={side: {k:spatial_spread(positions([r for r in rr if r["phase"]=="hold" and r["side"]==side], x,y)) for k,x,y in [("wrist","wrist_x","wrist_y"),("finger_mean","mean_x","mean_y")]} for side in ("left","right")}
        replay.append(entry)

schedule=[]
for clip,name in [("A","inference-scheduling-lite.csv"),("B","inference-scheduling-lite (1).csv"),("B","inference-scheduling-full.csv")]:
    rows=read(name)
    for policy in dict.fromkeys(r["policy"] for r in rows):
        rr=by(rows,"policy",policy); frames=unique_frames(rr)
        distances=[math.hypot(float(r["x"])-float(r["full_x"]),float(r["y"])-float(r["full_y"])) for r in rr if r["x"] and r["y"] and r["full_x"] and r["full_y"]]
        calls=[r for r in frames if r["called"]=="true"]
        schedule.append({"clip":clip,"model":rr[0]["model"],"policy":policy,"calls":len(calls),"frames":len(frames),"coverage":nvalid(rr,"x")/len(rr),"work_ms_sum":sum(items(frames,"work_ms")),"work_p95_ms":pct(items(frames,"work_ms")),"paired_points":len(distances),"paired_rms_px":rms(distances),"flow_points":sum(r["source"]=="flow" for r in rr),"median_inference_by_10_frames_ms":[med(items(calls[i:i+10],"inference_ms")) for i in range(0,len(calls),10)]})

execution=[]
for r in read("execution-benchmark.csv"):
    execution.append({k:(float(v) if k not in ("mode","model","delegate","status") and v!="" else v) for k,v in r.items() if k not in ("run","clip")})

game=[]
for i,name in enumerate(["reach-performance-2026-12-24T18-19-28-276Z.csv","reach-performance-2026-12-24T18-25-40-198Z.csv","reach-performance-2026-12-24T18-34-57-437Z.csv"],1):
    rows=read(name);rr=by(rows,"playing","true")
    n=sum(items(rr,"observed_frames"));accepted=sum(items(rr,"accepted_frames"))
    game.append({"trial":i,"anchor":rr[0].get("hand_anchor","fingers"),"engine":rr[0]["engine"],"delegate":rr[0]["delegate"],"model":rr[0]["model"],"windows":len(rr),"camera_width":int(rr[0]["camera_width"]),"camera_height":int(rr[0]["camera_height"]),"observed_frames":n,"accepted_frames":accepted,"skipped_frames":sum(items(rr,"skipped_frames")),"accepted_fraction":accepted/n,"mean_pose_fps":mean(items(rr,"pose_fps")),"mean_render_callbacks_hz":mean(items(rr,"render_fps")),"median_window_median_inference_ms":med(items(rr,"inference_median_ms")),"median_window_p95_inference_ms":med(items(rr,"inference_p95_ms")),"median_window_p95_age_ms":med(items(rr,"frame_age_p95_ms")),"both_hands_fraction_weighted":sum(float(r["both_hands_fraction"] or 0)*float(r["accepted_frames"]) for r in rr)/accepted,"render_gaps_over_50_ms":sum(items(rr,"render_gaps_over_50ms"))})

trace=read("reach-anchor-trace-2026-12-24T18-36-11-926Z.csv")
anchors=[]
for label,sub in [("all",trace),("gameplay",by(trace,"playing","true")),("gameplay_edge",[r for r in trace if r["playing"]=="true" and r["near_edge"]=="true"]),("gameplay_nonedge",[r for r in trace if r["playing"]=="true" and r["near_edge"]=="false"]),("mask_changed",by(trace,"mask_changed","true")),("mask_unchanged",by(trace,"mask_changed","false"))]:
    paired=[r for r in sub if r["wrist_step_px"] and r["original_step_px"]]
    row={"subset":label,"hand_observations":len(sub),"paired_steps":len(paired),"wrist_valid":nvalid(sub,"wrist_x"),"original_valid":nvalid(sub,"original_x")}
    for label2,key in [("wrist","wrist_step_px"),("fingertip","original_step_px")]:
        values=items(paired,key)
        row[label2]={"median_px":med(values),"p95_px":pct(values),"max_px":max(values) if values else None,"over_60px":sum(v>60 for v in values)}
    anchors.append(row)

def rounded(v):
    if isinstance(v,dict):return {k:rounded(x) for k,x in v.items()}
    if isinstance(v,list):return [rounded(x) for x in v]
    return round(v,5) if isinstance(v,float) else v

print(json.dumps(rounded({"schema":"resource-aware-pose-pilot-v1","date":"2026-12-24","source_inventory":sources,"camera":camera_summary,"tracking_replay":replay,"scheduling":schedule,"execution":execution,"gameplay":game,"hand_anchor":anchors}),indent=2,allow_nan=False))
