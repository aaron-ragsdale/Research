# NEXT-03-S1-B | Face / out-of-frame spatial pilot (2026-12-24)

Private source spatial-face-raw-2026-12-24T22-24-08.082Z.csv; SHA-256 07c0d3562f45d68a391875b87219f27ca217a59f933279fa3dd679e3c4c2b9f1. CVModelLab spatial lighting version 45dec53 or later navigation-only update; task face, user reports hands left frame at times. Raw preprocess, 1280×720, 100 source frames at nominal 10 Hz, 9.896 seconds, Lite/GPU requested, ROI 2.1. No manual reference labels, no annotated in-frame visibility intervals. This is not Test F; continuous spatial comparison.

| Method | Valid / 200 | Left / 100 | Right / 100 |
|---|---:|---:|---:|
| poseWrist | 150 | 78 | 72 |
| wristEuro | 150 | 78 | 72 |
| wristKalman | 150 | 78 | 72 |
| fullWrist | 33 | 14 | 19 |
| roiWrist | 29 | 10 | 19 |
| fullPalm | 33 | 14 | 19 |
| roiPalm | 29 | 10 | 19 |

Pose: both available 71 frames, one 8, neither 21. Longest left missing run frames 20–37 (18 samples, 1.799 s until next available); right 17–36 (20 samples, 1.999 s until next available). These spans are not reacquisition latency measured from true hand reentry because visibility timing is unknown. One Euro and Kalman withheld on missing inputs, same availability. Full hand detector 42 raw candidates across 100 frames; 33 associated. Crop 38 candidates across 150 calls, 29 attributed. Full detector returned no candidates during 21 frames when both pose wrists were absent. Association requires pose wrist, so no independent rescue is supported by this implementation. True out-of-frame absences are expected, not errors; user observation means denominators include genuine absence. No independent spatial ground truth. Only 5 common steps across all wrist methods; no robust ranking. Pose-only 139 common steps raw p95 176.76, Euro 159.43, Kalman 166.18 px, including genuine motion.

Offline median pose 18.55 ms, full hand 16.95 ms, ROI 26.40 ms overall; per ROI-call count: zero 0 ms (21 frames), one 14.35 (8), two 31.50 (71). Actual 150 ROI calls. No live throughput inference. Raw median preproc diagnostic readback 19.75 ms. Next: Test F on same motion types; video/camera visibility labels to distinguish visible, occluded, truly outside image; validate independent hand reacquisition only when visible and do not invent absent positions. Keep no-scoring safeguards for unobserved hands. No implementation change.
