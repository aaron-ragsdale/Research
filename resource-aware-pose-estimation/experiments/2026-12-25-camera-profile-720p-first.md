# Cross-camera 720p first pilot (NEXT-05-CAM-A)

2026-12-25. Two 10-second camera-only tests from CVModelLab camera-profile revision c815df99, first external-webcam and second built-in-webcam as user-selected generic aliases. Actual hardware device names not exported; external assumed EMEET C960 from conversation, not independently confirmed by CSV. Neither capability-profile JSON nor hardware JSON supplied yet. Source private: camera-baselines (4).csv, SHA-256 a8b85080002c4b36726f5e8c8817f9e1f370ec930caba23c99ccf67e464583a8.

| Metric | External (run 1) | Built-in (run 2) |
|---|---:|---:|
| Requested and actual | 1280×720 @30 | 1280×720 @30 |
| Observed callback FPS | 29.4 | 29.9 |
| P95 callback interval (ms) | 47.5 | 48.4 |
| Maximum callback gap (ms) | 81.2 | 50.4 |
| Still FPS | 29.4 | 29.8 |
| Motion FPS | 29.4 | 30 |
| Still P95 interval (ms) | 48.1 | 46.9 |
| Motion P95 interval (ms) | 46.2 | 49.0 |
| Presented-frame counter gaps | 0 | 0 |
| Mean thumbnail luma | 84.3 | 101.9 |
| Mean spatial luma std (contrast proxy) | 69.9 | 63.6 |
| Mean thumbnail Laplacian variance (edge-energy proxy) | 3733.1 | 706.8 |
| Mean near-limits pixels (%) | 22.6 | 2.7 |

Both used native video frame callbacks, mirror true; no calibration px/cm or exposure/focus fields present. Camera selector indices 1 and 2. Profile ranges and exact browser/hardware metadata absent. Frame intervals measure browser callback observations rather than sensor timestamps, and zero presented-frame-counter gaps is not proof that the sensor dropped no frames. Metrics sampled at 160×90; external edge-energy proxy ~5.28x built-in but this is not optical sharpness ratio; scene composition, camera FOV/framing, autoexposure, contrast, noise and motion all confound it. More near-limit pixels may reflect scene and exposure, not necessarily true clipping. One run per camera and sequential order, no controlled lighting/framing record or ground truth. No model inference or tracker accuracy from this test. Save profile JSON to see actual capability ranges and repeat per camera (at least 3 with same subject framing/lighting and matched motion). Continue 360p and 1080p at 30 FPS, verify actual dimensions. For stronger spatial comparison use same fixed chart/text target and same relative framing, fixed distance/scale or known target, and test motion separately; iPad is a separate device/browser condition.


## Profile JSON follow-up (same two runs, not additional repetitions)

Private source: camera-profile-2026-12-25T18-42-30-526Z.json, SHA-256 d34bbb987c5a039fa1c0cae6e076726a3d0f59c42f42905aa75997bb96ad6ca3; exported 18:42:30 UTC. Embedded summaries match CSV. Browser reports Chrome 159 on Intel Mac, 6 logical cores, deviceMemory 32 GB, DPR 2 and 1680×1050 screen CSS dimensions; these are browser-exposed not independently verified. Capability ranges from both start/end snapshots match for each camera: external width max 1920/height max 1080, built-in max 1280/720; both report max FPS 30.00003, both resizeMode allowed none and crop-and-scale. Both active 1280×720 at 30 with resizeMode none, 16:9 aspect. Neither returns exposure/focus/zoom fields. Maxima are individual capability ranges, not validated joint modes.

| Metric from raw timestamps | External | Built-in |
|---|---:|---:|
| Callback observations | 294 | 299 |
| Video metadata observations | 294 | 299 |
| Media timeline FPS (N-1)/duration | 29.503 | 30.012 |
| Callback-time FPS (N-1)/duration | 29.599 | 30.050 |
| Media timestamp gap p5/p50/p95 (ms) | 33.033/34.000/34.067 | 32.900/33.333/33.733 |
| Maximum media timestamp gap (ms) | 34.166 | 33.933 |
| Callback gap p5/p50/p95 (ms) | 20.160/33.100/47.200 | 18.285/33.400/48.230 |
| Max callback gap (ms) | 81.2 | 50.4 |
| Nonpositive media timestamp gaps | 0 | 0 |
| PresentedFrames increments | 293 increments of 1 | 298 increments of 1 |
| Image quality samples | 44 | 46 |

Raw percentile method NumPy default linear interpolation; existing CSV p95 uses different percentile convention (47.5/48.4 ms) and observed FPS count/10 s (29.4/29.9) so differences are expected. Media timeline intervals are much more regular than callback observation intervals in both sessions. This distinguishes video timing from callback scheduling jitter; mediaTime is not direct sensor exposure timestamp, increments of 1 do not establish absence of sensor-level drops. Strong motivation to test a source-time-paced inference policy instead of relying only on callback wall-clock minimum intervals, while still measuring callback-to-result age using monotonic clock and keeping one in flight. No claim of measured causal scheduler improvement from camera-only runs. Additional 720p repetitions and 360p/1080p requests pending.
