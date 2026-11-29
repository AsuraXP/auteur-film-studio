# Continuity Ledger — lock BEFORE coding scenes

One row per location (plus per-scene overrides). Gate 4 defects are traced back here.

| # | Location | Set module (`scenes/sets/*.js`) | Light vector `rim.dir` (world) | Screen sides (A / B) | Prop socket owner | `V(landscape, vertical)` notes |
|---|---|---|---|---|---|---|
| 1 | | | `[x, y]` = | A: left / B: right | prop → `handPos(o,'F')` on | |
| 2 | | | | | | |

## Rules
- Everyone in a location shares the same `rim.dir`, regardless of `facing`.
- A character keeps their screen side across every cut in a scene (180°).
- Props attach only through hand sockets — never hardcoded offsets.
- All aspect-dependent values wrapped in `V()` (both 16:9 and 9:16 must frame).
- Cut list: location changes are marked in `shots.json → location`; no cue crosses a location change.
