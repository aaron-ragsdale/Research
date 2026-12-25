# Matched capture / ROI pilot: built-in 360p (2026-12-25)

NEXT-03-CAPROI-A. Export identifies FaceTime HD Camera (Built-in), actual 640×360; requested resolution absent in this CSV, so cannot establish 1080p capture. 150 matched JPEG frames spanning 9.9295 s, raw Lite GPU, IMAGE mode, rapid reaching. No independent wrist labels. 300 possible wrist observations per condition.

| Policy | Mean pose input pixels | Global frames | Available wrists | Hand calls / used | Total p50 / p95 ms |
|---|---:|---:|---:|---:|---:|
| B native | 230400 | 150 | 243/300 | 0/0 | 17.15 / 18.96 |
| C downsample | 230400 | 150 | 243/300 | 0/0 | 17.10 / 18.76 |
| D body ROI | 185152 | 76 | 231/300 | 0/0 | 20.00 / 22.57 |
| E hybrid | 230400 | 150 | 243/300 | 83/26 | 18.05 / 45.99 |

B/C input size identical, 243 common outputs exactly equal by coordinates. D cropped 74/150 frames, mean pose input pixels across all frames decreased 19.64%; cropped subset mean 138682 pixels and median total 21.05 ms versus 17.10 ms native on those same frames. Availability 77% vs 81%. Crop overhead, dynamic geometry, internal resize, fixed order and thermal state may contribute; no isolated causal inference. E uses 26/83 hand calls (31.3%) as associated fresh measurements, with 217 pose fallbacks and 57 missing; no extra availability because pose-based association requires a pose wrist. No independent accuracy label, so no evidence refinements improved or degraded localization. First total costs B/C/D/E 469.3/447.2/480.8/1144.6 ms; all-frame quantiles above include cold first call and fixed order. Excluding first frame, median total 17.1/17.1/20.0/17.9 ms. Offline times do not establish live throughput. No claim about 1080p or camera performance.

Camera selector added in [CVModelLab fbca6b4](https://github.com/aaron-ragsdale/CVModelLab/commit/fbca6b4a3f64a7fdd200f7c431bd9712867a6ea2); enable camera for permission, stop and select EMEET, enable again, confirm actual delivered dimensions. Explicit device uses exact deviceId; no exported device IDs. Export requested resolution in addition to actual delivered. Repeat same movement at actual 1920×1080, label wrists, then compare paired native/downsample/ROI/hybrid. Retain this built-in 360p clip as low-resolution comparison. Syntax checked, physical device selection still pending. No SDK changes.

[Machine-readable aggregate and source hash](../results/capture-roi-built-in-360p.json). Run `python analysis/summarize_capture_roi.py <source.csv>`. Private source not committed.
