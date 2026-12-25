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
