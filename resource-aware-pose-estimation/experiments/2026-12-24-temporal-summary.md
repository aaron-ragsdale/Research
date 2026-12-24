# Temporal tracking pilot synthesis | 2026-12-24

Nine guided recordings, one per task, from the same developer's exploratory test session. MediaPipe Lite with requested GPU delegate. 2,691 frames, 5,382 possible per-wrist observations per policy, 21,528 CSV rows. Effective media sample rates 29.6–30.0/s; median inference by task 12.4–13.8 ms (p95 13.2–15.7 ms). Actual GPU use, device details, capture dimensions, exact filter parameters and processing costs were not confirmed. Same raw model stream within each clip; no controlled repeat or held-out data; one snapshot with both wrists manually labeled only in rotation. Movement intensity differs across clips. 

| Task | Frames | Raw valid | Euro valid | Kalman valid | Hybrid valid | Common >60 px raw / Euro / Kalman / hybrid |
|---|---:|---:|---:|---:|---:|---|
| Stationary | 300 | 593 | 593 | 593 | 593 | 0 / 0 / 0 / 0 |
| Rotation | 299 | 598 | 598 | 598 | 598 | 0 / 0 / 0 / 0 |
| Slow | 299 | 591 | 591 | 591 | 588 | 8 / 2 / 0 / 0 |
| Rapid | 298 | 595 | 595 | 592 | 591 | 15 / 5 / 2 / 2 |
| Reversal | 299 | 598 | 598 | 598 | 580 | 54 / 19 / 12 / 6 |
| Edge | 300 | 600 | 600 | 600 | 600 | 0 / 0 / 0 / 0 |
| Face | 300 | 595 | 595 | 595 | 595 | 3 / 0 / 0 / 0 |
| Cross | 300 | 513 | 513 | 512 | 538 | 9 / 2 / 0 / 1 |
| Reentry | 296 | 509 | 509 | 506 | 530 | 32 / 22 / 13 / 5 |

| Policy | Valid / 5382 | Own valid steps | Own >60 px | Common steps | Common >60 px |
|---|---:|---:|---:|---:|---:|
| Raw | 5192 | 5136 | 139 | 5064 | 121 |
| One Euro | 5192 | 5136 | 59 | 5064 | 50 |
| Kalman | 5185 | 5126 | 37 | 5064 | 27 |
| Hybrid | 5213 | 5149 | 16 | 5064 | 14 |

Hybrid predicted 158 positions, including 58 missing inputs and 100 replacements for rejected observations; 132 measurements were rejected by innovation/anatomy gates. On common steps the >60 px count reduced by 88.4% versus raw, not an accuracy improvement. Common-step conditioning excludes unavailable difficult outputs; availability must accompany the metric. Genuine athletic motion can produce large steps. Raw left availability was especially poor during arm crossing (216/300 vs right 297/300). The longer occlusions remained despite limited prediction. Reversal incurred 18 hybrid invalid outputs vs none raw, suggesting the need to investigate legitimate acceleration. No inferential statistics across correlated frames; results are descriptive.

## Next experimental stage

1. Preserve all four algorithms and their provenance. Compare pose Lite vs Full and hand model on matched source frames, with hardware profile and model/backend metadata.
2. Evaluate virtual hand projection from elbow and wrist with a calibrated extension factor and image-space/3D geometry caveats. Keep fingertip and wrist control anchors. Test angle, forearm-length collapse/foreshortening and left/right consistency.
3. Test confidence/geometry-informed measurement gating, adaptive process noise, bounded prediction/reacquisition, and selectively invoked secondary models; compare with frozen controls.
4. Add independent wrist/hand labels and synchronized visibility and contact-event timing. Report position error, lag/overshoot, identity, false/missed hits and reacquisition. Measure compute/resource overhead and repeat across devices. Never score solely predicted points before validation.
5. LiteRT remains a separate runtime/model artifact comparison; no validated results yet. Integrate only evaluated options in ReactionTimeCV then SDK.

[Machine-readable aggregate metrics](../results/temporal-summary.json) and [reproduction script](../analysis/summarize_temporal.py). Run `python analysis/summarize_temporal.py /private/path/temporal-*.csv > temporal-summary.json` with the nine exact source files. No raw coordinates stored here. See experiment registry for individual reports and hashes.
