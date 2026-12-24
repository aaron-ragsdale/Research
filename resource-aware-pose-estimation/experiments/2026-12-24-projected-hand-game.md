# NEXT-02-J1 | Projected hand in live ReactionTimeCV, 2026-12-24

## Design and provenance
Exploratory single-developer live pilot of the [virtual hand anchor protocol](../protocols/virtual-hand-anchors.md). Implementation: ReactionTimeCV [e2df854](https://github.com/aaron-ragsdale/ReactionTimeCV/commit/e2df854c856410c263c6e7897f4926319666c985). The selected game anchor was projectedEuro (guarded elbow-to-wrist extrapolation with One Euro filtering); all eight candidates were calculated on the same accepted pose observations. The developer reported that the simulated hand introduced more challenges. No other anchor was played in this export.

Private sources (retain unchanged):
- reach-anchor-trace-2026-12-24T20-47-37-441Z.csv; SHA-256 bc2e7baa919a7fbd9ebbb985222d1adf25838e3bb8fabaaebb301dc4da8775ea
- reach-performance-2026-12-24T20-47-35-786Z.csv; SHA-256 ad336b9c171a96bee9b0ec7764740521a3763c3686855722815113d19de8d2ee

36,000 hand rows (trace starts at elapsed 14.308 s, ends at 661.782 s), 422 active gameplay rows (211 pose frames, elapsed 31.807–38.908 s). Seven active telemetry windows out of 653 total. Analyze active gameplay only, not idle time. MediaPipe 0.10.36-rc.20260613, model label smooth, worker/GPU reported, 640×360 input, classic mode, light enhancement off. Projection multiplier 0.35; Euro min cutoff 1.5 Hz, beta 0.015; Kalman measurement noise 6 px, acceleration noise 1200 px/s². Browser/device identity is not included in these two exports.

## Matched observations
Availability = finite image x/y among 422 potential hand observations per method. For step magnitude, take Euclidean distance between consecutive rows on the same hand, within the contiguous active segment, elapsed delta 1–100 ms. Intersection of finite step magnitudes across all eight methods contains 293 pairs. P95 uses linear quantile interpolation; large step = strictly >60 image px. Predicted positions count as available coordinates, not as score eligibility.

| Method | Finite positions / 422 | Common-step P95 (image px) | Common steps >60 px |
|---|---:|---:|---:|
| fingers | 348 | 110.58 | 31 |
| wrist | 348 | 99.41 | 25 |
| wristEuro | 348 | 47.34 | 7 |
| wristKalman | 348 | 36.79 | 4 |
| wristHybrid | 344 | 36.89 | 6 |
| projected | 347 | 115.18 | 32 |
| projectedGuarded | 321 | 115.18 | 32 |
| projectedEuro | 321 | 65.54 | 18 |

Raw projection amplified steps relative to raw wrist; projectedEuro retained 321 score-eligible observations versus 348 finite wristEuro observations. Guard reasons: 74 missing wrist/elbow, 22 forearm collapse, 4 degenerate forearm, 1 out of bounds, 321 accepted. Additional rejection relative to raw projection: 26 geometry rejections. Raw projection is closer to the original finger proxy (median 8.23 px disagreement) than raw wrist is (28.21 px), but the finger proxy is not ground truth and closer spatial agreement does not mean more reliable interaction. ProjectedEuro vs wristEuro median disagreement 34.30 px; different intended contact points.

## Runtime
Seven active telemetry windows, median of window summaries: camera 30 FPS; render 60 FPS; pose 29.5 FPS; inference median 27.75 ms; inference p95 30.0 ms; frame-age p95 31.10 ms; render-gap p95 17.5 ms. 212 observed, 209 submitted and accepted, 3 skipped, 0 stale results. Across active trace rows, anchor processing p95 0.10 ms (all candidates combined, duplicated per hand; not a projection-only overhead estimate). These observations do not show an obvious throughput bottleneck during this short pilot.

## Interpretation and decision
Fixed image-space extrapolation H = W + 0.35(W−E) amplifies wrist error and introduces elbow error. Projected forearm length can also shrink during genuine out-of-plane motion, so a collapse guard is not equivalent to an occlusion detector. These are plausible mechanisms, not verified causes of specific errors. The user's experience, lower availability and larger matched steps do not support promoting this simulated-hand configuration as the default. Preserve the experiment; compare measured wrist + One Euro and ordinary Kalman against the original finger control in counterbalanced live trials before SDK adoption. Avoid predicted-only scoring. Prefer calibrating the interaction geometry independently from landmark tracking if the wrist does not line up with target contact.

Limitations: one short active run, no ground-truth hand annotation, no target/hit event export, no independent test of latency or contact accuracy; large steps can reflect intended motion. Alternative methods were shadow outputs only, and smoothing can reduce displacement by introducing lag. Not a confirmatory efficacy result. No game or SDK changes made in response to this pilot.

Reproduce using `python analysis/summarize_projection_game.py TRACE.csv PERFORMANCE.csv` from the research-project root (pandas and numpy required).
