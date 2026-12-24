# Virtual hand anchor and live integration protocol
2026-12-24 | Prospective exploratory evaluation, not a confirmed improvement.

## Implementations

- CVModelLab [hand-anchor benchmark](https://github.com/aaron-ragsdale/CVModelLab/commit/bb3a270c5ece57a72f88df459e02f9f82078ece2), live page [projection.html](https://aaron-ragsdale.github.io/CVModelLab/projection.html).
- ReactionTimeCV [experimental anchor integration](https://github.com/aaron-ragsdale/ReactionTimeCV/commit/e2df854c856410c263c6e7897f4926319666c985).
- Preserve original four-policy temporal benchmark and raw fingertip/wrist game controls. Same incremental implementation in both repositories; 17 Node tests passed including stream-vs-batch exact equality on synthetic sequence, geometry guard/recovery, prediction scoring exclusion and worker tests. JS syntax and required DOM IDs checked. Local Chromium binary unavailable, so real browser and webcam validation pending.

## Anchor definition

Given observed wrist W and elbow E in unmirrored image pixels, H = W + alpha (W - E), default alpha=0.35 (editable from 0 to 1). This is a task-specific cursor proxy, not a reconstructed palm or articulated hand. Candidate variants: fingertip average with wrist fallback (legacy), raw wrist, wrist One Euro, wrist Kalman, wrist hybrid, unguarded projection, guarded projection, guarded projection + One Euro. The image is scaled to fit 640×480 without changing aspect ratio; game maps the image point to the mirrored canvas once. No new model call per anchor.

The provisional guard uses a rolling median of up to 15 accepted forearm lengths, at least four observations before relative gating, min length 12 px, collapse below 0.45× or stretch above 1.9× median with >12 px absolute change. It withholds the projected point, resets One Euro on unavailable inputs, and clears length history after three consecutive relative rejections, allowing reseeding. Long gaps >150 ms reset length state. These settings are hypotheses: projective foreshortening can be legitimate. Missing wrist/elbow or out-of-image projection is unavailable, not fabricated. Hybrid wrist can predict at most 100 ms under the original tested settings, but predicted positions render only, excluded from game collision frames. All experimental modes leave baseline personal records unchanged. Game traces retain all same-frame candidates, sources, reasons, geometry, configuration, work time and score eligibility. 

## Guided test procedure
1. Keep model (Lite), requested delegate (GPU), camera setup and provisional filter settings constant. Start with extension 0.35.
2. Capture stationary, rotation with elbows/wrists held steady, slow and rapid reaches, rapid reversal, arm crossing, edge and reentry. Compare all eight candidates on the same observations, using multiple palm-center annotations per clip (not wrist center). Explicitly mark unobservable points by leaving them unlabeled; do not assign fictional references. Export JSON and CSV privately.
3. Evaluate per-anchor availability, per-side metrics, common-step >60 px count, RMS error at annotated visible palm centers and coverage of labels. Raw wrist disagreement is not accuracy. Compare guarded vs raw projection to isolate the gate, guarded vs guarded+Euro to isolate filtering. Separate legitimate movement and lag/overshoot from jitter using synchronized dense reference in later repeated trials.
4. In ReactionTimeCV Classic or single-target, compare identical durations/settings of fingertip control, wrist+Euro, and guarded projection+Euro, then optional other modes. Stop camera before changing anchor. Use comparison overlay and export diagnostics, anchor trace and target events for each round. Game target randomness and unknown physical timing preclude causal or validated hit-accuracy claims; use a fixed target sequence and external timing reference for future confirmation.
5. Do not release raw body motion data publicly or change SDK defaults until independent accuracy/lag/contact checks and representative device evaluation. LiteRT remains a separate runtime/model comparison.
