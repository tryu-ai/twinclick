# TwinClick / protocol 02

Second sample specified after seeing the first four screens (English 48/48 under either cue, Chinese 33/48 with English cues and 35/48 with Chinese cues). This is a targeted follow-up, not independent validation by other researchers.

**Question for product teams.** Can the developer keep a fully Chinese task prompt yet reduce first-click failures with a small UI change? Compare the same four new layouts and 48 new target positions under the following conditions.

| Key | Screen | Cue |
|---|---|---|
| zh | Standard 17 px Chinese controls | Exact Chinese label, Chinese cue |
| large | Same boxes, 23 px Chinese control labels | Same as zh |
| dual | Same boxes with 17 px Chinese plus a 13 px English subtitle | Same as zh |
| hint | Standard screen, unchanged | Chinese target name with an English gloss in parentheses in the cue |
| en | English controls and English page copy | Chinese cue quoting the visible English label |

Primary contrast dual vs zh. Secondary comparisons large and hint vs zh, and en vs zh for replication. Full two-way paired wins / losses, four-layout breakdown and all miss reasons. If dual gains at least 5 hits across 48 targets without a net loss on any layout, treat bilingual labeling as worth another site test. If not, report the negative without optimizing on the same cases. The threshold is a project heuristic. Include 240 real model runs. Keep the same artificial timing, 1366 × 768 viewport, fixed click geometry, clean session per target, model and first-click rules as protocol 01. The four newly written office, learning, logistics and travel interfaces are local examples. This does not estimate usability for humans, website conversion or aggregate accuracy in a language.
