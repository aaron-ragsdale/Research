# MathReact worker baseline (NEXT-04-MATH-A)

2026-12-25 | One exploratory live gameplay session, exported 17:39:18 UTC. Implementation associated with [MathReact 58140f4](https://github.com/aaron-ragsdale/MathReact/commit/58140f4d5bc072ffb36235f0bd9c8c6cf2ca46bb); runtime 0.10.36-rc.20260613. Developer reported improved gameplay after the update; this report is not a controlled comparison.

## Sources (immutable private originals supplied in conversation)

| Source basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T17-39-18-526Z.json | 0c456264061b577457e917a7049ce671936dcf6167a2d526e1150a90213a01fc |
| mathreact-results.csv | a6d34184a083bb8454560b95aef2f32fb9933d1d1066bcdabb3dd77474704411 |

Raw exports remain private; this entry releases aggregate data only. No trace truncation. Chrome 159 user agent on an Intel Mac, 6 logical cores, browser-reported deviceMemory 32 GB (not independently verified), DPR 2. EMEET C960 selected, actual 640×360 at 30 fps. Pose Lite, Auto resolution (requested 360p), preferred worker/GPU, 30 FPS camera and inference cap, raw filter, both hands, centroid, one player, gamma off, full playfield at 30% opacity. Actual worker/GPU on all 78 gameplay render windows, no reported fallback. Luma p50 83/255 (p5–p95 82–88 for accepted events). The intended task was 60 seconds; the observed gameplay event timestamp span is 78.0163 s, not a verified 60-second round. Game mode and nominal duration not recorded.

## Gameplay phase only

| Metric | Result |
|---|---:|
| Gameplay timestamp span, seconds | 78.0163 |
| Observed camera opportunities (submitted + busy + limited) | 2302 |
| Submitted / accepted | 1798 / 1798 |
| Busy skips | 504 (21.894%) |
| Limited skips / stale / errors | 0 / 0 / 0 |
| Accepted / observed | 78.106% |
| Accepted per elapsed second | 23.046 |
| Both eligible hands among accepted cursor observations | 1798/1798 (100%) |
| Render FPS median (p5–p95; 78 one-second windows) | 60.0 (59.96–60.05) |
| Tracking FPS window median | 25 |
| Camera FPS window median | 30 |
| Render gap p95 (median across window p95 values), ms | 17.4 |
| Mean camera drawing call time (median across window means), ms | 0.145 |

| Stage (ms) | p50 | p95 | p99 |
|---|---:|---:|---:|
| Model inference | 30.30 | 43.615 | 68.703 |
| Callback-to-result age | 32.00 | 45.415 | 71.863 |
| ImageBitmap creation | 0.50 | 0.80 | 0.90 |
| Worker round trip | 30.70 | 44.015 | 70.412 |
| Detector preprocessing | 0 | 0 | 0.1 |
| Light probe (all accepted events; intermittently sampled) | 0 | 2.915 | 6.303 |

Percentiles use linear interpolation of accepted events (NumPy default). Stage durations overlap; RPC includes model work and message transport. CPU draw timing excludes potential deferred graphics work. Model-call timing includes runtime overhead and is not a direct GPU kernel timing. Result age starts at callback timestamp and excludes exposure latency. 310/1798 model times exceed 33.33 ms; 559/1798 result ages exceed 33.33 ms. Chronological thirds of accepted calls (600/599/599): inference p50 30.1/29.9/31.0 ms; p95 37.91/36.21/57.21 ms. Sustained tail behavior warrants repeating with matched durations; cause is unmeasured. One stale result occurred in countdown (excluded from gameplay analysis).

40 game contacts and 40 CSV answers, 32 correct and 8 wrong, 80% answer accuracy, right 19/26 correct and left 13/14 correct. Answer correctness reflects math choices plus interaction, not CV precision. No independent landmark or contact labels; 100% hand eligibility is conditional on accepted inference results, not coverage on skipped frames or ground-truth accuracy.

## Interpretation and next comparison

The architecture maintained near-60 FPS rendering despite 21.9% busy skips and ~23 accepted results/s. Bitmap creation is small compared with model-call time on this run. This supports testing render/inference decoupling directly; it does not establish causality or generalize across devices. Do not add adaptive prediction or change model before obtaining the matched main-thread comparison. Test B: same capture, lighting, game mode, duration and movements, switch only Inference to Main thread, keep GPU, record actual delegate. Repeat A/B in alternated order (three each minimum), compare equal observed windows and report tail latency, render gaps, skips, eligibility and subjective usability. Test C changes only camera view from full playfield to hidden while returning to worker. Preserve working baseline and collect independently labeled spatial/contact accuracy later.
