# NEXT-03-S1-A | First stationary spatial capture (2026-12-24)

Private source spatial-stationary-2026-12-24T21-57-37.770Z.csv; SHA-256 d6f66a8c9efc1d5092136ab26420d3a579bfa90f7e5d2f9e14851b6ccf90cbd1. CVModelLab 846b752 spatial v1; Lite, GPU requested, actual source 640×480 (not 720p), 100 frames/9.896 s, nominal sampled 10 Hz, ROI 2.1×. No manual reference labels, no JSON candidates or lighting metadata. One developer clip.

| Method | Valid / 200 | Common step p95 px | Common steps |
|---|---:|---:|---:|
| poseWrist | 200 | 19.68 | 131 |
| wristEuro | 200 | 12.13 | 131 |
| wristKalman | 200 | 16.96 | 131 |
| fullWrist | 167 | 7.39 | 131 |
| roiWrist | 175 | 14.41 | 131 |
| fullPalm | 167 | 7.12 | 131 |
| roiPalm | 175 | 9.16 | 131 |

Matched within wrist and palm endpoint groups; 131 pairs in each for this run. Displacement includes true movement. Full detector returned two candidates in all 100 frames but anatomical association retained 167/200 (left 67/right 100); ROI returned 2 candidates on 83 frames, 1 on 16, none on 1, associated 175/200 (left 78/right 97). Full-hand wrist minus body-pose wrist median distances left 85.85 (67 pairs) and right 68.24 (100); full palm vs pose wrist 14.43 and 27.28 px. The association gate is 12% of diagonal = 96 px. Some left candidates may lie beyond current gate; CSV lacks unassigned candidate coordinates, so cannot verify specific rejection causes. 24 assigned full left wrist points fell outside its pose-based crop; right 0. No ground truth: the models may use different effective anatomical points or one may drift. Full ROI palm disagreement median 4.13 left and 2.78 right on common valid points.

Median offline pose call 10.75 ms (p95 12.42), full hand 23.20 (26.80), two ROI calls 33.75 (38.01). First pose/full 476.3/414.3 ms; initialization/cold effects included. Two ROI calls on all frames. ROI not computationally cheaper here, and full-hand output smoother on matched points. Timing is not live latency/FPS. Revisit independent side association, padded ROI, visible labels and controlled lighting. No game changes.

Reproduce: `python analysis/summarize_spatial_stationary.py CSV`.
