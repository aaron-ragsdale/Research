# iPad matched replay, 2026-12-25

All 16 summaries matched across execution-benchmark (3).json and execution-benchmark (3).csv. Use runs 5–16 only for clip-1798227970146, 120 frames at 640×360 repeated eight times per path. Runs 1–4 used another clip. Only 13–16 are new.

| Run | Model | Requested path | Skips / 960 | Median / p95 inference ms | p95 result age ms | Render Hz | p95 gap ms |
|---|---|---|---:|---:|---:|---:|---:|
|5|Full|Main CPU|0|27 / 30|39|39.91|32|
|6|Full|Main GPU|0|20 / 24|30|59.77|25|
|7|Full|Worker CPU|319|37 / 38|68|59.98|17|
|8|Full|Worker GPU|0|19 / 25|40|59.97|17|
|9|Heavy|Main CPU|637|98 / 98|129|10.06|100|
|10|Heavy|Main GPU|2|32 / 32|59|30.17|34|
|11|Heavy|Worker CPU|720|119 / 119|123|59.96|17|
|12|Heavy|Worker GPU|19|32 / 33|63|59.98|17|
|13|Lite|Main CPU|0|21 / 21|31|59.92|23|
|14|Lite|Main GPU|0|18 / 22|24|59.94|24|
|15|Lite|Worker CPU|0|21 / 21|32|59.98|17|
|16|Lite|Worker GPU|0|17 / 23|36|59.98|17|

Earlier Lite worker GPU stall did not recur (maximum gap 18 ms). Prioritize comparing main and worker GPU requests in live play. Worker isolation improved callback regularity but increased p95 result age for Lite and Full. Age starts at scheduled replay time. One fixed-order run per condition, no verification of physical GPU use or wrist accuracy. Next compare stationary jitter and annotated crossing errors on identical footage.
