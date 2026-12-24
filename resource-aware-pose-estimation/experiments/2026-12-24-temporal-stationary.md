# Temporal tracking pilot | stationary | 2026-12-24

**ID:** NEXT-02-A. Exploratory single recording, not a confirmatory study.

Source: `temporal-stationary-2026-12-24T19-16-00.013Z.csv`; SHA-256 `a949aac3b655d364f0aa0996d32477fdbb1c19edb8f87f8b45fefd9825371931`. 2,400 rows, 300 frames, two hands and four policies. Media timestamp span 9,962.267 ms, Lite, requested GPU delegate. 593/600 wrist observations valid in every policy. The seven invalid observations occur at acquisition (left frames 1–4, right frames 1–3). Median model call 13.45 ms and nearest-rank p95 15.30 ms, deduplicated by frame. CSV does not store filter parameter values, exact capture dimensions, camera FPS/skips, or processing time per policy. Obtain matching JSON before comparing parameter variants. No independent reference label in CSV.

| Policy | Valid | Paired steps | Median step (px) | p95 step (px) | Within-side RMS spread (px) | Paired disagreement vs raw RMS (px) | Predicted | Rejected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Raw | 593 | 591 | 3.02 | 12.56 | 11.72 | 0.00 | 0 | 0 |
| One Euro | 593 | 591 | 0.98 | 4.17 | 10.82 | 4.12 | 0 | 0 |
| Kalman | 593 | 591 | 1.83 | 6.50 | 11.90 | 3.26 | 0 | 0 |
| Hybrid | 593 | 591 | 1.83 | 6.50 | 11.90 | 3.26 | 0 | 0 |

Step distance uses consecutive valid per-side points with timestamps at most 100 ms apart. RMS spread pools distances from each side's own mean position. Raw RMS disagreement compares jointly valid outputs from identical pose observations. All results are in the lab's image-pixel coordinate system; no physical units implied. Median/p95 use nearest rank; RMS uses all valid points. One Euro reduced p95 step distance approximately 66.8% and median step distance 67.5%, but only reduced stationary RMS spread 7.6%. Slow position drift persists; spread and steps include real movement, not solely measurement noise. Kalman reduced higher-frequency step magnitude but slightly increased overall spread. The hybrid matched Kalman exactly because no prediction or rejection was exercised during this trial. Thus this stationary test cannot validate hybrid occlusion recovery. No method had steps over 60 px.

**Decision:** retain all four configurations. Next collect rapid/reversal, wrist-rotation, camera-edge and arm-crossing recordings with JSON and optional manual wrist references. Evaluate latency/overshoot, reacquisition, accuracy and coverage, not just smoothness. No SDK change based on one pilot recording; no generalizable accuracy claim.

Source data remain private; aggregate findings only are recorded here.
