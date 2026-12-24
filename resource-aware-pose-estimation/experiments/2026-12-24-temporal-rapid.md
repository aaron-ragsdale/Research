# Temporal tracking pilot | rapid reaching | 2026-12-24

**ID:** NEXT-02-D. Exploratory single recording.

Source: `temporal-rapid-2026-12-24T19-31-21.294Z.csv`; SHA-256 `087a8168f35a9aef95872858e40808c1cf2cd6a0ac1abf820f29ba41846875e9`. 2,384 rows, 298 frames × two sides × four policies. Media timestamp span 9,962.633 ms; Lite, requested GPU delegate. Per-frame inference median 12.8 ms, nearest-rank p95 15.0 ms, ~29.9 samples per second (297 intervals / 9.963 s). Left raw all frames valid; right raw missing first frame. No independent reference annotations or exact filter settings, device metadata, capture dimensions, skipped frames, or offline filter work in CSV.

| Side | Policy | Valid / 298 | Steps | Median (px) | p95 (px) | Max (px) | >60 px | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Left | Raw | 298 | 297 | 13.29 | 52.09 | 137.79 | 10 | 0 |
| Left | One Euro | 298 | 297 | 10.26 | 40.71 | 107.82 | 3 | 13.85 |
| Left | Kalman | 295 | 293 | 13.98 | 38.31 | 93.34 | 1 | 16.37 |
| Left | Hybrid | 294 | 291 | 13.63 | 37.88 | 103.09 | 1 | 19.80 |
| Right | Raw | 297 | 296 | 8.95 | 37.69 | 124.89 | 6 | 0 |
| Right | One Euro | 297 | 296 | 7.91 | 23.40 | 102.32 | 2 | 11.40 |
| Right | Kalman | 297 | 296 | 9.56 | 32.28 | 73.26 | 1 | 11.69 |
| Right | Hybrid | 297 | 296 | 9.72 | 32.28 | 96.60 | 1 | 15.10 |

Consecutive valid steps have timestamps <=100 ms apart; med/p95 nearest rank. Hybrid extreme-innovation rejected 4 left and 2 right observations; 3 left and 2 right predictions, 1 left invalid due to extreme innovation. Kalman and hybrid each report three invalid left out-of-bounds outputs (not an additional rejection criterion). No anatomy+innovation rejection in this clip. On 291 common left consecutive steps, raw/Euro/Kalman/hybrid p95 = 51.33/40.71/38.31/37.88 px; maximum = 137.79/107.82/93.34/103.09 px; >60 px counts = 9/3/1/1. Right common steps = 296, same metrics as own sample. One Euro has lowest median step for each side, while Kalman variants reduce extreme step counts. Hybrid has larger max than Kalman on both sides and greater disagreement vs raw. During rapid reaching, real movement may account for large steps; lowering displacement is not evidence of improved accuracy. Out-of-bounds estimates and withheld outputs are important interaction availability failures. No actual motion lag or contact accuracy measured.

**Decision:** keep all four configurations and record sharp reversals next; check whether constant-velocity assumptions create overshoot and assess with independent labels before selecting filters. Preserve invalid outputs and distinguish a withheld interaction point from a successful prediction. No SDK/game changes.

Source data remain private; aggregate findings only are recorded here.
