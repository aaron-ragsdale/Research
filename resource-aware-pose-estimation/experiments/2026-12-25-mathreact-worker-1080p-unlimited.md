# MathReact worker GPU 1080p unlimited (NEXT-04-MATH-B3U)

2026-12-25, 18:21:12 UTC. Associated with MathReact 58140f4; MediaPipe 0.10.36-rc.20260613. The intended next condition was main/GPU 360p unlimited; actual export instead confirmed worker/GPU 1080p unlimited. Retain as exploratory comparison with [B3 capped](2026-12-25-mathreact-worker-1080p.md) and [B3R capped repeat](2026-12-25-mathreact-worker-1080p-repeat.md).

## Source inventory (private originals; aggregate only released)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T18-21-12-783Z.json | d29957f6cece3c87ab1ab01d1449a4207a6eddd729fa4ed80d41a0a2b55ec0bd |
| mathreact-results (7).csv | 0b2033046951042b54b21b4a2312966a2b463fa5b3e61624d2e33d919d5cd52d |

No truncation. Same browser-reported Chrome/Intel Mac metadata, EMEET C960 actual 1920×1080 at 30 FPS, Pose Lite, prefer worker/GPU, inference limit 0 (Unlimited), raw, centroid, both hands, gamma off, one player, full playfield background 30% opacity. Actual worker/GPU all 74 render windows, no fallback. Accepted-event luma p50 90 (p5–p95 88–91), similar to B3R. Monitor refresh, game mode, nominal duration, power/thermal condition not exported.

## Gameplay

| Metric | B3 capped | B3R capped | B3U unlimited |
|---|---:|---:|---:|
| Event span (s) | 69.032 | 79.0319 | 75.0152 |
| Observed opportunities | 2002 | 2328 | 2211 |
| Submitted / accepted | 1803/1802 | 1153/1153 | 1221/1221 |
| Busy skips | 199 | 1175 | 990 (44.78%) |
| Rate-limited skips | 0 | 0 | 0 |
| Gameplay stale/errors | 0/0 | 0/0 | 0/0 |
| Accepted per elapsed second | 26.104 | 14.589 | 16.277 |
| Both hands eligible | 1790/1802 | 1153/1153 | 1221/1221 |
| Median render FPS (windows) | 30 | 59.992 | 59.994 |
| Median window render gap p95 (ms) | 34.1 | 17.4 | 17.4 |
| Median window camera draw mean (ms) | .068 | .207 | .198 |
| CSV correct / all | 27/33 | 28/33 | 28/30 |

30 contacts, 28 correct/2 wrong, all cursor observations ready. One stale in countdown excluded. Math outcomes and eligibility are not independent spatial or contact accuracy.

| B3U accepted timing (ms) | p50 | p95 | p99 |
|---|---:|---:|---:|
| Model call | 34.1 | 49.8 | 70.16 |
| Callback-result age | 39.3 | 61.8 | 83.14 |
| ImageBitmap creation | .5 | .9 | 1 |
| Worker RPC | 34.9 | 50.5 | 71.34 |
| Detector preprocessing | 0 | 0 | .1 |
| Intermittent light probe | 0 | 16.1 | 20.18 |

Percentiles linear interpolation. 716/1221 calls and 1084/1221 ages >33.33 ms. Chronological thirds (407 each) model-call p50 34.4/34.0/34.2 and p95 49.54/49.17/52.93 ms, more stable than B3R. Overlapping timings not GPU kernel/exposure measurement.

Equal first 60 seconds: B3U 980 accepted (16.33/s), inference p50/p95 34.05/49.4, age 38.25/55.615 ms, 59 render windows mean/min 59.967/59.043 FPS, max window p95 gap 17.7, 0/59 with p95 gap >20 ms. B3R first 60s 967 accepted (16.12/s), p50/p95 model 37.1/70.52, mean render 59.917. No controlled evidence that cap removal caused more stable timing; both prior capped worker runs had zero rate-limited skips. Render cadence, lighting, live movement and sustained runtime state differ.

## Next

Actual planned scheduler comparison remains main/GPU Lite 360p, 30 FPS camera, Unlimited inference, background 30%, raw and same camera, compared with [B2 main 360p capped](2026-12-25-mathreact-main-360p.md) which skipped 460 observed opportunities due to cap, zero busy. Repeat with matched durations and alternate order. Test hidden rendering separately. A rate cap doesn't help if inference is already busy; use actual outcome metrics and observed frame opportunity pacing. No SDK changes and no causal claims or independent spatial accuracy.
