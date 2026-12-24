# NEXT-03-L1 | Live gamma gameplay pilot (2026-12-24)

Developer reported that enabling low-light enhancement seemed to work. After previously reporting improved simulated-hand interaction with better physical lighting, this run enables existing ReactionTimeCV gamma 0.65 option. The software applies RGB gamma in worker before pose model; apparent model call time is not end-to-end latency. Compare with earlier projectedEuro raw run, **different rounds, not matched frames**.

| Metric | Earlier raw | Gamma enabled |
|---|---:|---:|
| Active telemetry windows | 29 | 60 |
| Median reported input luma | 111 | 114 |
| Camera FPS | 30 | 30 |
| Pose FPS | 29.0 | 17.4 |
| Render callback FPS | 60 | 30 |
| Median inference ms | 27.40 | 12.775 |
| Median preprocessing window p95 ms | 0 | 21.6 |
| Median frame age window p95 ms | 31.3 | 39.4 |
| Mean window two eligible hands fraction | 96.51% | 32.45% |
| Observed / accepted / skipped | 878 / 839 / 39 | 1830 / 1132 / 698 |
| Stale results | 0 | 0 |

Both report smooth, worker/GPU requested, 640×360, classic, projectedEuro extension 0.35 and pinned SDK 0.10.36-rc.20260613. Active elapsed windows not necessarily contiguous; gamma export contains 60 active windows across elapsed 39.704–110.103 s. Reported both_hands_fraction is selected eligible two-hand availability per window, not detector accuracy or hit rate. Gamma input luma is raw scene statistic, not transformed brightness. No anchor traces, manual labels, game scores, exact browser/hardware state or matched frame data. The user's perceived improvement may coexist with poorer measured availability and slower scheduling; cannot infer causal gamma effect, tracking accuracy, user performance, or why callbacks dropped to 30. Do not default-enable until validated. Test matched gamma/contrast and raw using CVModelLab; separately consider faster preprocessing when confirmed useful. Ask which hand/motion felt more reliable; record controlled off/on repeats at fixed lighting. Preserve user report as subjective evidence.

Private source hashes:
- reach-performance-2026-12-24T21-21-52-346Z.csv SHA-256 398a117008902a86c23ac83763730c0eced5d8cde094246b61528a652b00561e
- reach-performance-2026-12-24T22-08-55-455Z.csv SHA-256 87b844985781ce0bb839a92549ca436b12510e69f23beec177d2ecdfcbca76cc

Reproduce `python analysis/summarize_gamma_game.py RAW.csv GAMMA.csv` ([JSON summary](../results/gamma-game-pilot.json)).
