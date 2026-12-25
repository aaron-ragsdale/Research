# Research decision log

Living log of technical decisions, evidence, limitations and criteria for revisiting them. Add a new dated entry rather than silently rewriting earlier reasoning when evidence changes.

## 2026-12-24 | Establish a device baseline before optimizing models

- **Observation:** 1080p camera requests delivered 720p. Browser frame callbacks had nontrivial tail intervals even without model inference. Brighter observations had shorter p95 intervals in these six runs, but this is not a causal lighting experiment.
- **Decision:** record actual resolution, frame delivery and image luma before comparing models. Keep requested settings distinct from delivered ones.
- **Revisit:** controlled lighting, camera/device and browser comparisons; record hardware metadata.

## 2026-12-24 | Select Lite as the initial fast model, not the universal winner

- **Observation:** on matching visible clip B, Lite took ~30.2 ms median on CPU, Full ~41.6 ms, both had full accepted wrist coverage. Their landmark locations and still spreads differed. Poorly framed clip A had low coverage for both.
- **Decision:** use Lite for initial live performance experiments, retain Full as an accuracy/coverage candidate.
- **Revisit:** independent manual labels on held-out varied clips; quantization, models and runtimes only after matched preprocessing and output validation.

## 2026-12-24 | Evaluate scheduling independently of model choice

- **Observation:** half-rate hold is a strong simple baseline; prediction/hybrid did not reliably reduce disagreement with a full-rate approximate reference. On clip B Lite, adaptive reduced calls from 120 to 73; on A, poor coverage elicited 110 calls and extra work. Baseline timing slowed dramatically late in B.
- **Decision:** keep adaptive scheduling experimental; distinguish no person/occlusion from uncertainty, use backoff and latency budgets, compare hold, prediction and patch tracking at identical source timestamps. Do not infer energy savings from call count.
- **Revisit:** randomized/reversed repeats, independent reference, sustained workload and multiple devices.

## 2026-12-24 | Separate execution architecture from tracking policy

- **Observation:** single four-second paced replay yielded 11.25 ms median model calls for Worker/GPU vs 34.9 ms for Main/CPU; both GPU modes submitted all 120 frames. Worker/CPU preserved render callback responsiveness but had fewer model calls. GPU-only execution was not independently verified.
- **Decision:** integrate the benchmarked classic MediaPipe worker and explicit OffscreenCanvas into ReactionTimeCV; retain main/CPU comparisons. One request in flight, latest frame, no queue; display fallback status. No automatic SDK policy yet.
- **Revisit:** repeat under sustained live game load and on different devices, record hardware profile, check capability failures, rendering latency and actual GPU utilization where possible.

## 2026-12-24 | Cursor stability is not the same as computational efficiency

- **Observation:** three live rounds maintained ~60 callbacks/s and ~29 inference results/s, yet the developer reported jitter at camera edges, hand rotations and arms crossing face.
- **Decision:** instrument both hand proxies on identical observations. A better inference FPS alone cannot resolve landmark association or occlusion.
- **Revisit:** synchronized controlled recordings with task labels and independent annotations.

## 2026-12-24 | Wrist anchor is an experimental control, not yet the final contact model

- **Observation:** paired gameplay median consecutive displacement 4.18 px wrist vs 4.86 px original fingertip proxy; >60 px steps 9 vs 16. Near-edge p95 was not better (28.80 vs 27.60 px). One 168 px wrist step coincided with a 217 px jump in the original proxy even though fingertip usability checks passed. These are observations, not proof of tracking error without ground truth.
- **Decision:** preserve raw wrist and original proxy as separate comparison conditions; wrist experiments don't modify baseline personal records. Investigate One Euro, Kalman and anatomically constrained tracking using identical causal streams. Predicted points may assist visualization but should not independently earn points until validated.
- **Revisit:** include measured lag, contact correctness, missing/occluded coverage and reacquisition, not merely smoothness. Keep algorithms out of SDK until validated live.

## Open questions

- Can a confidence-aware scheduler distinguish absent vs uncertain landmarks while maintaining real-time deadlines?
- How much can anatomical constraints (shoulder/elbow/wrist relationships) help during occlusion without biasing athletic movements?
- What uncertainty and recovery behavior prevent spurious interaction events at high speed?
- How does device-dependent resource use and sustained latency change with model, execution backend, camera size and concurrent game work?
- What is the impact of local, accessible motion interaction on learning and formative assessment? This needs an independent learning-sciences study, not inference from system metrics.

## 2026-12-24 | Implement matched-stream causal tracking comparisons

- **Decision:** [Temporal tracking lab prototype](https://github.com/aaron-ragsdale/CVModelLab/commit/0c50e8cea026a54c665a0b3f8a520a1cfe83d70b) captures one guided task through the pinned Pose Lite/Full/Heavy worker, retains all 33 raw landmarks and timestamps, and evaluates four policies offline against the same observations. Snapshots sampled approximately every 0.5 s allow sparse manual wrist labels. No original video is preserved in exports.
- **Initial parameters:** One Euro min cutoff 1.5 Hz, beta 0.015 (pixel units), derivative cutoff 1 Hz; Kalman measurement noise 6 px, acceleration noise 1200 px/s². Hybrid innovation and coarse image-space anatomical gates, prediction horizon 100 ms, gap 150 ms, reset after 3 successive rejects. These values are hypotheses, not validated thresholds. Kalman control does not emit predictions on missing samples.
- **Validation:** five synthetic method/coverage/causality/recovery tests passed; live browser and independent annotation validation pending. No new empirical performance results or SDK changes. Collect task-specific recordings and freeze parameters before held-out evaluation. Keep LiteRT artifact/runtime comparisons separate from landmark filter comparisons.

### Temporal benchmark capture/evaluation validation fix (2026-12-24)

Initial live recording reached evaluation but the acceleration-noise field rejected the intended 1200 px/s² default (minimum 50, increment 100). [Fix 2c6f8c3](https://github.com/aaron-ragsdale/CVModelLab/commit/2c6f8c3edd8667d6abf7f9ac383099a050784136) uses a 50-unit increment, verifies each HTML input default with a sixth automated test, and allows raw JSON export even when evaluation fails. The workaround for the old loaded version is 1250; these settings must be identified correctly if comparing data. No empirical result has been inferred from the failed evaluation.

### First matched stationary capture (2026-12-24)

[Stationary pilot](experiments/2026-12-24-temporal-stationary.md): One Euro reduced p95 frame-to-frame step magnitude 66.8% versus raw, but overall within-side RMS spread only 7.6%; Kalman and Hybrid produced identical outputs because no gating/prediction was triggered. No independent reference or filter settings JSON supplied. Retain all methods; prioritize rapid movement and occlusion before model selection. No SDK changes.

### Wrist rotation asymmetry (2026-12-24)

[Rotation pilot](experiments/2026-12-24-temporal-rotation.md): left raw p95 step magnitude 32.66 px vs right 12.44 px (2.63×), with 100% accepted observations on each side. One Euro reduced step magnitude but one manually labeled frame does not establish accuracy. Hybrid gate never triggered. Repeat matched isolated left/right rotations and camera positioning, compare model variants and collect independent sparse labels with JSON. Do not treat accepted landmarks as necessarily accurate or tune thresholds from this one exploratory clip. No SDK change.

### Slow reaching and anatomical rejection (2026-12-24)

[Slow reaching pilot](experiments/2026-12-24-temporal-slow.md): hybrid rejected 14 left measurements, predicting 11 and withholding 3; no right rejection. On common valid steps left p95 was 42.34 px raw, 21.41 Euro, 25.60 Kalman, 21.44 hybrid. Maximum hybrid jump 42.71 px vs Euro 75.24 px; no independent reference. Keep settings unchanged for subsequent temporal tests. Future separate ablation: task-specific projected hand using wrist + forearm direction, calibrated extension and elbow/wrist geometry, compared with raw wrist/fingertip controls. Foreshortening and true hand articulation are limitations. No SDK changes.

### Rapid reaching and filter overshoot risk (2026-12-24)

[Rapid reaching pilot](experiments/2026-12-24-temporal-rapid.md): One Euro lowest median step for both sides; Kalman variants fewer >60 px steps, but both reported three invalid out-of-bounds left outputs; hybrid rejected six measurements in total and had larger maxima than ordinary Kalman on both sides. No independent accuracy or lag reference. Keep parameter values and policies unchanged; test reversals, edge and occlusion before selecting. Treat out-of-bounds/withheld outputs as availability failures; assess contact error separately. No SDK change.

### Direction reversal and legitimate acceleration (2026-12-24)

[Direction reversal pilot](experiments/2026-12-24-temporal-reverse.md): hybrid rejected 68 raw observations (61 extreme innovation, 7 anatomy+innovation), predicted 50 and withheld 18. On common consecutive steps, >60 px counts raw/Euro/Kalman/hybrid = 54/19/12/6, but hybrid raw disagreement rose to 43.74 px left and 35.85 px right. Legitimate abrupt acceleration may violate constant-velocity assumptions; accuracy is unknown. Future controlled evaluation: adaptive process noise, geometry/confidence-informed gating, independent labels and hit timing. Keep current tests unchanged. No SDK changes.

### Camera-edge pilot did not reproduce large jumps (2026-12-24)

[Camera-edge pilot](experiments/2026-12-24-temporal-edge.md): all policies had full valid wrist availability, no >60 px steps and no hybrid gate activation. One Euro p95 left/right 7.99/7.57 px vs raw 11.97/10.62 px. Exact image size absent; cannot establish proximity to boundary or isolate edge effects. Matched central/edge movements and occlusion/orientation comparisons needed. Keep current tests unchanged; no SDK changes.

### Hands crossing face (2026-12-24)

[Face-crossing pilot](experiments/2026-12-24-temporal-face.md): 595/600 valid observations across all methods, only initial right acquisition missing; all filters reduced >60 px steps from 3 to zero. One extreme-innovation rejection and predicted replacement was 95.87 px from raw; no ground truth to determine cause. Does not reproduce large live-game disruption; compare matched pose/anchor/game outputs and annotate occlusion before attribution. Keep parameters frozen. No SDK changes.

### Arms crossing and longer missing-landmark intervals (2026-12-24)

[Arms-crossing pilot](experiments/2026-12-24-temporal-cross.md): raw left valid 216/300 vs right 297/300; longest left gap 34 frames (~1.13 s). Hybrid increased total valid outputs from 513/600 to 538/600 via 26 missing-measurement predictions, three innovation replacements, and one additional out-of-bounds invalid. Long gap remained. No independent reference; occluded predictions may be inaccurate. Revisit using full joint/visibility traces, anatomical virtual anchors and conservative recovery; preserve scoring safeguards. Complete current tests unchanged.

### Completed nine-task temporal pilot (2026-12-24)

[Reentry](experiments/2026-12-24-temporal-reentry.md) and [aggregate synthesis](experiments/2026-12-24-temporal-summary.md): 2,691 frames and 5,382 potential observations per policy. On 5,064 common consecutive valid steps, >60 px counts 121 raw, 50 Euro, 27 Kalman, 14 hybrid. Hybrid 5,213/5,382 valid vs raw 5,192/5,382, 158 predicted outputs and 132 gated measurements. These counts show suppression, not correctness. Freeze the exploratory baseline; compare virtual anatomical anchor, adaptive noise/gating, visibility-aware prediction and selective model fusion on independently annotated held-out recordings. Keep LiteRT comparison separate and do not alter SDK scoring until contact accuracy is validated.

### Experimental simulated-hand and live filtering integration (2026-12-24)

Implemented [prospective hand-anchor protocol](protocols/virtual-hand-anchors.md), CVModelLab bb3a270 and ReactionTimeCV e2df854. Original control remains default; added matched projected, guarded and filtered variants plus streamed wrist controls. Predicted wrist points cannot independently score, no personal record updates in experimental modes. Forearm shortening can be legitimate; current rejection/extension values provisional. 17 synthetic/static checks passed, local browser executable unavailable; live test pending. No new accuracy or performance result or SDK default claim.


### Projected hand preliminary live negative result (2026-12-24)

[NEXT-02-J1](experiments/2026-12-24-projected-hand-game.md): selected guarded + Euro projected hand felt worse to developer. In ~7 seconds active gameplay, common-step p95 65.54 px projectedEuro vs 47.34 px wristEuro, >60 px steps 18 vs 7 (293 common pairs); 321 vs 348 finite positions (422 potential observations). Geometry guard rejected 26 additional positions versus raw projection. Runtime median window pose rate 29.5 FPS; all-anchor processing p95 0.10 ms. No independent reference or event data, so displacement cannot establish accuracy. Do not promote fixed extrapolation as default. Retain experimental modes for research; next compare wrist Euro, ordinary Kalman, and original control in matched gameplay with event/latency metrics. Keep SDK unchanged until validation.


### Repeat anchor runtime and proposed spatial refinement (2026-12-24)

[NEXT-02-J2](experiments/2026-12-24-anchor-runtime-repeats.md): 3 Classic live rounds, 89 active windows. All modes 29–29.5 pose FPS and 60 render FPS, median window inference 27.375–27.60 ms. Mean reported both-hands fraction wristEuro 99.78%, projected 97.78%, projectedEuro 96.51%; not accuracy or matched clips. Next prioritize mapping validation, independent wrist/palm annotations, direct hand model and pose-guided hand-region refinement at matched compute budgets, with occlusion/identity and hit metrics. No SDK change.


### Matched hand refinement lab implementation (2026-12-24)

[Spatial estimation protocol](protocols/spatial-estimation.md), CVModelLab 846b752. New separate lab captures source images before sequential matched evaluation; pose VIDEO and stateless full-frame/ROI hand inference, visible wrist association, independent wrist and palm labels, offline timing. Nine synthetic/mocked worker tests passed; browser executable missing, real live inference not verified. Do not treat offline component timing as achieved FPS or accuracy. ReactionTimeCV and SDK unchanged.


### Lighting as a confound and design variable (2026-12-24)

Developer reports simulated hand and models improved with better lighting. [Repeat telemetry](experiments/2026-12-24-anchor-runtime-repeats.md) shows projectedEuro median luma 107→111 and mean window both-hands fraction 78.23%→96.51%, across different rounds of unequal duration. This is not a causal effect estimate. Retain projection controls and compare fixed-light algorithm conditions plus separate repeated illumination conditions with labels. Do not promote any anchor yet.


### First matched spatial stationary recording (2026-12-24)

[Results](experiments/2026-12-24-spatial-stationary.md): source 640×480, 100 frames. Full-frame hand detector returned two candidates every frame but pose-based identity association retained 167/200, left 67/right 100. ROI retained 175/200 but took 33.75 ms median vs 23.20 ms full; on 131 common wrist steps p95 full 7.39 vs ROI 14.41 px and raw pose 19.68. No reference labels. Pose wrist often differs substantially from hand wrist; audit association and crop placement rather than blame detector. User prioritizes gamma/contrast trials; keep preprocessing ablation separate from identity changes. No SDK change.



## NEXT-03-S1-L | Matched preprocessing ablation (implemented 2026-12-24)

[CVModelLab 45dec53](https://github.com/aaron-ragsdale/CVModelLab/commit/45dec53de6cd02e07bb0839f0cebb16b9c702f2a) adds four preprocessing modes to Spatial estimation: unmodified control, RGB gamma 0.65 (equivalent to existing ReactionTimeCV optional gamma), global luma contrast using 2nd/98th percentiles and centered max gain 2 (skip range <24), and gamma then contrast. No CLAHE yet. Process original decoded source frame before pose resizing and hand inference/cropping, compare all four on identical capture, fresh worker/models each mode in fixed order, shared labels. Raw diagnostic readback is included in preprocessing timing; do not assume raw production overhead equals the raw diagnostic time. Report before/after luma mean, percentile spread, dark/bright fraction, preprocessing timing, candidate/attributed coverage, common-reference RMSE across modes, model timings. Step P95 is conditional on each mode's own valid pairs, not accuracy. Repeat physical illumination as separate factor; keep same camera and motion, record labels, compare fixed modes first before implementing adaptation. 15 synthetic and mocked-worker tests passed; real browser model inference not yet verified. Game already has optional gamma mode gamma 0.65, but no new game/SDK change. Prior telemetry light_mode=off; no empirical preprocessing results yet.

### Live gamma pilot (2026-12-24)

[Results](experiments/2026-12-24-gamma-game.md): developer reported improvement with gamma active; unlike earlier raw projectedEuro run, gamma pilot had 17.4 vs 29 pose FPS, 30 vs 60 render callbacks/s, 21.6 ms median window preprocessing p95 and 32.45% vs 96.51% mean reported two-hands fraction. Runs differ; no spatial or game-event reference. Retain subjective assessment and quantitative caveats, prioritize matched preprocessing study, then optimize overhead if beneficial. No default or SDK change.

### Matched rapid-reaching illumination ablation (2026-12-24)

[Results](experiments/2026-12-24-spatial-rapid-lighting.md): full hand availability raw/gamma/contrast/combined 94/96/91/86 of 200; ROI 113/116/88/92. Pose wrist 200/200 each, no reference labels. Global contrast increased near-dark/bright pixel fractions; gamma alone marginal coverage gains. Offline CPU preprocessing median 26.75/149.3/169.7/98.5 ms, raw diagnostic overhead; fixed run order, not production cost or live FPS. Do not default-enable enhancement; first repeat lower light with labels and optimize gamma on GPU or lower resolution if justified; do not use step magnitude as accuracy. No SDK changes.


### NEXT-03-L2 | Adaptive gamma coverage/throughput trial (implemented 2026-12-24)

[ReactionTimeCV 65d96f7](https://github.com/aaron-ragsdale/ReactionTimeCV/commit/65d96f7a5d41f9c79b51e20fc13dc4792bac9c47) updates existing experimental Adaptive mode, retains raw Off default and manual On (gamma .65). Probe a 64×36 sample every 500 ms; global and central luminance/shadows are heuristics, not calibrated lux or body segmentation. Dim classification uses global mean <90 and dark fraction >.25 or center mean <80 and center-dark fraction >.35 with global mean <130; very dim thresholds <65 and >.45 or center <60 and >.5 with global <125. Dark pixels <64, bright ≥235. Clear mean ≥100 and center ≥90. Three successive dim probes, >=12 accepted raw results spanning >=1.2 s within 2.5 s, >=25% pose presence and mean selected eligible-hand coverage <.92 permit a 2.5-s trial (gamma .85 dim, .65 very dim). Keep only if coverage improves >=.08 absolute, accepted pose rate >=.8 baseline, frame age p95 ≤100 ms where available. Recheck active mode after 3.5 s; revert on lost gain/budget, clear scene (three probes), unknown/stale probe. Rejected trial cooldown 10 s; gameplay phase change resets raw baseline. Cached gamma LUT; raw frames bypass transform. Experimental anticipatory heuristic, not a controlled causal estimate; coverage does not measure accuracy. Log accepted frames per actual gamma, lighting metrics/reason, trial baseline/candidate, per-frame gamma, probe cost. 13 synthetic/mocked worker tests and JS syntax passed; real browser inference unverified. No SDK change. Compare Off/On/Adaptive with fixed lighting/anchor/configuration, counterbalance order, record scene changes, evaluate coverage, throughput, frame age, actual gamma-active fraction, contact metrics, and subjective experience. Matched offline preprocessing and independent annotation remain necessary.

### Adaptive hand refinement (2026-12-24)

[Protocol](protocols/adaptive-refinement.md), CVModelLab d2542e2: actual scheduled crop calls on identical captured images, pose fallback on skipped/failed hand refinements. No stale outputs, no rescue of missing pose ROI yet. Eight synthetic/mocked worker tests passed; live validation pending, no SDK changes.

### Face/out-of-frame spatial observation (2026-12-24)

[Results](experiments/2026-12-24-spatial-face.md): user reported hands left frame at times; body wrist 150/200, full hand 33/200, ROI 29/200. In 21 frames with neither pose wrist, direct hand detector returned zero candidates. Do not conflate true absent/occluded hands with error; association depends on pose wrist. Test F remains separate, prioritize independent visible/occluded/out-of-frame labels and accurate reentry assessment; no SDK changes.

### First actual adaptive schedule result (2026-12-24)

[Rapid baseline](experiments/2026-12-24-refinement-rapid.md): adaptive 53 calls vs continuous 300 (82.3% reduction); 20 vs 136 accepted hand refinements; ROI summed processing 1429.3 vs 6565.4 ms (78.2% reduction), all fused outputs available due pose fallback. No wrist reference labels, no accuracy equivalence claim. Adaptive p95 total 73.07 ms, offline; no claim live 30 FPS. User reports prior webcam baseline, model not exported. Compare external webcam at matched resolution and label visible wrists. No SDK changes.

### External webcam gameplay observation (2026-12-24)

[Results](experiments/2026-12-24-camera-game.md): user reported substantially better gameplay with EMEET C960, same 640×360 actual capture. Compared with earlier original-anchor pilot at similar nominal configuration, 30 active windows each; median inference 27.60→21.475 ms, mean window two-hand eligibility 99.25→100%, median pose FPS 29.5→29, rendering 60 both, skipped/observed 2.97→1.90%. Distinct sessions, application revisions, movements and unmeasured imaging/browser conditions; no causal or spatial accuracy claim. Camera identification not exported. Add camera selection/metadata to planned SDK and benchmark interfaces; alternate cameras at matched resolution, then vary resolution separately; evaluate reference landmarks and game events. No SDK change.

### Hardware-aware reference and recovery design (2026-12-24)

[Proposed protocol](protocols/hardware-aware-evaluation.md): favorable raw reference (external webcam, good lighting, GPU worker, full-rate pose and no optional enhancement/filters), isolated constraints, paired raw/fixed/adaptive comparisons under each constraint, then preplanned factor combinations and cross-device testing. Use ground-truth and task metrics separately from favorable reference, log actual capture and execution settings, freeze acceptance margins on development data, and include adaptation overhead. No new measurements, causal claims or SDK changes.

### Live capture resolution pilot (2026-12-24)

[Results](experiments/2026-12-24-camera-resolution-game.md): 640×360 vs 1920×1080; 30 active windows each, assumed same external camera (latest identity unconfirmed). Median inference 21.475→28.55 ms; pose 29→27.25 FPS; frame-age p95 window median 29→38.35 ms; skipped/observed 17/895→68/889; two-hand eligibility 100% and render 60 both. Different live sessions and luma 107→100, no ground-truth labels. Provisional 360p candidate for ReactionTimeCV on tested device; repeat and include 720p and task accuracy, record actual camera label. No causal resolution claim or SDK change.


### Lower resolution pilots (2026-12-25)

[480p gameplay and 360p rotation](experiments/2026-12-25-lower-resolution.md) support repeating explicit 360p game capture and inspecting hand crops before changing SDK defaults. Camera identity and spatial accuracy remain unresolved.


### Capture / ROI comparison (2026-12-25)

[360p repeat and B–E protocol](experiments/2026-12-25-capture-roi.md). Lower resolution did not guarantee faster execution: latest 360p game had 20 pose FPS versus earlier 29. Separate same-image input processing from source capture and live VIDEO tracking. No SDK changes.


### First matched capture / ROI result (2026-12-25)

[Built-in 360p comparison](experiments/2026-12-25-capture-roi-built-in.md): B/C identical inputs/results, D reduced supplied pixels by 19.64% but increased offline median total cost and reduced wrist availability, E 83 hand calls, 26 fresh hand outputs, equal availability. No reference labels and no 1080p evidence. Explicit camera selection added for next run. No SDK change.


### External 1080p capture / ROI result (2026-12-25)

[EMEET 1080p](experiments/2026-12-25-capture-roi-emeet.md): D 26.8 vs B 29.4 ms median total, 32.43% fewer input pixels; 296/296 available for all. C 35.8 ms despite smaller supplied image; potential deferred canvas/GPU processing and order effects require input-type controls. E 43 hand calls, 23 used, p95 62.28 ms. No labels, no accuracy or live FPS claim. Camera selector verified by export. No SDK change.


### Browser input pipeline isolation (2026-12-25)

[Protocol](protocols/input-pipeline.md): five matched input paths, no-model ACK, stage timings, forward/reverse order, warmup excluded and blinded visible wrist labeling. Measurements pending. Timing cannot directly identify GPU transfers. No SDK changes.


### First input pipeline forward pilot (2026-12-25)

[Results](experiments/2026-12-25-input-pipeline-forward.md): actual EMEET 640×480 despite 1080p request, all five paths same dimensions, identical available wrist coordinates. Worker canvas-to-bitmap path p50 total 55.6 ms vs 18.25 direct, p95 132.18 ms; ACK p50 0.2–0.3 ms. No direct GPU-transfer measurement or labels. Repeat reverse order on retained clip and capture verified 1080p. No SDK change.


### MathReact cross-application transfer of architecture (2026-12-25)

[Implementation](https://github.com/aaron-ragsdale/MathReact/commit/58140f4d5bc072ffb36235f0bd9c8c6cf2ca46bb): moved both Pose and dedicated Hands to the shared classic worker pipeline with the ReactionTimeCV-pinned MediaPipe runtime (0.10.36-rc.20260613), explicit OffscreenCanvas for the worker model, native ImageBitmap transfer, at most one inference in flight, and main/CPU fallback. Dedicated Hands retains the full hand landmarks and handedness for its existing contact geometry. Set Pose Lite / Auto requested 360p / 30 FPS inference limit / prefer worker / preferred GPU where available / gamma off as an initial MathReact condition, not a universal SDK default. Full, Hands, main and CPU remain controls. No evidence that the slow canvas-to-bitmap conversion caused MathReact jitter: its old dedicated hand path used synchronous inference in the game's render loop, and its pose path used an earlier runtime. These are hypotheses, not confirmed causes.

**Measurements:** export local performance JSON alongside results CSV. Per-event timestamps, scheduling skips, bitmap creation, worker round trip, light probe, preprocessing and model-call time, callback-to-result age, normalized eligible cursor points and contact events; per-window active render FPS, frame-gap p95, camera drawing call time, actual camera dimensions, engine/delegate and fallback. Worker round trip overlaps other stages; camera drawing CPU time may omit deferred GPU work. Model-call time does not directly measure GPU kernels, and callback-to-result age excludes sensor exposure latency. Accepted results need not contain usable hands. JSON does not persist video or device IDs.

**Next study:** with same camera, actual resolution, light, motion, game settings and model, run randomized 60-second rounds, at least three repetitions per condition: (A) Lite/worker/preferred GPU/background, (B) A with main thread, (C) A with hidden camera, (D) Full in place of Lite, (E) Hands with worker, (F) Hands with main. Record actual delegate; do not pool fallback with requested GPU. Compare p50/p95 stage costs, render gaps, scheduling drops, eligible cursor coverage, result age and gameplay. For cursor/collision accuracy, collect independently annotated held-out video with known visible target positions and timestamps; distinguish actual contacts from game-emitted contacts and measure false hits, misses, positional error, lag and reacquisition. The current exports support exploratory event alignment but no accuracy claims without those independent reference labels.

**SDK direction:** shared execution backend contract for pose and hands (plus future LiteRT/ONNX), explicit capabilities and fallback reason, direct transfer where supported, configurable capture/inference rates, fresh-source-only interaction decisions, render-independent scheduling, pipeline stage telemetry, camera/actual resolution metadata, task-specific tracking and contact policy separated from scheduling. Keep adaptive processing opt-in until controlled device-specific evaluation; select defaults based on task quality and resource constraints rather than resolution or FPS alone. Build the reusable SDK only after validating on both MathReact and ReactionTimeCV and across target devices. Local syntax checks and mocked worker transport/model-output tests passed; real webcam, browser GPU runtime, game collision behavior and improvements remain unverified. No SDK repository code changed.

### MathReact initial live usability observation (2026-12-25)

Following the shared worker/runtime/scheduling update, the developer reported that MathReact worked much better. This is a positive single-user qualitative observation, not a controlled comparison. Camera, lighting, model, actual delegate, resolution, duration and performance metrics have not yet been supplied for this run. Preserve the current working implementation as the control. Next collect performance JSON and results CSV from matched 60-second rounds, comparing worker vs main and background vs hidden before varying model or filter. Repeat at least three times per condition, alternate order, record actual execution paths, and distinguish subjective usability and gameplay outcomes from independent spatial accuracy. No inference-stage attribution or SDK-wide performance claim yet.

### MathReact first quantitative worker baseline (2026-12-25)

[Results](experiments/2026-12-25-mathreact-baseline.md): external EMEET actual 640×360, Lite Worker/GPU, 1,798 accepted / 2,302 observed (21.9% busy skips), 23.0 accepted results/s, 60 render FPS median, 30.3 ms inference median (43.615 p95), 32 ms result age median, 100% conditional two-hand eligibility. Tail inference worsened in last chronological third; no causal attribution. No stale gameplay, one countdown stale. 32/40 math answers correct, no independent spatial/contact labels. Preserve current implementation and run matched main/GPU then hidden background; no SDK changes. Raw exports remain private; source hashes in notebook.

### MathReact main GPU 1080p pilot (2026-12-25)

[Results](experiments/2026-12-25-mathreact-main-1080p.md): B1 actual 1920×1080, main/GPU, Lite, 1,517 accepted, 399 rate-limited, zero busy/stale gameplay; 16.2 ms median model call vs 30.3 worker/360p, 17.6 ms median result age vs 32.0. Equal first-60-second window had 2/60 vs 0/60 windows with p95 render gap >20 ms. Different actual resolution and live movement confound backend attribution. Complete 2×2: main/360p next, worker/1080p thereafter, then repeat conditions and validate spatial outcomes independently. Do not change SDK defaults yet. No raw data published.

### MathReact main GPU 360p pilot (2026-12-25)

[Results](experiments/2026-12-25-mathreact-main-360p.md): Lite main/GPU at actual 640×360, model median 20.6 ms vs worker A 30.3 (32% lower), result age 21.5 vs 32 ms, render median ~60 FPS; 1429 accepted, 460 rate-limited, zero busy and gameplay stale, both hands eligible on every accepted result. 24/26 math answers correct; no CV accuracy inference. Capture matches A, but one live run per cell and differences in lighting/movements/order. Complete worker/1080p, then repeat conditions. Rate limiter now deserves separate 30 vs unlimited comparison on matched capture because main runs skip only due to cap. SDK unchanged; raw exports remain private.

### MathReact worker GPU 1080p and four-cell pilot (2026-12-25)

[Results](experiments/2026-12-25-mathreact-worker-1080p.md): Lite worker/GPU 1920×1080, 22.4 ms median model call, 24.2 ms result age, 1,802 accepted/2,002 observed, 199 busy skips; one submitted result unmatched. Higher accepted rate 26.1/s but stable ~30 FPS rendering from countdown through gameplay (prior three cells ~60), p95 model 41.5 ms. This cadence difference and luma/order/movement differences confound backend-resolution effects. Main showed lower median at both resolutions in the four single runs; not causal or universal. Repeat B3 checking foreground/monitor/display refresh/power and idle rAF before camera; then test main 360p 30 vs unlimited inference with 30 camera FPS; repeat matrix in alternating order. No SDK changes or raw exports published.

### MathReact 1080p worker repeat: runtime state matters (2026-12-25)

[Results](experiments/2026-12-25-mathreact-worker-1080p-repeat.md): same reported Worker/GPU Lite 1920×1080 as B3; render cadence returned from 30 to ~60 FPS, model median 22.4→43.8 ms, accepted 26.1→14.6/s, busy skips 9.94%→50.47%. Repeat chronological-third median model time 32.8/35.3/68.35 ms. No fallback; no independent thermal, display or GPU-contention evidence. Static benchmark alone may not characterize sustained behavior; design SDK runtime measurements and guardrails, not universal backend/resolution rules. Next main/GPU 360p 30 camera/Unlimited inference (compare B2), then hidden vs background with matched render cadence and repeated conditions. No SDK changes or raw publication.

### MathReact Worker 1080p unlimited exploratory run (2026-12-25)

[Results](experiments/2026-12-25-mathreact-worker-1080p-unlimited.md): actual worker/GPU 1080p, inference unlimited, 1,221 accepted/2,211 observed, 990 busy skips, 16.28 accepted/s, 60 render FPS, model median 34.1 ms with stable thirds 34.4/34.0/34.2. Capped worker runs had zero rate-limited skips, so no evidence that removing cap caused the observed improved consistency. Main/GPU 360p unlimited still pending; compare to B2 where 460 opportunities were limited. SDK unchanged, raw sources private.

### MathReact Main 360p unlimited scheduler comparison (2026-12-25)

[Results](experiments/2026-12-25-mathreact-main-360p-unlimited.md): actual main/GPU 640×360 at 30 FPS, Lite unlimited. All 1,771 observed opportunities accepted (29.52/s vs B2 22.33; capped B2 skipped 460 due to limit). No busy/gameplay stale, 100% conditional two-hand eligibility. Median model 18.3 ms, age 20.0 ms, render ~60 FPS, yet 5/60 windows with p95 gaps >20 ms vs 0/60 capped first 60s. Luma/movement/system state uncontrolled, no independent accuracy. Source-paced scheduling is promising but repeat before default selection; next B2U hidden camera vs background to investigate concurrent rendering, then alternating repeated conditions. No SDK changes or raw data published.

### Cross-camera capability and delivery profiling (2026-12-25)

[CVModelLab camera baseline update](https://github.com/aaron-ragsdale/CVModelLab/commit/c815df99e9381f8a0143f1be35d5cb1e71653962): generic camera test alias, allowlisted capability and active setting snapshots, observed frame callback offsets, optional presented-frame counter/media-time metadata, thumbnail luma contrast and Laplacian edge-energy proxies, JSON profile export and added CSV summary fields. No images, camera device IDs or hardware-reported names exported; raw profiles may include browser/hardware metadata and remain private. Syntax and synthetic whitelist/quality tests passed; physical webcam and iPad browser validation pending. Test external EMEET and built-in webcam on same browser/device first, then iPad front camera as separate device/browser condition. Three 10-second runs per requested 360p/720p/1080p at 30 FPS (5 s still, 5 s moving; keep room, subject framing, visible tab, display and power state consistent); verify delivered settings and record unsupported or identical modes rather than invent a comparison. Export profile JSON + CSV per camera and separate Hardware JSON per device. Frame callback observations are not sensor exposure measurements, capability ranges do not guarantee joint modes, thumbnails are scene-dependent not optical quality labels; no model inference or adaptive scheduler claims. Follow with controlled inference and scheduling tests. No SDK code changes.

### First cross-camera profile export (2026-12-25)

[Results](experiments/2026-12-25-camera-profile-720p-first.md): both actual 720p/30; external vs built-in observed 29.4 vs 29.9 FPS, p95 callback gaps 47.5 vs 48.4 ms, thumbnail edge-energy proxy 3733.1 vs 706.8, luma 84.3 vs 101.9 and near-limits 22.6% vs 2.7%. Two runs only, uncontrolled framing/exposure/scene and no independent optical/landmark labels; no optical sharpness ratio or tracking effect claimed. CSV only, capability JSON still needed. Repeat 720p with matched scene, then 360p/1080p, iPad separately. No SDK change.

### Cross-camera JSON: media time vs callback timing (2026-12-25)

[Same 720p pilot, JSON follow-up](experiments/2026-12-25-camera-profile-720p-first.md): browser capability maxima external 1920×1080 and built-in 1280×720, frame-rate maxima both ~30; actual 720p30 resizeMode none. Media timestamp p95 intervals 34.067/33.733 ms vs callback wall-clock p95 47.2/48.23, maximum media gaps 34.166/33.933 vs callback 81.2/50.4. No presented-counter jumps. Source timestamps are not sensor exposure times. Same two original runs, not added repetitions. This motivates source-time-paced scheduling and independent callback-age telemetry; not yet proof of improved inference scheduling. No SDK changes.


## 2026-12-25 Camera frame identity

Prefer presentedFrames for camera callbacks. The [iPad trace](experiments/2026-12-25-ipad-camera.md) showed 300 callbacks with frozen mediaTime. ReactionTimeCV 479d063 passed metadata replay. Verify live tracking before SDK adoption.
