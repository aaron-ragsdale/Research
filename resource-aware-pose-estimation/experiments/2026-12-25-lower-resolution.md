# Lower resolution pilots, December 25, 2026

Two separate tasks and exports. Neither identifies the camera. No camera model or controlled illumination assumed. The prior game UI requested 360p via Auto with Lite. [d109a39](https://github.com/aaron-ragsdale/ReactionTimeCV/commit/d109a391f4b96301f96bdb5387d6b8cd6d3de069) subsequently exposed 360p explicitly. Verify actual video dimensions for each run.

## CAM3 live Classic

30 playing windows, Lite (smooth), GPU worker, fingers anchor, enhancement off. Compare with [previous sessions](2026-12-24-camera-resolution-game.md). Timing and rates are medians of window summaries. Coverage averages both-hands eligibility fractions.

| Delivered | Pose Hz | Inference median / p95 ms | Frame age p95 ms | Skipped / observed | Coverage |
|---|---:|---:|---:|---:|---:|
| 640×360 | 29 | 21.48 / 24.5 | 29 | 17/895 | 100% |
| 853×480 | 24.3 | 25.23 / 33.6 | 35.15 | 162/906 | 99.47% |
| 1920×1080 | 27.25 | 28.55 / 30.5 | 38.35 | 68/889 | 100% |

480p median camera/render rates were 30/60 Hz with 744 accepted results. More skips than either prior session despite lower median inference time than 1080p. Repeat alternating settings with fixed lighting, camera and motion before attributing differences to resolution. No contact labels.

## S1-C offline rotation

100 source frames at 640×360, raw Lite GPU, 200 possible side observations. Pose wrist, One Euro and Kalman each yielded 89 left and 87 right. Full-frame hand wrist yielded 31 left and 54 right from 112 candidates. Cropped hand wrist yielded 6 left and 4 right from 12 candidates across 176 crop calls. Candidate production already limits coverage before association. Inspect crop placement and hand visibility during rotation. No reference labels. These counts measure availability and cannot establish accuracy or isolate rotation or resolution effects.

[Aggregates and hashes](../results/lower-resolution.json). Run `python analysis/summarize_lower_resolution.py GAME.csv ROTATION.csv` with the private exports in that order.
