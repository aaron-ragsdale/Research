"""Summarize active gameplay windows for repeat anchor-mode runtime pilots."""
import argparse
import hashlib
import json
from pathlib import Path
import pandas as pd

def summarize(path):
    df = pd.read_csv(path)
    g = df[df.playing.astype(str).str.lower() == "true"]
    if g.empty or g.hand_anchor.nunique() != 1:
        raise ValueError(f"Expected one active anchor condition in {path}")
    fields = ["camera_fps", "render_fps", "pose_fps", "inference_median_ms",
              "inference_p95_ms", "frame_age_p95_ms", "render_gap_p95_ms", "both_hands_fraction"]
    counts = ["observed_frames", "submitted_frames", "accepted_frames", "skipped_frames", "stale_results"]
    return {"filename": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "anchor": g.hand_anchor.iloc[0], "windows": len(df), "active_windows": len(g),
            "active_elapsed_ms": [int(g.elapsed_ms.min()), int(g.elapsed_ms.max())],
            "median_window_summaries": g[fields].median().to_dict(),
            "mean_window_both_hands_fraction": float(g.both_hands_fraction.mean()),
            "minimum_window_both_hands_fraction": float(g.both_hands_fraction.min()),
            "window_counter_sums": {k:int(v) for k,v in g[counts].sum().items()}}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    print(json.dumps([summarize(p) for p in args.files], indent=2))
