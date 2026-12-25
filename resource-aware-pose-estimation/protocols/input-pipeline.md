# Browser input pipeline and independent wrist annotation (2026-12-25)

Prospective NEXT-03-PIPE protocol, implementation [CVModelLab 5d2ca8f](https://github.com/aaron-ragsdale/CVModelLab/commit/5d2ca8f5513571119e7dad47ceca53b144fc5d6e). Motivation: [EMEET 1080p pilot](../experiments/2026-12-25-capture-roi-emeet.md), native bitmap had lower median pose-call and worker time than downsampled canvas. Distinguish input representation, resolution, resizing placement and browser messaging. No results yet.

| ID | Bitmap transferred to worker | Pose input | Intended comparison |
|---|---|---|---|
| 1 | Native | Native bitmap | Reference |
| 2 | Native | Native canvas | Canvas path without downsampling |
| 3 | Native | Downsampled canvas | Resolution/preprocessing within canvas path |
| 4 | Native | Downsampled bitmap via canvas transferToImageBitmap | Input representation at low resolution, with explicit snapshot cost |
| 5 | Resized bitmap via createImageBitmap JPEG options on main thread | Downsampled bitmap | Earlier resize/less transferred image data; resize algorithm may differ |

Keep camera EMEET 1080p, actual dimensions verified, Lite GPU pose IMAGE mode, raw, 15 Hz sampling, rapid reaches. All conditions use identical retained JPEG frames; low size fits 640×480 preserving aspect ratio. Fresh worker/model session per condition; three warmup calls excluded, warmups exported in JSON. Separate 12 sampled no-model ACK probes per condition (or fewer if short clip); ACK wall time includes worker scheduling, dispatch, close and response delivery, not physical byte transfer time. Main decode/createImageBitmap wall time includes user agent scheduling and resize for condition 5. Record synchronous postMessage call, RPC response wall time, worker draw/snapshot, worker prepare, pose call, and worker total. Main round trip includes decode and RPC. Stage time may include deferred GPU work; do not infer GPU transfer by subtraction. Record actual input and transferred dimensions. No physical GPU tracing or readback in timed path. JPEG replay not live capture-to-display latency. Separate direct live-camera experiments later. For condition 5 resizing may use different resampling than canvas. Do not claim an exact controlled isolated resize implementation comparison.

Compare forward then reverse order on same retained clip (export both before replacing results). Repeat across clips and hardware devices, log original source, camera, browser, power/thermal conditions. Use p50/p95 and per-frame paired differences; treat repeats/recordings as independent units, not individual correlated frames.

## Manual wrist reference
Select hidden overlay. On unmirrored image choose anatomical left/right and click visible wrist center (joint between forearm and hand). Label every tenth frame from frame 1, both sides when observable; skip unobservable wrists, document counts. Add difficult movement/edge/occlusion/reentry frames in a separate stratum rather than mixing into regular sample without recording selection. Labels remain attached to shared source frames across re-evaluation. Ideally second annotator independently labels a subset without predicted landmarks, calculate inter-rater distance and uncertainty. Manual 2D labels are approximate reference, not motion-capture ground truth. Compare RMSE in source pixels and normalized by diagonal or body scale, per-condition coverage on visible labels, and common-label RMSE with paired denominator. No label implies unknown visibility. Separate event-level reference needed for game accuracy. Save CSV and JSON exports before re-evaluating or replacing clip. Export private coordinates, no source images.

Implementation syntax and mocked-worker input geometry, ACK and coordinate mapping checks pass; no actual browser/physical device validation. No SDK changes.
