# Temporal tracking pilot | direction reversal | 2026-12-24

**ID:** NEXT-02-E. Exploratory single recording.

Source: `temporal-reverse-2026-12-24T19-39-38.318Z.csv`; SHA-256 `ea8c5fea918bb94a428240d869907851014b0694d505e845d49b4ec2021d5624`. 2,392 rows, 299 frames × two sides × four policies. Media timestamp span 9,929.233 ms; Lite, requested GPU delegate. Per-frame inference median 12.6 ms, nearest-rank p95 15.4 ms, ~30.0 samples/s (298 intervals / 9.929 s). Raw both wrists valid throughout. No independent reference annotations or exact filter settings, capture dimensions, device metadata, skipped frames or offline filter work in CSV.

| Side | Policy | Valid / 299 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 299 | 298 | 15.32 | 83.87 | 217.18 | 36 | 0 |
| Left | One Euro | 299 | 298 | 10.27 | 52.92 | 187.61 | 10 | 17.35 |
| Left | Kalman | 299 | 298 | 12.81 | 54.44 | 115.29 | 7 | 24.93 |
| Left | Hybrid | 289 | 278 | 9.88 | 45.40 | 72.06 | 3 | 43.74 |
| Right | Raw | 299 | 298 | 12.32 | 66.18 | 109.93 | 24 | 0 |
| Right | One Euro | 299 | 298 | 9.73 | 58.76 | 94.13 | 13 | 14.36 |
| Right | Kalman | 299 | 298 | 12.03 | 53.99 | 82.29 | 8 | 21.01 |
| Right | Hybrid | 291 | 282 | 10.14 | 44.24 | 102.41 | 3 | 35.85 |

Consecutive valid steps use same-side timestamps <=100 ms apart; median/p95 nearest rank. Hybrid left: 34 extreme-innovation and 3 anatomy+innovation rejections; 27 predictions, 10 withheld outputs. Right: 27 extreme-innovation and 4 anatomy+innovation rejections; 23 predictions, 8 withheld. Total 68 rejected, 50 predicted, 18 withheld; 580/598 valid (96.99%). On the intersection of valid consecutive steps across all methods (278 left, 282 right), left p95 raw/Euro/Kalman/hybrid = 83.97/52.92/52.81/45.40 px, maxima 217.18/187.61/115.29/72.06 px and >60 px counts 34/9/6/3. Right common p95 = 65.09/55.08/51.04/44.24 px, maxima 100.53/93.89/80.63/102.41 px and counts 20/10/6/3. Hybrid reduced large step counts from 54 to 6 on common steps (~88.9%); it also increased disagreement with raw estimates compared with other methods. Large steps are not automatically tracking errors, especially during genuine direction changes. Extreme predicted innovation does not prove a bad observation; constant-velocity prediction and gating could reject legitimate acceleration. No actual reversal-specific overshoot, latency or accuracy measurement without independent reference.

**Decision:** retain all four methods with unchanged settings, continue edge/face/cross/reentry tasks. After this ablation, isolate valid abrupt direction changes and evaluate confidence/geometry-informed gating, adaptive process noise and bounded recovery; compare against manually labeled reference and actual contact timing. Do not pick hybrid solely due to step suppression. No SDK changes.

Source data remain private; aggregate findings only are recorded here.
