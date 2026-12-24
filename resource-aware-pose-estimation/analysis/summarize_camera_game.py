"""Summarize active ReactionTimeCV windows for descriptive camera comparisons."""
import argparse, hashlib, json
from pathlib import Path
import pandas as pd

def summarize(p):
    d = pd.read_csv(p)
    a = d[d.playing.astype(str).str.lower() == "true"]
    if a.empty:
        raise ValueError("No active windows")
    metrics = ["camera_fps", "pose_fps", "render_fps", "inference_median_ms", "inference_p95_ms", "frame_age_p95_ms", "preprocess_p95_ms", "round_trip_p95_ms", "render_gap_p95_ms", "luma"]
    counters = ["observed_frames", "submitted_frames", "accepted_frames", "skipped_frames", "stale_results", "overwritten_results", "render_gaps_over_50ms"]
    config = ["sdk_version", "engine", "delegate", "requested_engine", "requested_delegate", "model", "camera_width", "camera_height", "hand_anchor", "enhancement", "light_mode", "game_mode"]
    return {
        "filename": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        "active_windows": len(a), "active_elapsed_ms": [int(a.elapsed_ms.min()), int(a.elapsed_ms.max())],
        "configuration": a[[c for c in config if c in a]].drop_duplicates().to_dict("records"),
        "median_window_metrics": a[metrics].median().to_dict(),
        "mean_window_two_hands_fraction": float(a.both_hands_fraction.mean()),
        "windows_full_two_hands": int(a.both_hands_fraction.eq(1).sum()),
        "window_counts": {c: int(a[c].sum()) for c in counters},
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    print(json.dumps([summarize(p) for p in args.files], indent=2, allow_nan=False))
