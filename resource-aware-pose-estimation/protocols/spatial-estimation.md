# NEXT-03-S1 | Matched spatial estimation protocol

Implemented 2026-12-24 in [CVModelLab 846b752](https://github.com/aaron-ragsdale/CVModelLab/commit/846b752e04f6d04d010a276866ae7f960ef6c4a0). [Run the lab](https://aaron-ragsdale.github.io/CVModelLab/spatial.html). No live results yet.

## Research question
Can local hand-region inference improve spatial landmark precision, availability and resource use relative to full-frame hand inference and established wrist controls?

## Conditions
- Pose raw wrist, One Euro wrist, ordinary Kalman wrist (same pose VIDEO stream; scaled from 640×480 fit back to actual source image dimensions).
- Full-frame Hand Landmarker wrist and palm; pose-guided padded square crop Hand Landmarker wrist and palm. Hand IMAGE mode for both; identical sampled source JPEG images, quality .95. Pinned MediaPipe 0.10.36-rc.20260613; float16 version 1 models. GPU requested by default, no silent fallback. Capture 10 seconds at nominal 10 Hz, actual dimensions and timestamps retained; 720p requested, alternate 640×360. Actual camera rate and sampled rate differ.
- ROI centered at measured wrist, scaled by 2.1× forearm length (min 18% shorter image dimension), boundary-clamped; no extrapolated scoring point. Full and crop detections associated with visible pose wrist via shared 12%-diagonal gate, one-to-one assignment, duplicate exclusion. ROI constrained to crop side. Pose absence prevents side attribution even if direct hand candidates exist. Near coincident true hands can be withheld. Raw candidate coordinates and reported handedness exported for future independent association. Palm = mean of wrist + four MCP landmarks.
- Compare visible wrist reference only with wrist estimates, palm reference only with palm estimates. Manual source-frame annotations, overlays hidden by default. No image/video exported. Compare availability, paired counts, conditional and common-label RMSE. P95 consecutive displacement ≤250 ms is not accuracy.

## Collection
Start Lite/GPU, 720p request, 10 FPS sample, ROI 2.1×. Record rotation, rapid reach, crossed arms first; then stationary, slow reach, direction reversal, edges, face crossing, exit/reentry. Label multiple visible wrist/palm points per clip while hiding estimates; mark no occluded points. Export CSV/JSON privately. Repeat configurations and freeze before held-out comparisons. Full-frame versus ROI call order alternates across frames, timings include cold frame; pose resize, pose/model calls, full hands, 0–2 ROI calls and combined component timing reported. Offline timing cannot establish live throughput/lag or scoring accuracy. Evaluate direct hand-only association and optical flow later, before game/SDK deployment.

## Validation
Nine automated synthetic and mocked-worker tests pass; JS syntax and static DOM references checked. Chromium executable missing in execution environment, so no end-to-end browser test or real inference verification yet. No ReactionTimeCV or SDK changes.


## Lighting control and robustness extension

After the developer reported better tracking under improved illumination, record lighting configuration (front/side/backlight, ambient setting, actual camera resolution, exposure if exposed by browser) separately. Compare methods on identical images within each condition; repeat the same movement under good diffuse light, lower light and backlight in counterbalanced order. Record manually or via camera/luma profiling until spatial lab has illumination telemetry. Use measured wrist/palm labels, conditional coverage, identity errors, and recovery; do not treat global luma as physical illuminance or label accuracy. Software enhancement should be a separate ablation, not silently enabled.


## NEXT-03-S1-L | Matched preprocessing ablation (implemented 2026-12-24)

[CVModelLab 45dec53](https://github.com/aaron-ragsdale/CVModelLab/commit/45dec53de6cd02e07bb0839f0cebb16b9c702f2a) adds four preprocessing modes to Spatial estimation: unmodified control, RGB gamma 0.65 (equivalent to existing ReactionTimeCV optional gamma), global luma contrast using 2nd/98th percentiles and centered max gain 2 (skip range <24), and gamma then contrast. No CLAHE yet. Process original decoded source frame before pose resizing and hand inference/cropping, compare all four on identical capture, fresh worker/models each mode in fixed order, shared labels. Raw diagnostic readback is included in preprocessing timing; do not assume raw production overhead equals the raw diagnostic time. Report before/after luma mean, percentile spread, dark/bright fraction, preprocessing timing, candidate/attributed coverage, common-reference RMSE across modes, model timings. Step P95 is conditional on each mode's own valid pairs, not accuracy. Repeat physical illumination as separate factor; keep same camera and motion, record labels, compare fixed modes first before implementing adaptation. 15 synthetic and mocked-worker tests passed; real browser model inference not yet verified. Game already has optional gamma mode gamma 0.65, but no new game/SDK change. Prior telemetry light_mode=off; no empirical preprocessing results yet.
