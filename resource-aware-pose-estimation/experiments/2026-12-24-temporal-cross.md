# Temporal tracking pilot | arms crossing | 2026-12-24

**ID:** NEXT-02-H. Exploratory single recording.

Source: `temporal-cross-2026-12-24T20-13-50.311Z.csv`; SHA-256 `e0b460956d4fd28ea1971c889505947b6715ee9e257d915081ca4d5d1ceb0cdf`. 2,400 rows, 300 frames × two sides × four policies. Media timestamp span 9,962.700 ms; Lite, requested GPU delegate. Per-frame inference median 13.1 ms, nearest-rank p95 14.5 ms (~30 samples/s). Raw left missing 84 frames in 11 runs; right missing 3 isolated frames. Longest raw left dropout frames 220–253 (34 missing), 1132.7 ms from first missing to next valid. No independent reference annotations or exact filter settings, capture dimensions, device metadata, skipped frames or offline filter work in CSV.

| Side | Policy | Valid / 300 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 216 | 204 | 10.71 | 43.92 | 105.50 | 6 | 0 |
| Left | One Euro | 216 | 204 | 6.29 | 25.75 | 73.43 | 1 | 11.85 |
| Left | Kalman | 215 | 202 | 8.97 | 28.68 | 55.88 | 0 | 12.11 |
| Left | Hybrid | 238 | 229 | 8.46 | 26.56 | 62.06 | 1 | 13.80 |
| Right | Raw | 297 | 293 | 7.66 | 39.01 | 123.25 | 3 | 0 |
| Right | One Euro | 297 | 293 | 5.70 | 27.10 | 75.58 | 1 | 11.02 |
| Right | Kalman | 297 | 293 | 7.01 | 26.17 | 58.88 | 0 | 11.47 |
| Right | Hybrid | 300 | 299 | 6.73 | 25.61 | 34.98 | 0 | 14.37 |

Same-side consecutive valid steps <=100 ms apart; nearest-rank median/p95. Hybrid left 24 predicted (23 during missing, 1 extreme innovation), right 5 predicted (3 missing, 2 extreme innovation), total 29. Left Kalman and Hybrid each withheld one out-of-bounds estimate in addition to unavailable measurements. Net validity 513/600 raw (85.5%), 538/600 hybrid (89.67%). Longest remaining hybrid left gap frames 222–253 (32 missing), 1066.0 ms first missing to next valid. Neither short-term prediction nor smoothing can fill all long dropouts. On common valid consecutive steps (202 left, 293 right), left p95 raw/Euro/Kalman/hybrid = 43.92/25.75/28.68/27.42 px; max 105.50/73.43/55.88/62.06, >60 px counts 6/1/0/1; right p95 = 39.01/27.10/26.17/25.61, maxima 123.25/75.58/58.88/34.98, counts 3/1/0/0. Valid output availability is not validated tracking accuracy, particularly during occlusion. Without full-pose landmarks/visibility or labeled frames, cannot distinguish actual occlusion from inference failure or left-right identity errors. The left side was substantially more affected than right.

**Decision:** complete reentry recording before changing parameters. Evaluate occlusion-specific recovery separately; compare pose model variants, inspect shoulder/elbow/wrist confidence and geometry from JSON, and investigate calibrated virtual hand landmarks and bounded motion prediction as proposed in earlier decisions. Cannot accurately infer long-occluded hand location from elbow alone; predicted points should not independently score until validated. No SDK/game changes.

Source data remain private; aggregate findings only are recorded here.
