# MathReact main-thread GPU pilot (NEXT-04-MATH-B1)

2026-12-25, one live session at 17:46:02 UTC, associated with MathReact 58140f4; MediaPipe pinned 0.10.36-rc.20260613. Compare [A: Worker/GPU 360p](2026-12-25-mathreact-baseline.md). **This is not a matched backend ablation:** A delivered 640×360, B delivered 1920×1080. Preserve B as a useful exploratory two-factor observation, not evidence of isolated backend or resolution effects.

## Source inventory (private originals, aggregate only released)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T17-46-02-711Z.json | bec516fc48286fc82b613c2997719cc5c6e506c770ed7cbb0c7369de5bcd37a4 |
| mathreact-results (1).csv | 22a95052082b1a87e73bc14bc2ab8d7ad2de13910e977da9d220853b5fd4d38c |

No truncation. Same reported Chrome/Intel Mac hardware metadata as A; EMEET C960, actual 1920×1080 at 30 fps; requested 1080p, Lite, main/GPU, 30 FPS cap, raw, both hands, centroid, gamma off, background opacity 30%. All 65 gameplay render windows and 1,517 accepted results report main/GPU, no fallback. Accepted-event luma p50 85 (p5–p95 82–88), similar but not controlled. Game mode/nominal duration not exported.

## Gameplay phase

| Metric | A (worker 360p) | B1 (main 1080p) |
|---|---:|---:|
| Observed event timestamp span (s) | 78.0163 | 64.9826 |
| Observed camera opportunities | 2302 | 1916 |
| Submitted/accepted | 1798/1798 | 1517/1517 |
| Busy skips | 504 | 0 |
| Rate-limited skips | 0 | 399 (20.82%) |
| Stale/errors | 0/0 | 0/0 |
| Accepted results/elapsed second | 23.046 | 23.344 |
| Two eligible hands among accepted cursor results | 1798/1798 | 1504/1517 (99.14%) |
| Render FPS median (window) | 60 | 59.988 |
| Render FPS mean (window) | 59.988 | 59.542 |
| Median window render gap p95 (ms) | 17.4 | 17.5 |
| Median window camera drawing mean (ms) | 0.145 | 0.180 |
| Math correct / all CSV outcomes | 32/40 | 22/40 |

B1: 39 emitted contacts, 22 correct, 17 wrong; 1 missed question in CSV. 13 one-hand, 1,504 two-hand accepted cursor observations. All 1,517 ready. One stale during countdown, excluded. Answer accuracy is not tracking accuracy.

| Stage (ms) | B1 p50 | B1 p95 | B1 p99 |
|---|---:|---:|---:|
| Model inference | 16.2 | 22.9 | 25.2 |
| Callback-to-result age | 17.6 | 28.92 | 32.42 |
| Detector prep | 0 | 0 | 0 |
| Intermittent light probe (all accepted events) | 0 | 14.8 | 20.284 |

ImageBitmap creation and worker RPC fields absent/not applicable on main. Percentiles linear interpolation (NumPy default). Timing measures model API call, not GPU kernel. Main consumes a video element; worker consumes transferred native bitmap. Timing paths differ and potential deferred input work is not independently measured. Callback result age excludes sensor latency. B1 only 1/1517 inference calls and 10/1517 result ages exceed 33.33 ms. B1 chronological thirds inference medians 16.1/16.8/16.0 and p95 22.7/23.45/22.6 ms. The higher light probe p95 (14.8 vs A 2.915 ms) suggests investigating source-dependent draw/readback cost; this is not causal evidence.

## Equal 60-second exploratory window

Filter each game's event timestamps from its earliest gameplay event to <60,000 ms later; use render windows whose end timestamps fall inside same interval. Accepted events are keyed to their source timestamp; submission boundary may differ by phase and by asynchronous completion order. First 60 sec: A 1444 accepted and B1 1402 (24.07 vs 23.37/s). A p50/p95 inference 30.1/38.7 ms, B1 16.3/22.895 ms; A p50/p95 result age 31.9/42.605, B1 17.6/28.8. Both have 60 render windows; A min/median/mean render FPS 59.946/60.0/60.000; B1 54/59.988/59.585. Maximum window p95 render gap A 17.6 vs B1 33.4 ms; windows with p95 gap >20 ms A 0/60 vs B1 2/60. These time-matched comparisons still differ in source resolution, movements, and uncontrolled live conditions.

## Next design

Complete a 2×2 GPU backend × capture resolution design: A worker/360p, B1 main/1080p measured exploratory; next B2 main/360p and B3 worker/1080p. Hold model, camera, lighting, task, nominal duration, actual delivered frame rate, and view fixed; verify actual capture and actual delegate. Then repeat all conditions at least three times in alternating/random order. Analyze frame opportunity handling (busy versus rate-limited), p50/p95 inference, result age, rendering gaps, coverage and usability; independent labels needed for spatial/collision accuracy. Do not claim that either backend is categorically faster or accuracy-equivalent, or that 1080p is faster, from these two runs. Test C hidden camera pending. SDK defaults unchanged.
