# Temporal tracking pilot | camera edge | 2026-12-24

**ID:** NEXT-02-F. Exploratory single recording.

Source: `temporal-edge-2026-12-24T20-01-08.706Z.csv`; SHA-256 `ba13eac2c46dc944403a0c81e05e9e8425b66c62dd4bf733af823cd5198974e5`. 2,400 rows, 300 frames × two sides × four policies. Media timestamp span 9,962.334 ms; Lite, requested GPU delegate. Per-frame inference median 12.7 ms, nearest-rank p95 14.6 ms (~30 samples/s). All 300 frames valid per side for every method; 299 consecutive valid steps each, no >60 px steps, no hybrid prediction/rejection, no invalid output. No independent reference annotations or exact filter settings, capture dimensions, device metadata, skipped frames or offline filter work in CSV.

| Side | Policy | Median step (px) | p95 step (px) | Max step (px) | Paired RMS vs raw (px) |
|---|---|---:|---:|---:|---:|
| Left | Raw | 2.17 | 11.97 | 28.50 | 0 |
| Left | One Euro | 1.22 | 7.99 | 23.80 | 5.16 |
| Left | Kalman | 1.82 | 9.85 | 23.24 | 3.48 |
| Left | Hybrid | 1.82 | 9.85 | 23.24 | 3.48 |
| Right | Raw | 3.32 | 10.62 | 24.43 | 0 |
| Right | One Euro | 2.62 | 7.57 | 15.99 | 6.10 |
| Right | Kalman | 3.07 | 10.50 | 17.74 | 3.67 |
| Right | Hybrid | 3.07 | 10.50 | 17.74 | 3.67 |

Consecutive valid steps use same-side timestamps <=100 ms apart; median/p95 nearest rank. Common-step comparison identical because all outputs are valid. One Euro reduced left and right p95 step 33.2% and 28.7% respectively. Raw left x range approximately 516–622 px, right 77–196 px; actual capture dimensions absent, so cannot quantify distance to image boundary or establish that all observations are near edge. This guided edge recording did not reproduce large jumps or missing landmarks previously reported in live gameplay. Differences in movement, framing, orientation, occlusion, model or game code remain possible confounds. Step magnitude is not accuracy and this single clip is not a controlled center-versus-edge comparison.

**Decision:** retain parameters and all four methods; proceed to face occlusion, crossing and reentry. Follow-up matched central/edge positions with comparable speed, orientation and actual capture dimensions; add independent labels. No SDK/game changes.

Source data remain private; aggregate findings only are recorded here.
