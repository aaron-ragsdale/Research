# Live capture resolution pilot (2026-12-24)

NEXT-03-CAM2. Compare prior [360p external webcam pilot](2026-12-24-camera-game.md) to newly uploaded 1080p telemetry. User identified the earlier camera as EMEET C960; latest upload is presumed same camera based on context, not explicitly confirmed or exported. Both active configurations report smooth pose, fingers anchor, GPU worker, SDK 0.10.36-rc.20260613, classic game, enhancement off. Actual delivered camera dimensions 640×360 and 1920×1080; not necessarily neural-network tensor dimensions. 30 active reporting windows per session. Associated application revision 65d96f7; exact served revision not in export.

| Metric | 640×360 | 1920×1080 |
|---|---:|---:|
| Median window camera FPS | 29.5 | 29.5 |
| Median window pose FPS | 29.0 | 27.25 |
| Median window render FPS | 60.0 | 60.0 |
| Median window median inference (ms) | 21.475 | 28.55 |
| Median window p95 inference (ms) | 24.50 | 30.50 |
| Median window p95 frame age (ms) | 29.00 | 38.35 |
| Median window p95 round trip (ms) | 24.75 | 30.70 |
| Median window p95 preprocessing (ms) | 0 | 0 |
| Median luma | 107 | 100 |
| Mean window two-hands fraction (%) | 100 | 100 |
| Full two-hand windows | 30/30 | 30/30 |
| Observed/submitted/accepted/skipped frames | 895/878/877/17 | 889/821/821/68 |
| Skipped/observed (%) | 1.90 | 7.65 |
| Reported stale/overwritten/render gaps >50 ms | 0/0/0 | 0/0/0 |

Source pixel count increased 9×; median inference 32.9% higher, median window p95 frame age 32.2% higher, skip proportion 4.03×, pose rate 6.0% lower. Render cadence and availability unchanged. Median luma differed and motion, lighting, browser workload, camera framing/exposure and order were not controlled. Source resolution is not model input tensor size; cannot attribute timing changes specifically to neural network computation or establish accuracy equivalence. No evidence yet that 1080p yields more accurate hand localization; no ground-truth/event labels. Do not characterize as a statistically significant or isolated resolution effect.

Prefer 360p as provisional ReactionTimeCV candidate on this device, not final global default or proven peak. Repeat same camera/pose configuration at 360p/720p/1080p, alternate order, match body framing and light, record camera identity, independently label hand location and game contacts. Evaluate whether higher native capture or selective high-res regions help ShotMaker; separate higher spatial detail from compute/transfer overhead. No SDK change.

Aggregate JSON [camera-resolution-game.json](../results/camera-resolution-game.json); source filenames and SHA-256 in aggregate. Reproduce via `python analysis/summarize_camera_game.py <360p.csv> <1080p.csv>`. Raw exports remain private.
