# MathReact Worker GPU 1080p pilot (NEXT-04-MATH-B3)

2026-12-25, 18:02:35 UTC. Fourth single-session exploratory cell associated with MathReact 58140f4; runtime 0.10.36-rc.20260613. See [A](2026-12-25-mathreact-baseline.md), [B1](2026-12-25-mathreact-main-1080p.md), [B2](2026-12-25-mathreact-main-360p.md).

## Source inventory (private originals; aggregate only released)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T18-02-35-149Z.json | 8a034302fabf0bdec1c0248198d0cadfa497331b86fe3c030cc9758bfd5fc9d4 |
| mathreact-results (4).csv | 170f1158326bd511045b643a168e2de5b267c1b73c782d9c4e87411e8cf3cd9a |

No truncation. Same reported browser/Intel Mac metadata, EMEET C960, requested and delivered 1920×1080 at 30 fps. Pose Lite, prefer worker/GPU, camera and inference cap 30, raw, centroid, both hands, one player, gamma off, background 30%. Actual worker/GPU all 68 active windows with no fallback. Accepted-event luma p50 92 (p5–p95 83–93), different from A 83, B1 85, B2 88. Game mode/nominal duration and display refresh/power state unlogged.

## Four-cell exploration

| Metric | A Worker 360p | B2 Main 360p | B3 Worker 1080p | B1 Main 1080p |
|---|---:|---:|---:|---:|
| Event timestamp span (s) | 78.0163 | 63.9823 | 69.032 | 64.9826 |
| Observed camera opportunities | 2302 | 1889 | 2002 | 1916 |
| Submitted / accepted | 1798/1798 | 1429/1429 | 1803/1802 | 1517/1517 |
| Busy skips | 504 | 0 | 199 (9.94%) | 0 |
| Rate-limited | 0 | 460 | 0 | 399 |
| Gameplay stale/errors | 0/0 | 0/0 | 0/0 | 0/0 |
| Accepted / elapsed second | 23.046 | 22.334 | 26.104 | 23.345 |
| Two eligible hands per accepted cursor result | 1798/1798 | 1429/1429 | 1790/1802 | 1504/1517 |
| Model-call p50 (ms) | 30.3 | 20.6 | 22.4 | 16.2 |
| Model-call p95 (ms) | 43.615 | 24.16 | 41.495 | 22.9 |
| Callback-to-result age p50 (ms) | 32.0 | 21.5 | 24.2 | 17.6 |
| Window median render FPS | 60 | 59.994 | 30 | 59.988 |
| Window mean render FPS | 59.988 | 59.815 | 30.000 | 59.542 |
| Median window render gap p95 (ms) | 17.4 | 17.4 | 34.1 | 17.5 |
| Median window camera drawing mean (ms) | .145 | .170 | .068 | .180 |
| Math correct / all CSV outcomes | 32/40 | 24/26 | 27/33 | 22/40 |

B3 one submitted result lacks corresponding accepted/stale/error phase event (possible session-end boundary; unconfirmed). 1802 ready observations, 12 one-hand; 33 contacts, 27 correct, 6 wrong. One stale during countdown excluded. No independent spatial reference.

| B3 timing stage (ms) | p50 | p95 | p99 |
|---|---:|---:|---:|
| Model call | 22.4 | 41.495 | 44.6 |
| Callback-result age | 24.2 | 44.7 | 53.498 |
| ImageBitmap creation | .3 | .5 | .599 |
| Worker RPC | 22.7 | 41.9 | 44.999 |
| Preprocessing | 0 | 0 | 0 |
| Intermittent light probe | 0 | 14.2 | 18.7 |

Percentiles use linear interpolation. Stages overlap; no GPU kernel, deferred execution or exposure timing measured directly. B3 152 calls and 227 ages exceed 33.33 ms. Chronological thirds model p50 19.6/18.6/26.85, p95 29.9/27.9/43.7; last windows tracking FPS fell to about 15 while render stayed 30. No measured thermal cause.

## Equal first 60 seconds

Use earliest gameplay timestamp as baseline; filter events and window end timestamps to <60 seconds elapsed. B3 1,667 accepted (27.78/s), model p50/p95 21.3/29.9, age 23.5/33.9; 59 render windows (not 60), min/mean render FPS 29.973/30.000, maximum window p95 gap 34.3 ms, 59/59 windows with p95 gap >20 ms. A/B2/B1 have 0/0/2 such windows out of 60 each. B3 already rendered near 30 FPS during countdown, remained ~30 throughout (min/max active window 29.973/30.024); not evidence that model slowdown alone caused rendering cadence. Possible display refresh, power throttling, browser state, compositor or camera/render interaction; unmeasured. Need repeat with foreground tab, same monitor/refresh/power conditions and log idle rAF baseline before camera plus render under load. Do not treat 1080p comparison as isolated resolution effect: render cadence and lighting also differ.

## Interpretation and next

Main GPU had lower median model-call time than worker at both selected resolutions (32.0% lower at 360p, 27.7% lower at 1080p), but singular live runs assess mixed runtime/input/renderer paths; do not select universally. 1080p unexpectedly showed lower median model-call time on both backends relative to their 360p cells; underlying fixed tensor and browser input/runtime mechanisms remain hypotheses. GPU worker and higher capture resolution do not guarantee smoother render cadence. Repeat B3 to check anomalous 30 FPS before pooling; if display refresh state unmeasured, document as distinct condition. Then main/GPU 360p 30 camera FPS 30 inference cap versus Unlimited, check cap-specific skips and effective FPS, render gaps and result age. Alternate/repeat all four cells and independently label spatial/contact accuracy; keep current SDK unchanged. No causal or resource/energy savings claim.
