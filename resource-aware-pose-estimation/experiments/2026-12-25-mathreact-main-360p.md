# MathReact main GPU 360p pilot (NEXT-04-MATH-B2)

2026-12-25, 17:58:08 UTC. Single exploratory live run associated with MathReact 58140f4; MediaPipe 0.10.36-rc.20260613. See [A worker 360p](2026-12-25-mathreact-baseline.md) and [B1 main 1080p](2026-12-25-mathreact-main-1080p.md).

## Source inventory (private originals; aggregate only published)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T17-58-08-163Z.json | d719c2cc94e6ffd90297027bdc3ae15dc3256db514c2c08e085585e8cb99e9f3 |
| mathreact-results (2).csv | a5f02d031eb5291ff0d8b2eb7330fa6990166ec541c058fb246ebc076216b081 |

No truncation. Same reported browser and Intel Mac metadata, EMEET C960, requested and delivered 640×360 at 30 fps. Pose Lite, main/GPU, 30 FPS cap, raw, both hands, centroid, one player, gamma off, background 30%. All 64 gameplay render windows main/GPU, no fallback. Accepted-event luma p50 88 (p5–p95 81–90) vs A 83 (82–88). Same nominal parameters and actual camera dimensions as A except selected backend; light and live movements not controlled. Game mode and nominal duration unlogged.

## Gameplay phase

| Metric | A Worker 360p | B1 Main 1080p | B2 Main 360p |
|---|---:|---:|---:|
| Observed event span (s) | 78.0163 | 64.9826 | 63.9823 |
| Observed camera opportunities | 2302 | 1916 | 1889 |
| Submitted/accepted | 1798/1798 | 1517/1517 | 1429/1429 |
| Busy skips | 504 | 0 | 0 |
| Rate-limited skips | 0 | 399 | 460 (24.35%) |
| Stale/errors | 0/0 | 0/0 | 0/0 |
| Accepted / elapsed seconds | 23.046 | 23.345 | 22.334 |
| Two eligible hands per accepted cursor result | 1798/1798 | 1504/1517 | 1429/1429 |
| Window median render FPS | 60 | 59.988 | 59.994 |
| Window mean render FPS | 59.988 | 59.542 | 59.815 |
| Median window render gap p95 (ms) | 17.4 | 17.5 | 17.4 |
| Median window camera drawing mean (ms) | .145 | .180 | .170 |
| Correct / all CSV outcomes | 32/40 | 22/40 | 24/26 |

B2 26 emitted contacts and 26 answers (24 correct, 2 wrong), no missed rows. 1,429 ready observations and each holds two eligible hands; not ground-truth accuracy. One stale in countdown excluded.

| B2 stage (ms) | p50 | p95 | p99 |
|---|---:|---:|---:|
| Model inference | 20.6 | 24.16 | 28.588 |
| Callback-to-result age | 21.5 | 25.26 | 31.188 |
| Detector prep | 0 | 0 | 0 |
| Intermittent light probe | 0 | 4.38 | 10.6 |

Worker transfer timings not applicable on main. Percentiles NumPy linear interpolation. Two model calls / 7 ages >33.33 ms. B2 chronological thirds inference p50 20.6/20.15/20.8, p95 24.14/24.725/23.825; no similar late tail spike to A in this run. Model-call timing includes runtime/input overhead, not GPU kernel only; age measured from callback not capture/exposure.

Equal first 60 s using source timestamps: A / B1 / B2 accepted 1444 / 1402 / 1343 (24.07 / 23.37 / 22.38/s). Inference p50/p95 30.1/38.7, 16.3/22.895, 20.5/24.1 ms. Age p50/p95 31.9/42.605, 17.6/28.8, 21.4/25.2 ms. 60 render windows each. Min/mean render FPS A 59.946/60.0, B1 54/59.585, B2 58.982/59.868. Maximum window p95 gap 17.6 / 33.4 / 17.7 ms; windows with p95 gap >20 ms 0 / 2 / 0. This is duration matching only, not identical video or movement.

## Interpretation / next

Matched capture resolution comparison A vs B2 yields 32.0% lower median model-call time on main (30.3 → 20.6 ms), 32.8% lower median result age (32 → 21.5 ms). Rendering remained near 60 FPS in both. The two live runs differ in lighting, order, movement, and observed duration; repeat in alternating order, do not claim a universally superior backend. Main 1080p was faster than main 360p in these runs; fixed model tensor dimensions and differing input conversion/runtime paths may contribute, but no isolated causal evidence. The main path directly receives video, worker receives ImageBitmap. The main configurations are scheduler-limited rather than busy-limited: test 30 cap versus unlimited at matched 30 camera FPS after completing the factorial design. Check source timestamp pacing; count observed opportunities (not unobserved sensor frames), camera callback intervals and render gaps. No default change yet.

Next B3 worker/GPU 1080p with all else held fixed. Complete 2×2 then conduct ≥3 repeated rounds per cell, alternate/randomize order, matched video replay if feasible, and evaluate task-specific spatial/contact accuracy against independent labels. Hidden-camera comparison still pending. No SDK changes.
