# NEXT-02-J2 | Three repeat anchor-mode runtime pilots, 2026-12-24

Following the short [projected-hand pilot](2026-12-24-projected-hand-game.md), three live Classic rounds were exported. The CSV reports SDK 0.10.36-rc.20260613, smooth model, worker/GPU, 640×360 camera, light enhancement off, projection extension 0.35. Code provenance associated with ReactionTimeCV e2df854; exact loaded commit not included in exports. Actual browser/hardware identity and target/hit events not exported.

| Selected anchor | Active windows | Pose FPS | Render FPS | Inference median (ms) | Inference p95 (ms) | Frame-age p95 (ms) | Mean window two-hand fraction | Stale results |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| wristEuro | 30 | 29.0 | 60.0 | 27.375 | 29.85 | 31.40 | 99.78% | 0 |
| projected | 30 | 29.5 | 60.0 | 27.600 | 30.15 | 31.60 | 97.78% | 0 |
| projectedEuro | 29 | 29.0 | 60.0 | 27.400 | 29.30 | 31.30 | 96.51% | 0 |

Metrics are medians of active telemetry-window summaries (not pooled frame percentiles); two-hand fraction is the unweighted mean of the reported window fraction, not accuracy. WristEuro 30 windows, projected 30, projectedEuro 29; one round per mode in chronological order, not matched inputs or randomized. Counters can straddle telemetry boundaries (projected accepted 875 vs submitted 874); do not calculate exact frame-level acceptance from these sums. No independent spatial reference, anchor traces or gameplay event outcomes. Similar throughput does not establish equivalent accuracy. WristEuro had the highest mean reported two-hand fraction in these particular rounds.

Private source inventory:
- reach-performance-2026-12-24T21-19-25-008Z.csv; SHA-256 e9b22bdb110135893534f9de87ed3c511ac8ee7c92107540ab932846fccc0b7f
- reach-performance-2026-12-24T21-20-37-678Z.csv; SHA-256 d73b936345855535038c2225a4248a9f1e45cfed2c839f10152346ec0687a450
- reach-performance-2026-12-24T21-21-52-346Z.csv; SHA-256 398a117008902a86c23ac83763730c0eced5d8cde094246b61528a652b00561e

Reproduce with `python analysis/summarize_anchor_runtime.py CSV1 CSV2 CSV3`. [Aggregate JSON](../results/anchor-runtime-repeats.json).

## Next spatial study (proposed, not implemented or validated)

1. Check camera-to-game mapping with calibration points, mirror once, aspect ratio and crop transform tests. Collect synchronized image annotations and independent target contacts.
2. Compare measured wrist raw/Euro/Kalman, direct full-frame hand model, and pose-guided hand-region inference from original high-resolution source pixels (not upscaled low-resolution pixels). Choose a consistent palm or wrist reference per accuracy endpoint. Use padded ROIs and full-frame reacquisition; preserve identity and reject stale/occluded predictions for scoring.
3. Evaluate continuous pose+hands versus scheduled/uncertainty-triggered refinement at matched compute budgets. Measure crop misses, hand identity switches, pixel error and normalized error, occlusion recovery, latency/lag, missed/false hits, device throughput and sustained execution. Optical flow is a separate optional ablation, not a synthetic substitute for true hand observations.
4. Freeze thresholds before held-out evaluation, counterbalance game conditions and separate subjective experience from quantitative outcomes. No SDK or game changes made.


## Lighting context supplied by the developer (2026-12-24)

The developer reported that improved lighting made the models, including the simulated hand, work substantially better on later trials. Retrospective telemetry supports an association, not a causal estimate:

| Trial | Median reported luma (0–255) | Active window luma range | Mean window both-hands fraction |
|---|---:|---:|---:|
| NEXT-02-J1, projectedEuro (earlier) | 107 | 104–110 | 78.23% |
| NEXT-02-J2, wristEuro | 113 | 107–119 | 99.78% |
| NEXT-02-J2, projected | 113.5 | 108–116 | 97.78% |
| NEXT-02-J2, projectedEuro | 111 | 108–115 | 96.51% |

All report light_mode=off (software enhancement disabled); illumination was not experimentally randomized or measured in lux, and luma is an image statistic affected by exposure, clothing, background, and camera response. Later runs differ in active duration and movements, so the 18.28 percentage-point projectedEuro difference is descriptive (rounded) and may also reflect task/occlusion differences. No synchronized spatial ground truth. Do not conclude the projection is intrinsically inferior or that lighting alone explains improvement. Retain projected variants as research conditions; hold camera/framing/lighting fixed for algorithm comparison and separately vary lighting with repeated counterbalanced trials. Log actual luma and lighting arrangement, report coverage, reference error, association, and latency; record camera exposure if available.
