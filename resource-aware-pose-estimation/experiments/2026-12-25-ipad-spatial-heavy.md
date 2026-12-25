# iPad cross-body replay, three models

Source spatial-cross-raw-2026-12-25T20-05-40.864Z, original Lite and suffixes (1) Full and (2) Heavy. All 95 timestamps match. Heavy CSV x/y agree with JSON for 1330 rows. Applied the same 70 wrist labels from Full and Heavy to all three. Raw 1280×720, 10 Hz target, GPU requested, ROI scale 2.1.

| Model | Returned /70 | RMSE px | Median px | Max px | Offline pose median / p95 ms |
|---|---:|---:|---:|---:|---:|
| Lite |68|40.48|22.4|152.3|18 / 23|
| Full |69|27.77|21.2|89.9|21 / 26.3|
| Heavy |70|19.95|17.8|45.6|39 / 43|

Error on 67 shared wrist labels. Heavy beat Full on 47. Of 19 shared bilateral frames, swapping estimates reduced summed distances for Lite on 57 and 92 only, never Full or Heavy. Proxy, no verified identity switches.

RMSE px on 51 labels shared across all 15 pipelines, a more selective subset than the [prior comparison](2026-12-25-ipad-spatial-full.md).

| Method | Lite | Full | Heavy |
|---|---:|---:|---:|
| Raw pose |25.28|20.20|17.95|
| One Euro |35.95|28.27|27.20|
| Kalman |29.67|22.05|19.51|
| Full-image hand |29.02|14.98|14.98|
| Cropped hand |23.95|15.58|15.94|

Single annotated clip with correlated samples. Offline pose timing excludes preprocessing and cannot establish live latency. Compare Full vs Heavy in live play with missed and false hits before enabling model switching.