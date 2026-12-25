# MathReact Worker GPU 1080p repeat (NEXT-04-MATH-B3R)

2026-12-25, 18:07:43 UTC. Repeat [B3](2026-12-25-mathreact-worker-1080p.md), associated with MathReact 58140f4 and MediaPipe 0.10.36-rc.20260613. Purpose was to check the prior stable 30 FPS render cadence anomaly.

## Source inventory (private originals; aggregate only released)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T18-07-43-946Z.json | 2968c06b30a151cb4c692a0dc51474148beb3d965368eda3283c5d6486ddb57f |
| mathreact-results (5).csv | 5a4a6df2830b33c180e591468eed5280345eff3dae50cc938117647e12f3d788 |

No truncation. Same reported browser, Intel Mac metadata, and EMEET C960 actual 1920×1080 at 30 FPS. Pose Lite, prefer worker/GPU, 30 camera and inference cap, raw, centroid, both hands, one player, gamma off, background opacity 30%. Actual worker/GPU in all 78 gameplay render windows, no fallback. Accepted-event luma p50 90 (p5–p95 87–91), prior B3 p50 92. Monitor refresh, foreground/power/thermal state and game mode/nominal duration not exported; requested/reported settings match but system state and movements may differ.

## Gameplay phase

| Metric | B3 initial | B3R repeat |
|---|---:|---:|
| Event timestamp span (s) | 69.032 | 79.0319 |
| Observed camera opportunities | 2002 | 2328 |
| Submitted / accepted | 1803/1802 | 1153/1153 |
| Busy skips | 199 (9.94%) | 1175 (50.47%) |
| Rate-limited skips | 0 | 0 |
| Gameplay stale/errors | 0/0 | 0/0 |
| Accepted per elapsed second | 26.104 | 14.589 |
| Two eligible hands per accepted cursor result | 1790/1802 | 1153/1153 |
| Median window render FPS | 30 | 59.992 |
| Mean window render FPS | 30.000 | 59.785 |
| Median window render gap p95 (ms) | 34.1 | 17.4 |
| Median window camera draw mean (ms) | .068 | .207 |
| Median window camera FPS | 29 | 30 |
| Math correct / CSV outcomes | 27/33 | 28/33 |

33 contacts in repeat, 28 correct and 5 wrong, all cursor results ready. One countdown stale excluded; no independent spatial/contact reference.

| Stage (ms) | B3 p50 / p95 | B3R p50 / p95 / p99 |
|---|---:|---:|
| Model call | 22.4 / 41.495 | 43.8 / 86.44 / 97.332 |
| Callback-result age | 24.2 / 44.7 | 48.6 / 89.98 / 105.544 |
| Bitmap creation | .3 / .5 | .4 / .8 / 1 |
| Worker RPC | 22.7 / 41.9 | 44.4 / 87 / 97.584 |
| Detector preprocessing | 0 / 0 | 0 / 0 / .1 |
| Intermittent light probe | 0 / 14.2 | 0 / 23.38 / 31.3 |

Percentiles linear interpolation, overlapping timings, not GPU kernel/exposure duration. Repeat 795/1153 model calls >33.33 ms; 890/1153 ages >33.33 ms. Chronological thirds (385/384/384) repeat p50 32.8/35.3/68.35 ms and p95 48.48/68.185/90.91 ms; first run 19.6/18.6/26.85 and 29.9/27.9/43.7. Sustained slowdown is observed but thermal or GPU-contention attribution is not measured.

Equal first 60s using source event timestamps and render-window end: repeat 967 accepted (16.12/s), p50/p95 inference 37.1/70.52 ms, age 46.1/85.37 ms, 59 render windows mean/min 59.917/58.988 FPS; max window p95 gap 17.6 ms and 0/59 >20 ms. Initial B3 1667 accepted (27.78/s), p50/p95 21.3/29.9, age 23.5/33.9, 59 windows mean 30.000 FPS, max gap 34.3 ms, 59/59 >20 ms. Repeat countdown already near 60 FPS; initial already near 30 FPS. Display refresh/cadence anomaly did not reproduce, while model latency worsened substantially.

## Interpretation and next

Two runs with same reported backend/capture settings differ materially: model median +95.5%, accepted rate -44.1%, render cadence doubled. Do not pool these as equivalent controlled system states or assume 1080p reduces model cost. Candidate explanations include concurrent rendering GPU load, sustained thermal/power behavior, other browser/system workloads, and input/runtime path differences; none independently verified. The repeat motivates sustained, runtime-aware profiling in addition to startup hardware capability checks, with hysteresis and guardrails for any adaptation. No power or accuracy inference from throughput. Next main/GPU Lite 360p at camera 30 FPS, change only inference cap from 30 to Unlimited (compare B2), test whether rate-limited skips reduce and quality/rendering remain acceptable. Later compare background vs hidden with matched display cadence (prefer 60 FPS), repeated worker 1080p trials in alternating order, idle render baseline and actual hardware/visibility/power state when available. Keep SDK defaults unchanged.
