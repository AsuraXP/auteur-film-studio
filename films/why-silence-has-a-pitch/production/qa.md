# QA Report — Why Silence Has a Pitch

## Status

- **Hosted automation:** GitHub Actions run [46239194610](https://github.com/AsuraXP/auteur-film-studio/actions/runs/46239194610) passed on 2026-11-29. Gates 1–5, measured TTS/mix acceptance, full render, `qa.py`, and the Gate 5 validation step all completed successfully.
- **Artifact:** `why-silence-has-a-pitch` (14-day retention). It contains the MP4, preview, subtitles, thumbnail, contact sheet, `qa/report.json`, `build/acceptance.json`, and production package. Exact speech ratios, decoded-frame count, loudness, and per-shot metrics are in those reports.
- **Visual inspection:** local contact sheet and selected full-frame stills were inspected; see `production/sheet-notes.md`. The hosted motion preview, final audio, subtitles, and technical-report details still need human review.
- **Verdict:** `NEEDS WORK` pending that human review. No publishing is automated or authorized by this report.

## Required evidence

- Hosted automated Gates 1–5: **PASS** (run above).
- Measured runtime, speech share, wordless share, TTS timing, and full-frame QA: `build/acceptance.json` and `qa/report.json` in the hosted artifact.
- Contact sheet inspected: **yes** — see `production/sheet-notes.md`.
- Hosted motion preview watched: **pending**.
- Complete mix listened to; SRT/VTT checked against the voice: **pending**.
- Human rubric and final sign-off: **pending**.

## Style DNA audit

- House candidate: `noir` — contact sheet matches the obsidian / cold-key / single-red-point brief; final motion review pending.
- Signature moves: radiator-to-ear transformation, blind-slash room, and s40 hand-to-recorder light-off gesture appear in the local sheet/stills; verify timing and the sonic motif in the hosted preview and mix.
- Sonic motif: low softened `ding` once per act in s10/s20/s30/s40 — **listen and verify**.
- Ending family: return + gesture — **visual beat present; motion review pending**.

## Payoff verification

- Promised payoff: tinnitus is a variable perception without an external source; quiet may make it more noticeable for some people, but there is no universal “pitch of silence.”
- Delivery evidence: final voice line in s39; check its sound, subtitle, and picture together during manual review.

## Rubric (0–4 each; PASS ≥ 26/32, no category < 2)

| Category | Score | Evidence |
|---|---:|---|
| Story & Clarity | pending | |
| Visual Contrast | pending | |
| Composition & Camera | pending | |
| Animation & Acting | pending | |
| Continuity | pending | |
| Voice / Music / Foley balance | pending | |
| Pacing & Breathing Room | pending | |
| Captions & Safety | pending | |
| **Total** | **pending / 32** | |

## VERDICT

`NEEDS WORK` — automated production passed; human review and approval remain outstanding.
