# iPad Heavy replay, 2026-12-25

Runs 9–12 of execution-benchmark (2).json and execution-benchmark (2).csv. All 12 summaries match. Runs 1–8 carried forward. Same clip-1798227970146 as [Full](2026-12-25-ipad-execution-full.md), 960 scheduled frames per configuration. [Lite](2026-12-25-ipad-execution-lite.md) used a separate clip.

| Requested path | Processed | Hz | Median / p95 inference ms | p95 replay age ms | Render callbacks/s | Gaps >50 ms |
|---|---:|---:|---:|---:|---:|---:|
| Main CPU |323|10.09|98 / 98|129|10.06|323|
| Main GPU |958|29.92|32 / 32|59|30.17|1|
| Worker CPU |240|7.50|119 / 119|123|59.96|0|
| Worker GPU |941|29.39|32 / 33|63|59.98|0|

Worker GPU preserved render cadence but p95 age rose from 40 to 63 ms versus Full, with 19 additional skips. Prefer Full for interactive validation pending independent spatial labels. Wrist visibility 100% on processed frames only. Single fixed-order replay per mode, requested delegates, no physical latency measurement. Rerun Lite on this clip.
