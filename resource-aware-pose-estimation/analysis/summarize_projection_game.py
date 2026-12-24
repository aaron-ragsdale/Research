"""Summarize the single contiguous active gameplay segment of NEXT-02-J1."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

METHODS = ["fingers","wrist","wristEuro","wristKalman","wristHybrid","projected","projectedGuarded","projectedEuro"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("performance", type=Path)
    args = parser.parse_args()
    trace = pd.read_csv(args.trace)
    performance = pd.read_csv(args.performance)
    active = trace[trace.playing.astype(str).str.lower() == "true"].copy()
    windows = performance[performance.playing.astype(str).str.lower() == "true"]
    if active.empty or windows.empty:
        raise ValueError("No active gameplay")
    if not active.groupby("hand").elapsed_ms.apply(lambda x: x.is_monotonic_increasing).all():
        raise ValueError("Non-monotonic timestamps")
    # Restrict consecutive steps to rows that were both active in the original trace.
    previous_playing = trace.groupby("hand").playing.shift().reindex(active.index)
    dt = trace.groupby("hand").elapsed_ms.diff().reindex(active.index)
    eligible = dt.between(1, 100) & (previous_playing.astype(str).str.lower() == "true")
    steps, valid = {}, {}
    for method in METHODS:
        x, y = method + "_image_x", method + "_image_y"
        valid[method] = int((np.isfinite(active[x]) & np.isfinite(active[y])).sum())
        dx = trace.groupby("hand")[x].diff().reindex(active.index)
        dy = trace.groupby("hand")[y].diff().reindex(active.index)
        z = np.hypot(dx, dy)
        steps[method] = z.where(eligible & np.isfinite(z))
    common = pd.DataFrame(steps).dropna()
    timing = ["camera_fps", "render_fps", "pose_fps", "inference_median_ms",
              "inference_p95_ms", "frame_age_p95_ms", "render_gap_p95_ms"]
    counts = ["observed_frames", "submitted_frames", "accepted_frames", "skipped_frames", "stale_results"]
    result = {
        "sources": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (args.trace, args.performance)},
        "trace_rows": len(trace), "performance_windows": len(performance),
        "active_rows": len(active), "active_windows": len(windows),
        "active_elapsed_ms": [int(active.elapsed_ms.min()), int(active.elapsed_ms.max())],
        "common_steps": len(common),
        "methods": {m: {"finite_positions": valid[m], "common_p95_px": round(float(common[m].quantile(.95)), 2),
                        "common_steps_gt60": int((common[m] > 60).sum())} for m in METHODS},
        "guard_reasons": {str(k): int(v) for k,v in active.guard_reason.fillna("accepted").value_counts().items()},
        "selected_score_eligible": int((active.selected_score_eligible.astype(str).str.lower() == "true").sum()),
        "median_window_summaries": {k: float(v) for k,v in windows[timing].median().items()},
        "window_counts": {k: int(v) for k,v in windows[counts].sum().items()},
        "anchor_work_p95_ms": round(float(active.anchor_work_ms.quantile(.95)), 2),
    }
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
