# iPad spatial crossing trial, Dec 25

Source spatial-cross-raw-2026-12-25T20-05-40.864Z.json and CSV. Raw Lite, GPU requested, 1280×720, 10 Hz target. Callback clock observed 299 frames in 10 s and sampled 95 with zero busy skips.

| Wrist method | Valid /190 | Both /95 | RMSE px |
|---|---:|---:|---:|
|Pose|188|94|21.61|
|One Euro|188|94|28.82|
|Kalman|188|94|23.12|
|Full-image hand|150|59|11.90|
|Cropped hand|156|67|11.53|

Six left wrist references only, frames 1,3,4,8,9,12 within first 1.151 s. No palm labels. No general accuracy ranking. Among 94 frames with both pose wrists, an exploratory split at 100 px pose separation yielded both hand wrists in 5/22 close vs 54/72 farther frames (full image), 8/22 vs 59/72 (cropped). Pose-derived grouping cannot establish true occlusion or identity. Median pose 18 ms, full-image hand 45 ms, combined pose and crop 74 ms in sequential offline evaluation. Next label both wrists across later crossings and compare matched runs. No raw coordinates included.