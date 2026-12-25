# iPad ReactionTimeCV live retest, 2026-12-25

One Classic round following the [camera timing investigation](2026-12-25-ipad-camera.md). Build not logged. Worker CPU, smooth model, 640×360, fingers, enhancement off.

Filtered each export independently to playing=true. In 30 performance windows, 900 frames observed, 899 submitted and accepted, one skipped, zero stale or overwritten. Mean pose 29.97 FPS and render 59.94 FPS. Per-window median inference 20–21 ms, p95 21–22 ms. No render gaps over 50 ms.

899 paired anchor samples. Score eligible on 869 per side, 842 both, 3 neither. Longest continuous losses were right 11 samples at 7.87–8.21 s and left 14 at 24.65–25.08 s from first playing sample. Availability does not establish accuracy or visibility. A successful run does not isolate the effect of the scheduler patch. Repeat with annotated reaches before tuning filters.

Sources: reach-performance-2026-12-25T19-07-51-352Z.csv and reach-anchor-trace-2026-12-25T19-07-58-157Z.csv.
