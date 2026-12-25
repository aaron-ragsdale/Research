# iPad execution replay, 2026-12-25

Chrome iPad, video callback clock. Camera 1280×720, retained 640×360, clip-1798227573508 (119 frames, 3968 ms), 8 loops per configuration, Pose Lite. All four completed. All CSV fields match JSON.

| Requested path | Processed / 952 | Median / p95 inference ms | p95 replay age ms | p95 render gap ms |
|---|---:|---:|---:|---:|
| Main CPU | 952 | 21 / 22 | 35 | 23 |
| Main GPU | 952 | 19 / 23 | 38 | 24 |
| Worker CPU | 952 | 21 / 21 | 33 | 17 |
| Worker GPU | 942 | 18 / 23 | 38 | 17 |

Worker GPU skipped indices 424–432 and 446 (1-based) and logged render gaps of 85 and 317 ms. Other runs had no gaps over 50 ms. Wrist visibility 100% on processed samples, no independent accuracy labels. Worker CPU is a provisional baseline. One fixed order, repeated clip, delegate requested only. No causal attribution. Next repeat with Full and counterbalance order in follow-ups.

Sources execution-benchmark.json and execution-benchmark(1).csv.
