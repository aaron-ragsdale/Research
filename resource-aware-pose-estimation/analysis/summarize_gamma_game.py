"""Compare two ReactionTimeCV runtime exports; medians of active window summaries."""
import argparse,hashlib,json
from pathlib import Path
import pandas as pd
def summarize(p):
    d=pd.read_csv(p)
    g=d[d.playing.astype(str).str.lower()=="true"]
    if g.empty: raise ValueError("No active windows")
    metrics=["luma","camera_fps","render_fps","pose_fps","inference_median_ms","inference_p95_ms","preprocess_p95_ms","frame_age_p95_ms","both_hands_fraction","round_trip_p95_ms"]
    counters=["observed_frames","submitted_frames","accepted_frames","skipped_frames","stale_results"]
    config=["hand_anchor","model","engine","delegate","camera_width","camera_height","game_mode","light_mode","enhancement"]
    return {"filename":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"windows":len(d),"active_windows":len(g),
            "active_elapsed_ms":[int(g.elapsed_ms.min()),int(g.elapsed_ms.max())],
            "configuration":g[config].drop_duplicates().to_dict("records"),
            "median_window_metrics":g[metrics].median().to_dict(),
            "mean_window_two_hands_fraction":float(g.both_hands_fraction.mean()),
            "window_counts":{k:int(v) for k,v in g[counters].sum().items()}}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("files",nargs="+",type=Path);args=p.parse_args()
    print(json.dumps([summarize(f) for f in args.files],indent=2))
