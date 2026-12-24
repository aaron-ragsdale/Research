# External webcam gameplay observation (2026-12-24)

ID NEXT-03-CAM1. User reports that ReactionTimeCV plays “significantly better” with the external EMEET C960 webcam (1080p-rated). This is a subjective single-session observation, not a measured game-event outcome. Earlier built-in-camera original-anchor pilot PILOT-05A is the closest configuration comparator.

Both exports report smooth pose model, GPU delegate in worker, SDK 0.10.36-rc.20260613, classic game, 640×360 actual video, enhancement off. Latest export explicitly uses fingers anchor (pose landmarks, not a separate hand model); earlier export predates anchor field but PILOT-05A documents the original anchor. Earlier implementation 108878d; latest associated with 65d96f7 (exact served revision not exported). Camera model/label not in CSV. Camera identity recorded from user report, not independently verified.

| Metric | Earlier built-in (PILOT-05A) | External C960 (NEXT-03-CAM1) |
|---|---:|---:|
| Active telemetry windows | 30 | 30 |
| Median window camera FPS | 30.0 | 29.5 |
| Median window pose FPS | 29.5 | 29.0 |
| Median window render FPS | 60.0 | 60.0 |
| Median window median inference (ms) | 27.60 | 21.475 |
| Median window p95 inference (ms) | 30.55 | 24.50 |
| Median window p95 frame age (ms) | 31.70 | 29.00 |
| Median window p95 round trip (ms) | 30.80 | 24.75 |
| Median window p95 preprocessing (ms) | 0 | 0 |
| Median luma | 108 | 107 |
| Mean window both-hands eligible fraction (%) | 99.25 | 100 |
| Windows with two-hands fraction 1 | 27/30 | 30/30 |
| Observed / submitted / accepted / skipped frames | 909 / 882 / 882 / 27 | 895 / 878 / 877 / 17 |
| Skipped / observed (%) | 2.97 | 1.90 |
| Reported stale / overwritten results | 0 / 0 | 0 / 0 |
| Reported render gaps over 50 ms | 0 | 0 |

Median inference decreased 22.2% descriptively, p95 summary decreased 19.8%, skipped-frame fraction dropped 1.07 percentage points while pose/render rates remained similar. Median global luma nearly unchanged. Improvement occurred at identical capture resolution; not evidence of a higher-resolution benefit. Potential differences include motion blur, optics, camera exposure/shutter, frame delivery, browser/device load, pose detector/tracker behavior, changes in application version, subject motion and framing. None measured independently. Two-hand eligibility is not spatial correctness, and no wrist/hand reference, task hit/miss data or timing reference is supplied. No causal camera effect or statistical significance claimed. Per-window quantiles are not pooled frame quantiles.

## Next experiment

Repeat alternating built-in and external at matched actual 640×360, then higher matched supported resolution (e.g. 720p), and external 1080p if supported; separate camera effects from resolution. Keep same browser, commit, hardware, model, anchor and enhancement; match lighting, camera angle and body size/framing, and repeat stationary, rapid, crossing/occlusion and edge tasks. Retain camera label (not unique IDs), actual resolution, cadence, exposure/blur proxy if reliable and pose timing; label visible hand locations and game contact events. Record camera and condition order, repeat ≥3 paired rounds, report distributions. Camera selection and camera metadata should be a reusable SDK capability, but do not promote pipeline changes before task-level validation.

Sources and SHA-256: [aggregate](../results/camera-game.json). Reproduce with `python analysis/summarize_camera_game.py <baseline.csv> <external.csv>`. Only aggregate and script released; source CSVs remain private.
