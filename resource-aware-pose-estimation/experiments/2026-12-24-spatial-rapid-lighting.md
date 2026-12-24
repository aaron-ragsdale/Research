# NEXT-03-S1-L-A | Matched rapid-reach lighting comparison (2026-12-24)

First completed four-mode spatial preprocessing experiment implemented CVModelLab 45dec53. Private source spatial-rapid-lighting-comparison-2026-12-24T22-10-30.675Z.csv; SHA-256 d0efe909304f3115310800cd95636e1d80c01d29272bc3209121871672f2d46f. 100 matched source frames per condition, 1280×720, 9.896 s, nominal 10 Hz, Lite, GPU requested worker, ROI 2.1, pose VIDEO and hands IMAGE. Raw luma identical frame-for-frame across all four. No reference labels. Processing order raw→gamma→contrast→gammaContrast, independent model sessions, offline times including cold/diagnostic overhead. Lighting physical setup not exported.

| Condition | Pose wrist valid / 200 | Full hand wrist valid / 200 | ROI hand wrist valid / 200 | Full detector candidates | ROI detector candidates | Median preprocessing ms | P95 preprocessing ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| raw | 200 | 94 | 113 | 94 | 113 | 26.75 | 54.53 |
| gamma | 200 | 96 | 116 | 96 | 117 | 149.30 | 157.32 |
| contrast | 200 | 91 | 88 | 91 | 88 | 169.70 | 199.83 |
| gammaContrast | 200 | 86 | 92 | 86 | 92 | 98.50 | 107.03 |

Full hand model detected two on 16 raw, 19 gamma, 14 contrast, 12 combined frames. ROI two on 28 raw, 33 gamma, 18 contrast, 19 combined frames. Full detector candidate and assigned counts identical; ROI gamma has 117 candidates vs 116 assigned. Unlike stationary test, hand candidate detection scarcity is the dominant availability issue here. Pose wrist coordinates available throughout, not proof of precision.

| Mode | Median output luma | Median dark pixel fraction (<16) | Median bright pixel fraction (>=240) | Median p02–p98 |
|---|---:|---:|---:|---:|
| raw | 107.58 | 0.018% | 0.461% | 25–209 |
| gamma | 141.10 | 0.000% | 0.614% | 56–224 |
| contrast | 114.19 | 10.717% | 6.259% | 1–252 |
| gammaContrast | 128.85 | 8.058% | 7.298% | 3–253 |

Near-extreme pixels rise substantially after global contrast, not after gamma alone. Does not establish that pixel clipping specifically caused failures. Compare less aggressive contrast, gamma 0.8 and local enhancement only if justified. On common valid consecutive steps across mode per endpoint (dt 1–250 ms), displacement p95:

| Method | Common pairs | Raw | Gamma | Contrast | Gamma+contrast |
|---|---:|---:|---:|---:|---:|
| poseWrist | 198 | 130.34 | 135.73 | 132.49 | 131.60 |
| wristEuro | 198 | 120.99 | 120.47 | 126.47 | 125.39 |
| wristKalman | 198 | 128.73 | 125.64 | 131.01 | 129.26 |
| fullWrist | 46 | 35.44 | 35.67 | 31.45 | 44.17 |
| roiWrist | 53 | 35.13 | 30.93 | 41.62 | 47.60 |
| fullPalm | 46 | 35.96 | 35.25 | 33.82 | 35.47 |
| roiPalm | 53 | 36.98 | 36.74 | 37.24 | 45.75 |

Step p95 includes intentional rapid movement; lower displacement is not necessarily better. Common ROI wrist 53 pairs (raw 35.13 px, gamma 30.93); full wrist 46 pairs (35.44 vs 35.67). Gamma net +2/200 full and +3/200 cropped attributed observations; insufficient to establish robust accuracy. Global contrast decreased availability, combined decreased further vs raw for full. No reference errors reported.

## Performance and next experiment

Median pose calls raw/gamma/contrast/combined 19.20/30.75/29.20/16.20 ms; full hand 22.85/26.70/25.70/19.90; two ROI calls 35.30/33.50/33.90/28.25. Median pose + preprocessing (per-frame sum) 46.45/180.10/199.20/114.80 ms. Raw preprocess includes full source readback for diagnostics, not production baseline. Timing variations from fixed mode order and model warmup/JIT/load prevent fair ranking of implementations. Pixel loops, histogram scans, canvas readback/writeback plausibly expensive; profile components and compare shader/LUT implementation with low-resolution diagnostics before live integration, keep gamma optional. Matched tests under lower light, fixed illumination, with independent wrist/palm labels and more repetitions. No SDK promotion or raw image publication.

Reproduce with `python analysis/summarize_spatial_lighting.py CSV`. [JSON aggregate](../results/spatial-rapid-lighting.json).
