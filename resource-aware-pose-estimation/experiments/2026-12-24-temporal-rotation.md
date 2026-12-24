# Temporal tracking pilot | wrist rotation | 2026-12-24

**ID:** NEXT-02-B. Exploratory single recording. Developer reported particular difficulty with the left wrist.

Source: `temporal-rotation-2026-12-24T19-20-05.399Z (1).csv`; SHA-256 `6b684241499d9e9c7e136e3e0755bb1581c29d611801c58278e46fa9264f3c06`. 2,392 rows, 299 frames × two sides × four matched policies. Media timestamp span 9,929.234 ms. Lite, requested GPU delegate. Deduplicated per-frame model call median 12.4 ms, nearest-rank p95 13.2 ms. Both wrists were accepted in all 299 frames; 298 consecutive steps per side per policy, none exceeding 60 px. No hybrid rejection or prediction. Exact filter parameters, capture dimensions, skipped frames and offline filter work are not present in the CSV.

| Side | Policy | Median step (px) | p95 step (px) | Max step (px) | Paired RMS disagreement vs raw (px) |
|---|---|---:|---:|---:|---:|
| Left | Raw | 6.20 | 32.66 | 51.23 | 0.00 |
| Left | One Euro | 3.10 | 14.39 | 29.21 | 8.54 |
| Left | Kalman | 4.35 | 16.42 | 27.96 | 7.81 |
| Left | Hybrid | 4.35 | 16.42 | 27.96 | 7.81 |
| Right | Raw | 2.57 | 12.44 | 31.68 | 0.00 |
| Right | One Euro | 1.77 | 6.68 | 18.69 | 5.20 |
| Right | Kalman | 2.19 | 8.75 | 18.55 | 3.38 |
| Right | Hybrid | 2.19 | 8.75 | 18.55 | 3.38 |

Consecutive step distances use valid observations from the same side, separated by at most 100 ms; median/p95 are nearest-rank. Left raw p95 was 2.63 times right; One Euro reduced left p95 by 55.9% and right by 46.3%. Largest raw left step was at 6.73 s. Measurement availability does not imply correct localization. No distinction between actual motion and estimation errors can be made from step distances alone. The CSV contains a single reference annotation per wrist at frame 177 (5.864 s); errors in pixels for raw/Euro/Kalman/hybrid are left 53.95/57.96/64.56/64.56 and right 46.17/43.92/47.22/47.22. One labeled frame cannot establish accuracy, and label alignment needs verification.

**Decision:** retain four estimators; repeat with elbow/forearm held still, isolated left and right rotations, and swap view/position relative to camera. Collect matching JSON and annotate multiple frames (particularly before/during jumps) to separate model-side, view-side and movement-side effects. Compare Lite vs Full at matched source frames and test hand-landmark wrist fusion as a future ablation. Do not tune anatomical thresholds based solely on this clip or equate smoothness with accuracy. No SDK/game changes yet.

Source data remain private; aggregate findings only are recorded here.
