# iPad Full replay, 2026-12-25

Chrome iPad. Runs 5–8, clip-1798227970146, 120 frames × 8 loops, 32.016 s each. Camera 1280×720, replay 640×360. All CSV fields match JSON. Runs 1–4 repeat the [Lite results](2026-12-25-ipad-execution-lite.md) on a different clip and are not additional trials.

| Requested path | Processed / 960 | Median / p95 inference ms | p95 replay age ms | Render callbacks/s | p95 render gap ms |
|---|---:|---:|---:|---:|---:|
| Main CPU |960|27 / 30|39|39.91|32|
| Main GPU |960|20 / 24|30|59.77|25|
| Worker CPU |641|37 / 38|68|59.98|17|
| Worker GPU |960|19 / 25|40|59.97|17|

No Full render gaps above 50 ms. Wrist visibility 100% on processed frames only. Main GPU had fresher results, worker GPU steadier callbacks. Worker CPU skipped 33.2% despite smooth rendering. Evaluate both GPU requests in live play. Delegate use unverified. Single fixed order, no spatial labels or physical latency measurement. Repeat Lite and Heavy on retained Full clip for paired comparisons.

Sources execution-benchmark (1).json and execution-benchmark (1).csv.
