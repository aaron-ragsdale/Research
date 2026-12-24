# Proposed protocol: temporal tracking benchmark

**Status:** planned, not yet executed. Treat this as a draft protocol; tune on development clips before freezing the test suite.

## Questions and hypotheses

- Can temporal filtering reduce stationary jitter and large erroneous jumps without materially delaying fast reaches?
- Can anatomical constraints and uncertainty handling improve occlusion and reacquisition relative to raw wrist, One Euro and Kalman controls?
- What latency, coverage and compute trade-offs arise on different consumer devices?

## Paired comparisons

1. Record a guided clip with camera timestamps and retain all 33 image-space pose landmarks in a private, authorized dataset. Run the selected model once per clip; feed identical raw observation streams into all temporal methods with causal timestamps and no access to future frames.
2. Compare raw wrist (control), One Euro (adaptive smoothing), constant-velocity Kalman, and Kalman with anatomical/temporal outlier rejection and bounded prediction. Original fingertip average is an optional additional control; it represents a different anatomical proxy.
3. Log filter parameters, initialization, missing-value policy, maximum prediction horizon, uncertainty, gating decisions, and output source (observed/predicted/invalid). Never extrapolate indefinitely. Evaluate predicted visual positions separately from verified scoring contacts.
4. Run each variant on three or more recordings per condition; tune using development clips only, then freeze parameters and evaluate held-out recordings and devices. Counterbalance order where timing/thermal effects matter. Record browser/OS, device/GPU, input resolution, camera settings, power/thermal state, model version and commit. Include failure modes, not just successes.

## Guided tasks (10 seconds each)

Stationary hands; hand rotation with fixed wrist; slow horizontal reaches; rapid reaches; sudden reversal; image boundary; single arm across face; crossing arms; exit/reenter frame. Record task boundaries in the CSV. Repeat with different positions and lighting, and controlled target events. A long clip may be segmented to cap browser memory; preserve exact task timing.

## Independent reference

Annotate visible wrist centers on a stratified set of frames (including difficult examples), with image-coordinate transform checks and independent annotators where feasible. Mark occluded wrist as unobservable rather than inventing its location. Use a synchronized independent sensor or alternate camera only if available and validated. Ground-truth video and participant material remain private unless specifically approved for release.

## Primary metrics

- Stationary RMS displacement around the reference center; normalized pixel error with appropriate scale and observed coverage.
- Visible-wrist annotation error (median/p95/RMSE), coverage/abstention rate, errors during direction changes and occlusion recovery; report jointly valid counts and invalid cases.
- Time shift relative to reference on controlled motion, overshoot, identity swaps, recovery time after known reappearance.
- Added algorithm work p50/p95, missed deadlines, sustained render callback gaps, inference rate, result age. Physical motion-to-display latency requires separate instrumentation.
- Live target-contact false positives, false negatives and reaction time error against independently coded events; predicted-only contacts not scored.

Separate per-frame repeated measures from independent recordings/devices/participants. Report per-clip results, paired differences and uncertainty; avoid treating thousands of correlated frames as independent experimental replications. Evaluate trade-offs rather than selecting based solely on lowest jitter.

## Success criteria

Predefine acceptable tracking lag, accuracy, coverage, and compute budgets after collecting reference measurements, before confirmatory evaluation. Preserve low-latency interaction during fast movement; do not claim accuracy or energy savings from smoothness or fewer inference calls alone. Integrate into ReactionTimeCV first; only promote to OpenSportSense SDK after sustained gameplay tests and cross-device checks.

## Prototype availability (2026-12-24)

The [CVModelLab Temporal Tracking module](https://aaron-ragsdale.github.io/CVModelLab/temporal.html) implements the four causal estimators and guided task selector ([code commit](https://github.com/aaron-ragsdale/CVModelLab/commit/0c50e8cea026a54c665a0b3f8a520a1cfe83d70b)). Each task is captured separately (10 s default). The worker runs pose inference once per submitted frame; no automatic fallback. JSON contains the complete retained landmark stream (including missing observations), settings, outputs, and labels; CSV contains per-policy wrist outputs. Snapshot images are sampled and kept only in RAM for optional sparse reference labeling, not exported. Labeling is not a substitute for dense synchronized reference video; lag measurements and replayable images remain future work. Export JSON before replacing a capture; retain it privately. Synthetic tests passed; user-side camera execution and data collection are pending.
