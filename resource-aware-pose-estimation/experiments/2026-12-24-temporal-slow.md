# Temporal tracking pilot | slow reaching | 2026-12-24

**ID:** NEXT-02-C. Exploratory single recording.

Source: `temporal-slow-2026-12-24T19-28-45.606Z.csv`; SHA-256 `757b9134152ef4cf31f68a819e48c37bb77a1c560135b823d83bf008d16ff848`. 2,392 rows, 299 frames × two sides × four policies. Media timestamp span 9,962.6 ms; Lite, requested GPU delegate. Per-frame model call median 13.7 ms, nearest-rank p95 15.7 ms. Acquisition missing left first 2 and right first 5 frames. No independent reference annotations; exact filter settings, capture size, skipped frames and offline processing times absent from CSV.

| Side | Policy | Valid / 299 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 297 | 296 | 8.18 | 46.69 | 114.43 | 8 | 0 |
| Left | One Euro | 297 | 296 | 5.19 | 24.64 | 75.24 | 3 | 10.66 |
| Left | Kalman | 297 | 296 | 6.33 | 26.87 | 58.05 | 0 | 11.46 |
| Left | Hybrid | 294 | 290 | 6.23 | 21.44 | 42.71 | 0 | 18.88 |
| Right | Raw | 294 | 293 | 4.81 | 23.07 | 66.85 | 1 | 0 |
| Right | One Euro | 294 | 293 | 2.98 | 13.75 | 29.54 | 0 | 7.81 |
| Right | Kalman | 294 | 293 | 4.25 | 14.68 | 29.92 | 0 | 6.65 |
| Right | Hybrid | 294 | 293 | 4.25 | 14.68 | 29.92 | 0 | 6.65 |

Step distances use consecutive valid points per side, <=100 ms apart; quantiles nearest-rank. Hybrid rejected 14 left measurements (13 anatomy+innovation, 1 extreme innovation), producing 11 predictions and withholding three outputs. No right gating/prediction. Left rejection episodes clustered near 3.4–4.23 s and 7.30–7.60 s. Hybrid's lower availability can exclude large steps from its own sample. On the **intersection of valid consecutive steps** (290 left, 293 right), left p95 raw/Euro/Kalman/hybrid = 42.34/21.41/25.60/21.44 px, maxima = 114.43/75.24/54.54/42.71 px, counts exceeding 60 px = 7/2/0/0. Right values unchanged. Hybrid appears effective at suppressing extreme jumps but not proven more accurate, and its left raw disagreement is greater. No known ground truth or lag measurements. Left raw p95 was ~2.02× right (movement asymmetry is a confound).

**Decision:** retain all four conditions, keep parameters frozen and proceed to rapid/reversal/edge/occlusion tasks. Separately investigate synthetic task-specific virtual hand landmarks using elbow-to-wrist projection and anatomical collapse checks, then evaluate against wrist, fingertip and filtered controls on matched observations. Not part of the current temporal ablation; no implementation or validated benefit yet. 

Source data remain private; aggregate findings only are recorded here.
