# MathReact Main GPU 360p unlimited (NEXT-04-MATH-B2U)

2026-12-25 18:28:50 UTC, associated with MathReact 58140f4; MediaPipe 0.10.36-rc.20260613. Intended scheduler comparison to [B2 main 360p capped](2026-12-25-mathreact-main-360p.md).

## Source inventory (private originals; aggregate only released)

| Basename | SHA-256 |
|---|---|
| mathreact-performance-2026-12-25T18-28-50-868Z.json | a8895e34a3e44c110a97a6fe9f454298ba7e970d8f974ed9cf2ed80325702c6b |
| mathreact-results (8).csv | 9b5656c5bdf17ef91d6bda763a6ac73fa6ebcad7cd02b3068678be1c258fa031 |

No truncation. Same reported Chrome/Intel Mac hardware and EMEET C960, requested and delivered 640×360 at 30 FPS; Pose Lite, Main/GPU, inference limit 0 (Unlimited), raw, centroid, both hands, one player, gamma off, background 30%. All 60 gameplay rendering windows main/GPU, no fallback. Accepted-event luma p50 80 (p5–p95 77–82) vs capped B2 p50 88 (81–90): lighting differs; task movements/system state not controlled. Nominal game mode/duration not explicitly exported.

## Gameplay phase

| Metric | B2 capped 30 FPS | B2U Unlimited |
|---|---:|---:|
| Event timestamp span (s) | 63.9823 | 59.999 |
| Observed opportunities | 1889 | 1771 |
| Submitted / accepted | 1429/1429 | 1771/1771 |
| Rate-limited skips | 460 (24.35%) | 0 |
| Busy skips | 0 | 0 |
| Gameplay stale/errors | 0/0 | 0/0 |
| Accepted per elapsed second | 22.334 | 29.517 |
| Two hands eligible per accepted cursor | 1429/1429 | 1771/1771 |
| Median window render FPS | 59.994 | 59.990 |
| Mean window render FPS | 59.815 | 59.373 |
| Median window render gap p95 (ms) | 17.4 | 17.4 |
| Median camera draw mean (ms) | .170 | .154 |
| Correct / CSV outcomes | 24/26 | 23/26 |

B2U 26 game contacts (23 correct, 3 wrong), 100% ready and two-hand eligible on accepted results; math choices not CV accuracy. One countdown stale excluded. All observed opportunities accepted, not a claim about unobserved sensor frames.

| Accepted timing (ms) | B2 p50/p95 | B2U p50/p95/p99 |
|---|---:|---:|
| Model call | 20.6/24.16 | 18.3/23.1/26.96 |
| Callback-result age | 21.5/25.26 | 20.0/27.15/34.59 |
| Detector prep | 0/0 | 0/0/0 |
| Intermittent light probe | 0/4.38 | 0/3.95/8.23 |

No worker bitmap/RPC stages apply. Linear percentiles, overlapping timings; no kernel/exposure measurement. B2U 1/1771 calls and 24/1771 ages exceeded 33.33 ms. Chronological thirds p50 18.5/18.15/18.2, p95 23.4/22.155/24.0 (591/590/590).

Equal first 60 seconds: capped 1343 vs unlimited 1771 accepted (22.38 vs 29.52/s, +31.9%). Capped model p50/p95 20.5/24.1, age 21.4/25.2; unlimited 18.3/23.1 and 20.0/27.15 ms. Both 60 render windows. Capped min/mean render FPS 58.982/59.868 vs unlimited 55.113/59.373; max window p95 render gap 17.7 vs 33.3 ms, windows with p95 gap >20 ms 0/60 vs 5/60. Actual accepted/observed opportunities improved to 100%. Despite faster median age, tail result age and render gap increased. Single nonrandomized run per condition, differing luma and movements; repeat before inferring a causal performance or spatial-accuracy benefit.

## Interpretation and next

The cap rejected camera opportunities in B2 even with no busy skips; removing cap recovered processing of all observed opportunities in B2U. This is actionable scheduler evidence, not a universal policy. Throughput 32.2% higher based on full gameplay spans, while occasional rendering delays suggest tradeoff. Investigate source-timestamp-aligned deadline scheduling rather than a rigid minimum interval relative to previous submission (current 30 cap), preserving one-in-flight and no backlog. Test rendering overhead next: keep B2U configuration fixed, choose Hidden camera view, compare actual render gaps, accepted rate, stage timing and cursor eligibility. Then repeat background/hidden and cap/unlimited in alternating order, independent spatial/contact labeling and sustained runs on additional devices. No SDK default changes yet. Raw data remain private.
