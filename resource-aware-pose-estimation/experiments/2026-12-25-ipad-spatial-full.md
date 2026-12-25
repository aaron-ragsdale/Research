# Matched cross-body replay, iPad

Applied the Full export's 70 wrist labels (39 left, 31 right across 50 frames) to both exports of spatial-cross-raw-2026-12-25T20-05-40.864Z (original Lite, suffix (1) Full). All 95 sample times match. CSV x/y matched JSON. Raw 1280×720, GPU requested, target 10 Hz. This supersedes the [six-label comparison](2026-12-25-ipad-spatial-cross.md) for accuracy.

Raw pose paired on 67 labels. Lite vs Full RMSE 40.48 vs 27.77 px, median distance 22.4 vs 21.2, maximum 152.3 vs 89.9. Median offline pose time 18 vs 21 ms. Swapping predicted sides reduced summed distances to both manual wrists in Lite on CSV frames 57 and 92 (2/19 evaluable), Full 0/20. Inspect manually before inferring identity switches.

| Method | Lite / Full predictions of 70 | Lite / Full RMSE px on 52 shared labels across all methods |
|---|---|---|
|Pose|68 / 69|25.54 / 21.28|
|One Euro|68 / 69|35.87 / 28.82|
|Kalman|68 / 69|29.78 / 23.11|
|Full-image hand|57 / 58|28.86 / 15.05|
|Cropped hand|61 / 62|23.80 / 15.58|

Common subset excludes failures. Hand estimates depend on pipeline association and crops. One clip, correlated samples, no causal attribution. Reuse labels for Heavy.