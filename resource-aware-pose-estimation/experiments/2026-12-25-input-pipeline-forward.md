# Input pipeline forward pilot: external camera delivered 640×480 (2026-12-25)

NEXT-03-PIPE-A. EMEET C960 requested 1920×1080 but actual 640×480; every condition received and transferred identical dimensions (640×480; low target fits 640×480). 148 matched retained JPEG frames over 9.966 seconds, Lite GPU IMAGE mode, rapid, forward order. 296/296 wrist availability in each, all 296 positions exactly equal to nativeBitmap, no independent labels. This is an input-representation control at low resolution, not a 1080p-to-360p resize test.

| Condition | Decode p50 ms | Prepare p50 ms | Pose p50 ms | Total p50 / p95 ms | Round trip p50 / p95 ms | ACK p50 ms |
|---|---:|---:|---:|---:|---:|---:|
| Native bitmap | 3.4 | 0 | 18.20 | 18.25 / 19.80 | 21.70 / 23.30 | 0.20 |
| Native canvas | 3.6 | 0 | 18.40 | 18.40 / 19.90 | 21.90 / 23.57 | 0.25 |
| Worker low canvas | 3.4 | 0 | 18.50 | 18.50 / 22.83 | 22.05 / 26.42 | 0.25 |
| Worker low bitmap | 4.5 | 0.30 | 54.80 | 55.60 / 132.18 | 92.00 / 148.15 | 0.30 |
| Main low bitmap | 3.0 | 0 | 19.00 | 19.00 / 23.97 | 22.30 / 27.10 | 0.30 |

Worker low bitmap median total 3.05× native bitmap; every one of 148 timed worker-low-bitmap frames exceeded 33.33 ms worker duration. Other conditions 0–1 above 33.33 ms. Snapshot CPU wall time p50 0.3 ms, p95 0.7 ms, but subsequent pose call 54.8 ms median, and decode p95 38.6 ms. Slowdown present throughout, third-wise pose medians 54.4/54.0/59.1 ms; other conditions recovered. Consistent with representation-specific upload/materialization or synchronization overhead and/or resource contention; not direct measurement of GPU transfer, and fixed order confounds remain. Round-trip medians not additive. ACK includes scheduling and response delivery, excludes actual inference; similar ACK medians do not prove zero-copy or rule out deferred GPU upload. Same dimensions for all paths, no evidence about savings from actual resizing. No reference labels, exact agreement with native only. CSV does not contain raw ACK probes or warmups (JSON would). Offline timing not live FPS.

Next: export labeled forward run and reverse run on same clip; label every tenth visible wrist, hide predictions. Verify actual 1920×1080 in app before a separate clip (close competing camera tabs/apps, stop/restart camera). Repeat at 640×480 if necessary to test reproducibility of worker canvas-to-bitmap anomaly. Do not use worker bitmap conversion by default pending repeats; no SDK changes. [Aggregate and hash](../results/input-pipeline-forward-640x480.json). Reproduce via `python analysis/summarize_input_pipeline.py <source.csv>`. Private raw coordinates not committed.
