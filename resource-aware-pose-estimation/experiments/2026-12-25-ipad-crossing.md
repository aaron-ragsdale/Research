# iPad repeat, Dec 25

Player reported jumps during hand proximity and cross-body motion. Both this and the [previous run](2026-12-25-ipad-reach.md) logged 640×360 CPU worker fingers. No resolution comparison. Filtered each CSV independently to playing=true. Mean pose 28.77 FPS, rendering 59.94 FPS, 37 skips, zero stale. Both eligible 833/860 paired samples.

At 14.908 to 14.942 s relative to first playing anchor, left (382,208) to (173,141), right (191,130) to (306,186), rounded finger image coordinates. Left jumped another 206 px at 15.108–15.142 s. Both eligible throughout these transitions. Possible identity confusion, no video labels. Exploratory proximity check: of 18 paired finger observations under 96 px apart with a following sample, 3 followed by loss of scoring eligibility for one or both hands vs 4/814 otherwise. Repeated frames correlated, threshold post hoc. Next test controlled crossings vs separated reaches with independent labels. Test temporal assignment with elbow continuity offline before enabling scoring changes.

Sources reach-performance-2026-12-25T19-12-32-963Z.csv and reach-anchor-trace-2026-12-25T19-12-40-579Z.csv.
