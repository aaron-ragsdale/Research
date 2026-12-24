# Temporal tracking pilot | leaving and reentering frame | 2026-12-24

**ID:** NEXT-02-I. Exploratory single recording.

Source: `temporal-reentry-2026-12-24T20-15-06.687Z.csv`; SHA-256 `06385257a5cc885abe05f8cf48cec87b1cd60e73bef98b32e50ddec539fa48ac`. 2,368 rows, 296 frames × two sides × four policies. Media timestamp span 9,962.766 ms; Lite, requested GPU delegate. Per-frame inference median 12.6 ms, nearest-rank p95 15.7 ms (~29.6 samples/s). No independent reference annotations or exact filter settings, capture dimensions, device metadata, skipped frames or offline filter work in CSV.

| Side | Policy | Valid / 296 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 246 | 230 | 12.74 | 84.10 | 238.45 | 22 | 0 |
| Left | One Euro | 246 | 230 | 10.29 | 62.28 | 200.17 | 12 | 16.42 |
| Left | Kalman | 244 | 227 | 11.93 | 55.82 | 128.98 | 10 | 24.57 |
| Left | Hybrid | 260 | 250 | 11.62 | 38.68 | 84.74 | 2 | 39.50 |
| Right | Raw | 263 | 253 | 11.69 | 104.20 | 245.42 | 20 | 0 |
| Right | One Euro | 263 | 253 | 10.01 | 67.37 | 146.94 | 14 | 14.81 |
| Right | Kalman | 262 | 252 | 11.98 | 56.44 | 88.54 | 10 | 21.32 |
| Right | Hybrid | 270 | 263 | 11.86 | 42.35 | 132.98 | 5 | 36.23 |

Same-side consecutive valid steps <=100 ms apart; nearest-rank median/p95. Raw left and right largest steps coincide at frame 156 (5.298 s). Hybrid 62 predictions (32 missing-measurement predictions, 30 gate replacements); 40 rejected observations (32 extreme innovation, 8 anatomy+innovation), ten of these withheld rather than predicted. Three ordinary Kalman out-of-bounds invalid outputs, one hybrid out-of-bounds. Longest left raw gap 23 frames (214–236; first missing to next valid 765.9 ms) and hybrid gap 22 frames (215–236; 733.1 ms). Right raw longest gap 13 frames (268–280; 432.8 ms), hybrid length 14 frames (267–280; 466.2 ms). Actual visibility interval and reacquisition latency relative to physical reentry not measurable. Common consecutive steps 215 left and 246 right; left p95 raw/Euro/Kalman/hybrid 72.28/54.46/49.11/36.64 px and >60 px counts 14/10/6/1; right p95 76.53/58.58/50.00/36.32 px and counts 18/12/7/4. Hybrid offers 530/592 valid vs raw 509/592 but prediction availability is not accuracy. 

**Decision:** all nine task pilots completed. Keep original estimators and settings as archived baselines. See [consolidated temporal pilot](2026-12-24-temporal-summary.md) for evidence, limitations, and next experimental priorities. No SDK/game changes.

Source data remain private; aggregate findings only are recorded here.
