# Hardware-aware browser inference: reference, constraint and recovery

Proposed 2026-12-24; confirmatory protocol not yet frozen. Motivated by the [external webcam gameplay pilot](../experiments/2026-12-24-camera-game.md) and earlier compute, temporal and lighting ablations. Study local browser inference for real-time athletic interaction on heterogeneous commodity devices.

## Research design

Define a favorable reference envelope on a specified device: EMEET C960 external webcam, controlled favorable illumination, verified GPU-delegated worker where supported, fixed pose model, source capture at a matched resolution (begin 640×360), full-rate latest-frame inference, no optional image enhancement, secondary hand inference or experimental temporal post-filter. Record model-internal tracking/smoothing separately; raw means no added postprocessing, not necessarily an unsmoothed detector. Reference is a reproducible comparator, not ground truth, globally optimal setting, or theoretical upper bound. Separately explore favorable performance envelope across capture resolution, model and runtime; do not select a reference using confirmatory test outcomes.

For each controlled constraint, compare (R) favorable reference, (C) same fixed raw policy under constraint, (I) same constraint with specified intervention, (A) adaptive policy under the same constraint. Measure degradation R→C and recovery C→I/A, along with compute/latency overhead; do not compare only R versus A or assume recovery always occurs. Keep full-rate raw control on every device and environment where supported, document failures/unsupported conditions, and preserve no-intervention path. If a GPU is unavailable, use an explicitly documented fixed viable baseline on that device; distinguish within-device comparisons from cross-device differences. Report actual rather than requested settings.

| Factor | Levels / constraints | Candidate intervention |
|---|---|---|
| Capture hardware | External vs integrated camera at matched delivered resolution and subject image scale; separate resolution sweep | Camera selection, ROI, capture settings where supported |
| Capture resolution | 360p, 720p, 1080p when supported, same camera | Select appropriate source/model resolution |
| Illumination | Favorable, low, uneven/backlit; measured lux if available, global/central luma and dark-pixel fractions | Off, fixed gamma/contrast, adaptive conditional enhancement |
| Compute/runtime | GPU/CPU, worker/main, supported MediaPipe/LiteRT/ONNX configurations with matched model semantics where feasible | Delegate/runtime selection, lightweight model, frame admission, workers |
| Device | Laptop and resource-constrained Chromebook(s), record specific hardware/browser/OS; power/thermal/load states separately | Profiling-based policy selection |
| Motion and visibility | Stationary, rotations, reaches, reversals, image edge, crossing, out-of-frame/reentry | One Euro, Kalman, prediction/gating, conditional hand-model refinement |
| Model/resource demand | Lite vs Full, fixed schedules vs adaptive, compatible quantization if evaluated | Model choice, rate adjustment, refinement scheduling |

Run paired same-recording replay to isolate software/runtime comparisons, and randomized/counterbalanced repeated live captures to evaluate sensor/illumination and interaction. Replay the same captured inputs across devices to isolate compute, and separately evaluate end-to-end live capture. Camera comparisons must match physical framing/subject scale, movement protocol and actual delivered resolution; separate lens/sensor/automatic exposure effects from capture dimensions, and document exposure/blur when possible. Do not label all Chromebook hardware as inherently low-power; profile the actual models tested.

Start with at least three exploratory repeats per paired condition, then determine confirmatory sample sizes from pilot variance, task-level endpoints and planned analysis. Freeze configurations, thresholds and acceptable degradation/recovery margins on development clips before held-out evaluation; test multiple users/devices as appropriate, with institutional approval where required. Examine single-factor conditions first, then prespecified interactions (e.g. low light × built-in camera; low compute × rapid motion; combined classroom-like scenario). Keep participant, clip, device, application revision, model/runtime version and test order in metadata. Export camera label but not persistent unique device IDs.

## Evaluation

- Spatial: reference-labeled visible hand/joint error in normalized image coordinates and pixels; availability, identity error, reacquisition, stationary spread, motion lag, overshoot. Mark invisible/unobservable points separately.
- Timing: model latency p50/p95, frame-to-result age, actual result Hz, dropped/skipped frame fraction, rendering gaps and event latency. Browser callbacks do not measure physical display latency.
- Task: independent game contact/shot event reference; false/missed hits, event timing error, and user experience. Treat ReactionTimeCV as the initial fast-response task and ShotMaker as a possible higher-detail application; each needs its own reference and acceptance criteria.
- Resource: actual model calls, measured processing time, sustained behavior, supported resource proxies; memory or energy claims require suitable instrumentation.
- Recovery: for higher-is-better quality Q, (Q_I-Q_C)/(Q_R-Q_C) when Q_R>Q_C, and for lower-is-better error E, (E_C-E_I)/(E_C-E_R) when E_C>E_R. Report absolute values and differences with uncertainty, not only normalized recovery. No recovery ratio when reference and constraint are equal or constraint improves the metric. Ratios can exceed 1 or be negative. Do not collapse unrelated endpoints into one score without a justified task-specific utility.

A policy should improve the relevant compromised endpoint without crossing prespecified latency, coverage or resource limits; otherwise fall back to fixed raw or another supported safe mode. Compare adaptive policy against fixed raw and strongest fixed intervention, including probe/switch/warmup overhead and stability. Record reasons for activation, disabled modes and recoveries.

Current evidence is exploratory: external webcam pilot received 640×360, not 1080p; camera and lighting were not independently controlled; no independent accuracy reference. Do not use this pilot to assert a hardware causal effect. No SDK changes or peak-performance claims yet.
