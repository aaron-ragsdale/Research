# Resource-Aware Computer Vision for Real-Time Athletic Interaction on Commodity Devices

**Working title** · Exploratory pilot research · Started December 2026

## Research question

How can resource-aware execution, temporal tracking, and uncertainty handling support accurate, responsive, locally processed athletic motion interaction on heterogeneous, resource-constrained devices?

A related learning-sciences question is how accessible, reliable motion sensing can support movement-based learning and formative performance assessment. The pilot currently evaluates engineering behavior, not learning outcomes or pedagogical effectiveness.

## Research directions

- **Execution:** CPU vs. GPU delegates, main thread vs. worker, browser and device capabilities, inference latency and rendering responsiveness.
- **Scheduling:** full rate, fixed rate, temporal prediction, patch tracking, adaptive inference, resource budgets.
- **Spatial tracking:** anatomical anchor choices, occlusion, frame boundaries, reacquisition, temporal consistency, and uncertainty-aware hybrid methods.
- **Interaction:** verified-event scoring, false hits, missed hits, reaction-time measurement error, and sustained gameplay.
- **Access and deployment:** evaluate on heterogeneous consumer hardware, including lower-resource devices; protect local data and quantify resource trade-offs.

## Research artifacts

- [Experiment registry](experiments/INDEX.md)
- [Research decision log](DECISIONS.md)
- [Pilot experiment notebook (2026-12-24)](experiments/2026-12-24-pilot.md)
- [Machine-readable results](results/pilot-summary.json)
- [Nine-task temporal pilot synthesis](experiments/2026-12-24-temporal-summary.md), [aggregate JSON](results/temporal-summary.json), and [analysis script](analysis/summarize_temporal.py)
- [Reproducible analysis script](analysis/summarize_pilot.py)
- [Data inventory and privacy](data/README.md)
- [Hardware-aware reference, constraint and recovery protocol](protocols/hardware-aware-evaluation.md)
- [Temporal tracking benchmark protocol](protocols/temporal-tracking.md)
- [Virtual hand anchor and game integration protocol](protocols/virtual-hand-anchors.md)
- [LaTeX working manuscript](manuscript/main.tex) and [build instructions](manuscript/README.md)
- [Manuscript outline](manuscript/outline.md)
- [Experiment log template](experiments/TEMPLATE.md)

## Implementation

CVModelLab is the controlled testbed; ReactionTimeCV is the live reference application. The OpenSportSense SDK will incorporate validated choices after repeated testing. The current findings are single-device exploratory observations, not a finished paper or evidence of generalizable accuracy.
