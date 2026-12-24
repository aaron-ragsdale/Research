# NEXT-03-S2-A | First adaptive refinement rapid test, previous webcam baseline (2026-12-24)

Source refinement-rapid-comparison-2026-12-24T22-33-48.793Z.csv, SHA-256 abefe6f4467669b4419f5d4356e0b5be45b3892bb700bdfd4c79c8e543351ff4 (private). CVModelLab d2542e2 refinement page, user reports last test with prior webcam before external-camera comparison. Exact camera model not exported. Actual source 1280×720, 150 samples, 9.963s, median source interval 66.634ms, Lite/GPU requested, ROI 2.1, raw input. Five actual worker sessions, fixed order, same source clip. No wrist reference labels. Hardware and illumination not independently measured.

| Policy | Fused valid / 300 | Hand-model calls | Accepted hand refinements | ROI processing sum ms | Total per-frame p50 ms | Total p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| poseOnly | 300 | 0 | 0 | 1.1 | 16.80 | 19.70 |
| continuous | 300 | 300 | 136 | 6565.4 | 58.35 | 120.69 |
| fixed5 | 300 | 100 | 44 | 2753.0 | 28.65 | 124.50 |
| fixed10 | 300 | 200 | 92 | 5225.4 | 59.25 | 135.21 |
| adaptive | 300 | 53 | 20 | 1429.3 | 27.30 | 73.07 |

Adaptive 53 vs continuous 300 actual hand calls (82.33% reduction); summed ROI component timing 1429.3 vs 6565.4ms (78.23% reduction). Compared with fixed5 adaptive calls reduced 47%, fixed10 73.5%. Adaptive used 20/53 successful associated hand measurements, compared with continuous 136/300. Fused hand measurement fraction 20/300 (6.67%) vs 136/300 (45.33%); remaining coordinates come from current pose wrist. Pose-only also available 300/300, so adaptive provides no demonstrated coverage gain here. Triggers: rapid movement 27, periodic refresh 24, acquisition/reentry 2. No other adaptive triggers on this particular recording.

All 298 common consecutive per-hand steps available. Matched p95 adaptive 117.35, continuous 117.35, fixed10 117.35, fixed5 117.01, poseOnly 117.01 source px. Similar displacement is not accuracy/no latency evidence; no annotations. Temporal switching between model wrist definitions may introduce offsets; do not claim accuracy equivalence. Fixed-order timings can vary across sessions due load/warmup, including pose-only p50 16.7 vs adaptive pose p50 26.3; total times include cold frames. Offline 15 Hz sampled input, no live render/scoring or device utilization. P95 adaptive 73.07 ms exceeds 30 Hz period, and exceeds 15 Hz nominal period 66.7 ms; cannot conclude sustained real-time speed. Need matched visible wrist labels, repeat stationary/rotation/occlusion, capture with both cameras at matched resolutions, record camera device and lighting. No SDK promotion.

Reproduce `python analysis/summarize_refinement_rapid.py CSV` ([aggregate JSON](../results/refinement-rapid.json)).
