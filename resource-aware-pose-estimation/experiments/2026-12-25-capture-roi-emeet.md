# Matched capture / ROI pilot: EMEET C960 1080p (2026-12-25)

NEXT-03-CAPROI-B. Export verifies external HD Webcam eMeet C960, requested and actually delivered 1920×1080. 148 identical retained source JPEG images over 9.965 s, rapid movement, Lite GPU, pose IMAGE mode, raw. 296 possible wrist observations per condition. No independent labels. CVModelLab fbca6b4 associated (exact deployed revision not exported).

| Policy | Mean pose input pixels | Global frames | Wrist availability | Hand calls / used | Total p50 / p95 ms | Round trip p50 / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| B native | 2073600 | 148 | 296/296 | 0/0 | 29.40 / 31.26 | 44.15 / 46.43 |
| C downsample | 230400 | 148 | 296/296 | 0/0 | 35.80 / 36.87 | 50.70 / 52.27 |
| D body ROI | 1401081 | 39 | 296/296 | 0/0 | 26.80 / 31.93 | 41.55 / 47.43 |
| E hybrid | 230400 | 148 | 296/296 | 43/23 | 35.65 / 62.28 | 50.30 / 75.93 |

D cropped 109/148 frames (73.65%). Mean input pixels 32.43% lower than B over all frames, median worker total 8.84% lower; tail slightly worse. On 109 cropped frame indices, mean pose input 1160455 pixels, median total D 26.50 vs B 29.50 ms (10.17% lower). No loss of wrist availability on this clip. In the earlier built-in 360p pilot D was slower, with reduced availability. Cross-clip comparison differs in camera, movement, lighting and resolution; cannot isolate causal interaction.

C uses 1/9 as many source input pixels yet median total 21.77% slower than B. B directly supplies ImageBitmap, C uses canvas draw then pose; recorded CPU-side resize time does not include all deferred GPU upload/conversion/synchronization. Actual model tensor dimensions fixed; fixed condition order, thermal or browser execution state may differ. Need fresh sessions in counterbalanced order and equal input representation (native via canvas and via bitmap controls), and if available trace GPU transfer/conversion. Round trip includes image decode/transfer from retained JPEG, not live frame acquisition. First totals B/C/D/E 578.5/503.4/646.9/932.4 ms; medians excluding first 29.40/35.80/26.80/35.60 ms. All-frame quantiles reported above. No live FPS or energy claim.

E used 23/43 associated hand refinements (53.5%) with 273 pose fallback observations; equal availability. ROI summed time 1083.7 ms. Native comparison is agreement only, not ground truth: on all 296 shared wrists, C/D/E RMSE against B 8.41/8.88/9.17 source px; median 6.32/5.18/6.37 px, p95 15.46/16.40/17.82 px. Need independent visible wrist labels and contact metrics to judge accuracy. Do not treat native output as ground truth.

Next: repeat same external camera and framing at 1080p with counterbalanced order and labels, include camera capture vs downsample comparison with a separately captured matched-framing 360p clip, and isolate input types. Maintain raw pose as reference and evaluate D as an optional mode only after live VIDEO-compatible crop tracking is validated. No SDK changes. Camera selection and requested-resolution export validated by this user export.

[Aggregate and source hash](../results/capture-roi-emeet-1080p.json). Reproduce via `python analysis/summarize_capture_roi.py <source.csv>`. Private raw coordinates not released.
