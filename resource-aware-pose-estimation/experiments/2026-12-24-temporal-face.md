# Temporal tracking pilot | hands crossing face | 2026-12-24

**ID:** NEXT-02-G. Exploratory single recording.

Source: `temporal-face-2026-12-24T20-10-28.849Z.csv`; SHA-256 `be18a8fdc572571cbf99c765c0758260976d552663428a6d695404165c8fd7ac`. 2,400 rows, 300 frames × two sides × four policies. Media timestamp span 9,962.767 ms; Lite, requested GPU delegate. Per-frame inference median 13.8 ms, nearest-rank p95 15.6 ms (~30 samples/s). All policies valid 595/600 observations (99.17%); left valid throughout; right missing first five frames, first valid at 166.7 ms. No subsequent invalid outputs. No independent reference annotations or exact filter settings, capture dimensions, device metadata, skipped frames or offline filter work in CSV.

| Side | Policy | Valid / 300 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 300 | 299 | 8.45 | 34.23 | 73.43 | 3 | 0 |
| Left | One Euro | 300 | 299 | 7.41 | 24.68 | 57.72 | 0 | 10.76 |
| Left | Kalman | 300 | 299 | 9.33 | 22.53 | 49.40 | 0 | 9.19 |
| Left | Hybrid | 300 | 299 | 9.33 | 22.53 | 43.56 | 0 | 10.27 |
| Right | Raw | 295 | 294 | 8.28 | 25.71 | 53.56 | 0 | 0 |
| Right | One Euro | 295 | 294 | 7.17 | 23.45 | 37.40 | 0 | 10.20 |
| Right | Kalman | 295 | 294 | 8.82 | 22.88 | 34.47 | 0 | 7.97 |
| Right | Hybrid | 295 | 294 | 8.82 | 22.88 | 34.47 | 0 | 7.97 |

Same-side consecutive valid steps <=100 ms apart; nearest-rank median/p95. Common-step metrics identical to per-policy metrics due to matching output availability. One left extreme-innovation rejection at frame 79, 2.599 s; substituted a predicted point 95.87 px from the raw observation. No anatomical gate activation or other predictions. Greatest raw left step 73.43 px at frame 267 (8.863 s), distinct from rejection. All filters eliminated >60 px steps; Kalman variants had slightly lower p95 than Euro but Euro lower median. Strong availability does not imply landmark localization or identity accuracy. These data do not reproduce the large tracking disruption reported in live ReactionTimeCV; no images/visibility labels confirm the actual degree of occlusion. The rejected event could be measurement error or genuine fast movement; independent reference needed.

**Decision:** retain four estimators and unchanged settings, continue arms crossing and reentry. Later use annotated frames and matched model/anchor comparisons to distinguish pose-estimation errors, association/identity errors, and downstream game mapping. No SDK/game changes.

Source data remain private; aggregate findings only are recorded here.
