# Experiment registry

Append every completed or failed experiment with a stable ID, date, data provenance, code/version and interpretation. The [2026-12-24 notebook](2026-12-24-pilot.md) contains the detailed findings; [summary JSON](../results/pilot-summary.json) contains source hashes and aggregate metrics. All pilot runs are exploratory.

| ID | Date | Experiment | Evidence / scope | Status |
|---|---|---|---|---|
| PILOT-01 | 2026-12-24 | Camera baseline | Six distinct runs, two overlapping raw exports | Measured |
| PILOT-02A | 2026-12-24 | CPU model replay, clip A | 120 frames/model, Lite/Full, weak wrist coverage | Measured |
| PILOT-02B | 2026-12-24 | CPU model replay, clip B | 120 frames/model, Lite/Full, strong wrist coverage | Measured |
| PILOT-03A | 2026-12-24 | Scheduling, clip A Lite | Seven policies | Measured |
| PILOT-03B | 2026-12-24 | Scheduling, clip B Lite | Seven policies | Measured |
| PILOT-03C | 2026-12-24 | Scheduling, clip B Full | Seven policies | Measured |
| PILOT-04 | 2026-12-24 | Execution architecture | Four CPU/GPU × main/worker configurations | Measured |
| PILOT-05A | 2026-12-24 | Live gameplay, original anchor | 30-second round | Measured |
| PILOT-05B | 2026-12-24 | Live gameplay, wrist | 30-second round | Measured |
| PILOT-05C | 2026-12-24 | Live gameplay, wrist repeat | 30-second round | Measured |
| PILOT-06 | 2026-12-24 | Paired hand-anchor trace | 2,910 hand observations; 1,749 paired gameplay steps | Measured |
| NEXT-01 | TBD | Device profiling and sustained execution | Hardware profile, model/backend repeats with reversed/randomized order | Planned |
| NEXT-02 | 2026-12-24 | [Temporal tracking pilot synthesis](2026-12-24-temporal-summary.md) | Nine tasks, four matched estimators; confirmatory evaluation pending | Exploratory measured |
| NEXT-02-A | 2026-12-24 | [Stationary first recording](2026-12-24-temporal-stationary.md) | 300 frames, 4 matched policies | Exploratory measured |
| NEXT-02-B | 2026-12-24 | [Wrist rotation recording](2026-12-24-temporal-rotation.md) | 299 frames, 4 matched policies, side-specific comparison | Exploratory measured |
| NEXT-02-C | 2026-12-24 | [Slow reaching recording](2026-12-24-temporal-slow.md) | 299 frames; first hybrid rejections; matched availability comparison | Exploratory measured |
| NEXT-02-D | 2026-12-24 | [Rapid reaching recording](2026-12-24-temporal-rapid.md) | 298 frames; high-speed displacement and out-of-bounds outputs | Exploratory measured |
| NEXT-02-E | 2026-12-24 | [Direction reversal recording](2026-12-24-temporal-reverse.md) | 299 frames; strong gating and reduced availability | Exploratory measured |
| NEXT-02-F | 2026-12-24 | [Camera-edge recording](2026-12-24-temporal-edge.md) | 300 frames; full availability and no large steps | Exploratory measured |
| NEXT-02-G | 2026-12-24 | [Hands crossing face recording](2026-12-24-temporal-face.md) | 300 frames; one predicted replacement, acquisition-only missing | Exploratory measured |
| NEXT-02-H | 2026-12-24 | [Arms crossing recording](2026-12-24-temporal-cross.md) | 300 frames; asymmetric dropouts and partial recovery | Exploratory measured |
| NEXT-02-I | 2026-12-24 | [Reentry recording](2026-12-24-temporal-reentry.md) | 296 frames; prediction and remaining gaps | Exploratory measured |
| NEXT-02-J | 2026-12-24 onward | [Virtual hand anchor ablation](../protocols/virtual-hand-anchors.md) | Eight matched anchor configurations; experimental game integration | Implemented; initial game pilot below; annotated ablation pending |
| NEXT-02-J1 | 2026-12-24 | [Projected hand live game pilot](2026-12-24-projected-hand-game.md) | 422 active hand rows, 293 common steps; negative preliminary result | Exploratory measured |
| NEXT-02-J2 | 2026-12-24 | [Three anchor runtime repeats](2026-12-24-anchor-runtime-repeats.md) | 89 active telemetry windows, three modes; no spatial reference | Exploratory measured |
| NEXT-03-S1 | 2026-12-24 | [Matched spatial estimation](../protocols/spatial-estimation.md) | Pose wrist controls, full-frame and cropped hand model, annotations | Implemented; live data pending |
| NEXT-03-S1-A | 2026-12-24 | [Stationary spatial pilot](2026-12-24-spatial-stationary.md) | 100 matched source frames; hand association and ROI tradeoffs | Exploratory measured |
| NEXT-03-S1-L | 2026-12-24 | [Matched preprocessing ablation](../protocols/spatial-estimation.md) | Raw, gamma, contrast, combined; same capture/labels | Implemented; live data pending |
| NEXT-03-L1 | 2026-12-24 | [Live gamma gameplay pilot](2026-12-24-gamma-game.md) | 60 active gamma windows; user perceived improvement, lower reported availability/throughput | Exploratory measured |
| NEXT-03-S1-L-A | 2026-12-24 | [Rapid reaching matched lighting](2026-12-24-spatial-rapid-lighting.md) | 100 matched 720p frames, four preprocessing modes, no labels | Exploratory measured |
| NEXT-03-L2 | 2026-12-24 | [Adaptive gamma trial](../protocols/spatial-estimation.md) | Conditional low-light enhancement and throughput/coverage guard | Implemented; live measurement pending |
| NEXT-03-S2 | 2026-12-24 | [Adaptive hand refinement](../protocols/adaptive-refinement.md) | Pose-only, continuous, fixed 5/10 Hz, causal adaptive schedule | Implemented; live capture pending |
| NEXT-03-S1-B | 2026-12-24 | [Face/out-of-frame spatial pilot](2026-12-24-spatial-face.md) | 100 source frames, body and hand measurements, no visibility labels | Exploratory measured |
| NEXT-03-S2-A | 2026-12-24 | [Rapid adaptive refinement baseline](2026-12-24-refinement-rapid.md) | 150 source frames; 53 vs 300 calls; no reference labels | Exploratory measured |
| NEXT-03-CAM1 | 2026-12-24 | [External webcam gameplay observation](2026-12-24-camera-game.md) | Two 30-window runs, 640×360; self-reported camera identity; no reference labels | Exploratory measured |
| NEXT-03-CAM2 | 2026-12-24 | [Live 360p/1080p resolution pilot](2026-12-24-camera-resolution-game.md) | Two 30-window sessions; resolution verified, same-camera assumption unconfirmed | Exploratory measured |
| NEXT-03-CAM3 | 2026-12-25 | [480p Classic](2026-12-25-lower-resolution.md) | 30 active windows | Exploratory measured |
| NEXT-03-S1-C | 2026-12-25 | [360p rotation](2026-12-25-lower-resolution.md) | 100 frames | Exploratory measured |
| NEXT-03-CAM4 | 2026-12-25 | [360p gameplay repeat](2026-12-25-capture-roi.md) | 30 active windows; 295 skips | Exploratory measured |
| NEXT-03-CAPROI | 2026-12-25 | [Capture / ROI comparison](2026-12-25-capture-roi.md) | B–E matched images, IMAGE mode | Implemented, live data pending |
| NEXT-03-CAPROI-A | 2026-12-25 | [Matched capture / ROI: built-in 360p](2026-12-25-capture-roi-built-in.md) | 150 frames, four policies, no reference labels | Exploratory measured |
| NEXT-03-CAPROI-B | 2026-12-25 | [Matched capture / ROI: EMEET 1080p](2026-12-25-capture-roi-emeet.md) | 148 matched frames, actual external 1080p, no reference labels | Exploratory measured |
| NEXT-03-PIPE | 2026-12-25 | [Browser input pipeline and wrist labels](../protocols/input-pipeline.md) | Five matched input paths, ACK probes, reversed order | Implemented, measurements pending |
| NEXT-03-PIPE-A | 2026-12-25 | [Input pipeline forward, EMEET 640×480](2026-12-25-input-pipeline-forward.md) | 148 matched images; all five same dimensions; forward only | Exploratory measured |
| NEXT-03 | TBD | Live game contact evaluation | False and missed hits, reaction-time reference, latency | Planned |
| NEXT-04 | TBD | [Hardware-aware reference, constraint and recovery](../protocols/hardware-aware-evaluation.md) | Favorable raw reference, isolated constraints, fixed and adaptive recovery, then combined and cross-device tests | Proposed |
| NEXT-04-MATH-A | 2026-12-25 | [MathReact worker baseline](2026-12-25-mathreact-baseline.md) | 1,798 accepted, 504 busy skips, 78 active windows, no reference labels | Exploratory measured |
| NEXT-04-MATH-B1 | 2026-12-25 | [MathReact main GPU 1080p pilot](2026-12-25-mathreact-main-1080p.md) | 1,517 accepted, 399 rate-limited, resolution/backend both changed | Exploratory measured |
| NEXT-04-MATH-B2 | 2026-12-25 | [MathReact main GPU 360p pilot](2026-12-25-mathreact-main-360p.md) | 1,429 accepted, 460 rate-limited; matched capture resolution against A | Exploratory measured |
| NEXT-04-MATH-B3 | 2026-12-25 | [MathReact worker GPU 1080p pilot and four-cell comparison](2026-12-25-mathreact-worker-1080p.md) | 1,802 accepted, 199 busy skips, 30 FPS rendering anomaly | Exploratory measured |
| NEXT-04-MATH-B3R | 2026-12-25 | [MathReact Worker 1080p repeat](2026-12-25-mathreact-worker-1080p-repeat.md) | 1,153 accepted, 1,175 busy skips; 60 FPS rendering restored, sustained latency increase | Exploratory measured |
| NEXT-04-MATH-B3U | 2026-12-25 | [MathReact Worker 1080p unlimited](2026-12-25-mathreact-worker-1080p-unlimited.md) | 1,221 accepted, 990 busy skips, zero cap skips; actual configuration differs from planned main 360p | Exploratory measured |
| NEXT-04-MATH-B2U | 2026-12-25 | [MathReact Main 360p unlimited scheduling](2026-12-25-mathreact-main-360p-unlimited.md) | 1,771/1,771 observed accepted, 29.5 FPS, occasional render gaps | Exploratory measured |
| NEXT-05-CAM-A | 2026-12-25 | [External vs built-in 720p profile](2026-12-25-camera-profile-720p-first.md) | Two 10-second camera-only runs, CSV only; scene-dependent image proxies | Exploratory measured |
| NEXT-05-CAM-IPAD | 2026-12-25 | [iPad camera and scheduler replay](2026-12-25-ipad-camera.md) | 300 callbacks with constant mediaTime, game retest pending | Exploratory measured |

## Source-to-experiment mapping

| ID | Private source filename | Implementation provenance |
|---|---|---|
| PILOT-01 | camera-baselines (2).csv; camera-baselines (3).csv | CVModelLab camera lab; exact initial commit not recorded |
| PILOT-02A | tracking-replay.csv | CVModelLab replay/MediaPipe 0.10.21; corrected asset URL in 5ae570a |
| PILOT-02B | tracking-replay (1).csv | Same replay |
| PILOT-03A | inference-scheduling-lite.csv | CVModelLab 8ec59d7 scheduling |
| PILOT-03B | inference-scheduling-lite (1).csv | Same scheduling |
| PILOT-03C | inference-scheduling-full.csv | Same scheduling |
| PILOT-04 | execution-benchmark.csv | CVModelLab 20c9382 execution; MediaPipe 0.10.36-rc.20260613 |
| PILOT-05A | reach-performance-2026-12-24T18-19-28-276Z.csv | ReactionTimeCV 108878d GPU worker |
| PILOT-05B | reach-performance-2026-12-24T18-25-40-198Z.csv | ReactionTimeCV 77cc6df anchor comparison |
| PILOT-05C | reach-performance-2026-12-24T18-34-57-437Z.csv | Same anchor comparison |
| PILOT-06 | reach-anchor-trace-2026-12-24T18-36-11-926Z.csv | Same anchor comparison; exact synchronization with other CSVs beyond observed gameplay scope not assumed |
| NEXT-02-A | temporal-stationary-2026-12-24T19-16-00.013Z.csv | CVModelLab temporal prototype; exact parameter/configuration JSON absent |
| NEXT-02-B | temporal-rotation-2026-12-24T19-20-05.399Z (1).csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-C | temporal-slow-2026-12-24T19-28-45.606Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-D | temporal-rapid-2026-12-24T19-31-21.294Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-E | temporal-reverse-2026-12-24T19-39-38.318Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-F | temporal-edge-2026-12-24T20-01-08.706Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-G | temporal-face-2026-12-24T20-10-28.849Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-H | temporal-cross-2026-12-24T20-13-50.311Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-I | temporal-reentry-2026-12-24T20-15-06.687Z.csv | Same temporal benchmark; exact parameter/configuration JSON absent |
| NEXT-02-J1 | reach-anchor-trace-2026-12-24T20-47-37-441Z.csv; reach-performance-2026-12-24T20-47-35-786Z.csv | ReactionTimeCV e2df854; selected projectedEuro, eight matched candidates |
| NEXT-02-J2 | reach-performance-2026-12-24T21-19-25-008Z.csv; reach-performance-2026-12-24T21-20-37-678Z.csv; reach-performance-2026-12-24T21-21-52-346Z.csv | ReactionTimeCV e2df854 associated; exact loaded commit not in export |
| NEXT-03-CAM1 | reach-performance-2026-12-24T22-41-42-429Z.csv; comparison PILOT-05A | ReactionTimeCV 65d96f7 associated; camera identity user-reported, served revision not exported |
| NEXT-03-CAM2 | reach-performance-2026-12-24T22-55-15-361Z.csv; comparison NEXT-03-CAM1 | ReactionTimeCV 65d96f7 associated; latest camera identity not independently confirmed |
| NEXT-03-CAM3 | reach-performance-2026-12-25T09-52-59-874Z.csv | ReactionTimeCV, served revision unknown |
| NEXT-03-S1-C | spatial-rotation-raw-2026-12-25T09-51-47.506Z.csv | CVModelLab spatial, served revision unknown |

| NEXT-03-CAM4 | reach-performance-2026-12-25T16-58-18-246Z.csv | Served revision not exported; camera identity unconfirmed |

| NEXT-03-CAPROI-A | capture-roi-rapid-comparison-2026-12-25T17-05-29.251Z.csv | CVModelLab 8e9e503 associated; actual FaceTime HD 640×360 |

| NEXT-03-CAPROI-B | capture-roi-rapid-comparison-2026-12-25T17-09-14.860Z.csv | CVModelLab fbca6b4 associated; EMEET 1080p requested/delivered |

| NEXT-03-PIPE-A | input-pipeline-rapid-forward-2026-12-25T17-18-04.347Z.csv | CVModelLab 5d2ca8f associated; EMEET 1080p requested, 640×480 delivered |

Other implemented tools without validated pilot data: CVModelLab LiteRT runtime benchmark (4d81c8e); CVTrainingStudio export workflow (09f9ffc); CVModelLab hardware profile and sustained replay (e9e4d79). These remain pending experiments, not reported performance claims.

## Update procedure

1. Save the original export as an immutable, private checkpoint. Retain the basename and SHA-256 in the inventory for reproducibility; never overwrite previous source bytes.
2. Add a dated entry to the experiment notebook. Record failed or unsupported configurations. Include actual device/model/browser, code version, settings, source clip/phase, repetitions and metric definitions.
3. Add verified aggregate output and update the analysis script if new metrics are calculated. Keep actual observations distinct from hypothesized causes.
4. Record decisions and what will falsify or revisit them in [decision log](../DECISIONS.md).
5. Update the manuscript outline only when findings justify it; do not retroactively characterize exploratory tuning as confirmatory.
6. Release only appropriate aggregate data and approved artifacts publicly.

2026-12-24: [Temporal tracking prototype](https://github.com/aaron-ragsdale/CVModelLab/commit/0c50e8cea026a54c665a0b3f8a520a1cfe83d70b) implemented. Five synthetic algorithm tests and JavaScript syntax checks passed. At implementation time no live webcam or held-out results had been collected; subsequent exploratory live runs are listed above. LiteRT runtime experiments remain a separate planned comparison; no measured model-conversion/runtime results added.
