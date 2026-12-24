# NEXT-03-S2 | Adaptive hand-refinement scheduling (implemented 2026-12-24)

[CVModelLab d2542e2](https://github.com/aaron-ragsdale/CVModelLab/commit/d2542e26f61f576ffad761a993faa211e9abaf33) — [09 Adaptive refinement](https://aaron-ragsdale.github.io/CVModelLab/refinement.html).

## Research question
Can a causal conditional hand inference policy reduce actually executed hand-model calls relative to continuous refinement while retaining independently referenced wrist accuracy and availability?

Capture once, 10 seconds, nominal 15 FPS source sampling, 720p requested, Lite/GPU worker, raw lighting preprocessing, 2.1 forearm ROI. Fresh model sessions run same retained source images, fixed order. A pose-only (hand model not initialized); C continuous ROI when valid; D 5 Hz and E 10 Hz per side fixed deadlines quantized to available frames; F adaptive per side. Direct full-frame hand model B in existing Spatial lab, not this scheduling comparison. Actual calls, not shadow replay or estimated skipped calls. Pose is VIDEO every sampled frame; hand IMAGE only scheduled crops. Fresh associated hand wrist when call succeeds, else raw pose wrist, else withheld. No stale hand predictions, no persistent correction, no score triggers. Missing usable pose ROI cannot be rescued in this version. Existing pose association gate may withhold valid candidate; no independent handedness tracking.

## F triggers (initial heuristics)
- acquisition/reentry
- pose wrist visibility/presence below .85
- current raw pose speed > .65 source image diagonal per second
- within 8% of image edge
- previous measured hand/pose disagreement >4% diagonal within 500 ms
- periodic refresh after 500 ms
- 100 ms minimum per-side interval (no backlog, actual rate sampled and exported)

## Tests and metrics
Stationary, rapid, rotation, crossed arms, later edge/reentry; repeat and freeze settings, annotate visible wrist centers on source frames across movements (ideally independent annotator). Compare matched-reference wrist RMSE/paired counts, overall coverage, calls, successful refinements, source-second rate, worker total and ROI component timing. Offline timing is not live FPS, fixed order and cold initiation confound compute comparisons. 15 Hz default cannot establish performance at 30 Hz. Export CSV+JSON without images privately. No accuracy claims from step sizes or coverage. Eight synthetic and mocked-worker tests passed, real browser inference pending. No ReactionTimeCV/SDK changes.
