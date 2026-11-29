# Audit — debunk round (2026-11-29)

## Round 2 — the first real film ("Why Silence Has a Pitch", postmortem-driven)

The creator shipped a film that passed Gates 1–5 yet *"is good but too boring — viewer doesn't
know what's happening — scenes too repetitive — noir too dark."* The skill guaranteed a **floor**
(errors) but never forced the **ceiling** (grip). Diagnosed against the actual project
(github.com/AsuraXP/Test) with pixel measurement — then fixed:

| Symptom | Root cause found | Fix |
|---|---|---|
| Boring script ("the boring art") | G2 checked plumbing only (words/cues/band) — zero dramaturgy | **Grip Law** (direction §1.9) + mandatory `## Story Audit` (hook verbatim, **Turn ≤60%**, Second-20, change-every-20s, wordless-event, abstract→concrete) — G2 REDs without it; audit words excluded from budget |
| Viewer lost ("not good representation") | No legibility contract; sheet-notes was a formality | **Clarity Law** (direction §1.10): one-sentence decode, diagram adjacency, near-black/still ≤3s; **sheet-notes template** with viewer walk; G4 cross-checks ids |
| Scenes repetitive | inspect used metadata only, consecutive-only | **Pixel pass** in `inspect_sheet.py`: all-pairs near-dup (corr ≥ 0.90) → `inspect_report.json`; G4 REDs unexplained pairs |
| Noir too dark | Zero luminance metrics; no shadow floor | Per-frame **ink/p95 stats** → EMPTY flags (ink<2%, p95<20); **Shadow floor** section in style-dna (rim separation, phone-screen test); G4 REDs unexplained empties |
| QA never actually scored | `qa.md` Total = `pending / 32` and it shipped; CI ran G1–G5 only | G6 SKILL wording: **`pending` fails**; roles checklist updated; qa warnings (5.6s freeze) now fail G6 as errors |

**Evidence run (their film):** G2 RED (no Story Audit) · G4 RED ×19 (23 EMPTY + 9 DUP flags, 30 ids unanswered) · G6 RED (pending rubric + 2 qa warnings). **GREEN paths proven:** filled audit → G2 GREEN (0 errors, budget intact after audit-strip fix) · answered flags in sheet-notes → G4 flag-checks clear.

**Bugs caught while building:** `hexes` line merged into a comment by the earlier dead-code edit (NameError at G4 with scenes present — fixed in **both** editions); word budget counted the audit block (fixed); ink threshold 12→20 (noir background sits at L≈13); sandbox recycle dropped edge-tts/imageio-ffmpeg (reinstalled).

**Calibration numbers (from their sheet, 40 shots):** 23/40 frames near-empty (p95=13 across the film — the background *is* the dark), 9 dup pairs (radiator ×3 at 0.95–0.99, waveform ×3, brain ×3, apartment returns), median pair similarity 0.24 → 0.90 threshold separates cleanly. Grid auto-detected (their sheet = 4×10).

Ported to `auteur-film-studio-no-channel` (validator hunks, SKILL, direction, roles, style-dna, templates, inspect_sheet) — smoke: G2/G4 RED on the same film, kit 24/24 both, syntax both, cross-ref clean both.

---


Self-teardown performed after full assembly: machine-checked every file reference the docs make,
exercised failure paths, and hunted contradictions. Findings → fixes → honest leftovers.

## Found & fixed

| # | Finding (the debunk) | Fix | Proof |
|---|---|---|---|
| 1 | **6 contract artifacts referenced but non-existent** — `channel-analysis.md`, `publish-package.md`, `metadata.md`, `research.md`, `runlog.md`, `analytics-log.md` — the team's "contracts" were fictional | templates created for all six (+ channel log) | cross-ref audit: 0 missing |
| 2 | **TTS batch was fragile** — one failed cue killed the whole parallel run → no report → G2's FIX text misleading ("run tts.py first") | per-cue `try/except`, `report.errors` kept, clear stderr fix line | `--strict` test: batch completes, s02 recorded, G2 RED names the engine install |
| 3 | **Silent voice substitution possible** — kokoro→edge fallback existed but nothing surfaced it to the creator | G2 warns per `fallback` line ("never ship a silently swapped voice") | fallback present in report → WARN path live |
| 4 | **`@pause` pointed at a non-existent moment** — "stop after Gate 3 preview" (preview is G5; sheet is G4) | → "stop after Gate 3 — storyboard ready" (×2) | SKILL.md consistent |
| 5 | **G5 ignored the channel contract** — publish-package could vanish silently | G5 WARN when missing | validator |
| 6 | Dead code: unreachable `qa_md` in G4 | removed | lint-clean |
| 7 | Earlier round caught: G1 brief-check was **dead code** (nested in an unreachable mode branch) | restructured; Payoff/Novel checks proven RED→GREEN | test matrix below |

## Test matrix (all executed)

- Kit integrity 24/24 · Python/JS syntax ✓
- G1: unfilled → RED (Payoff + Novel) · filled frame-safe → GREEN · old brief → RED
- G2: failed cue → RED with engine fix · fallback → WARN · pacing caps enforce
- G6: `frames_decoded ≠ duration×fps` guard live · DNA audit + Payoff sections required · errors-as-lists handled
- fastrender: parallel + cache + `--only` · PSNR 51 dB vs single-pass · QA 432/432 on cached output
- TTS: 14.5× parallel · crash-resilient (strict test) · fallback surfaced

## Honest leftovers (known, documented, NOT fixed)

1. **G3–G5 have never run green end-to-end on a real 180s film** — every component is tested
   (TTS ✓ sheet ✓ fastrender ✓ qa ✓ mix/music chain verified by code+`--help` ✓), but the first real
   production *is* the E2E test. Expect to find rough edges there; the red-loop exists for exactly that.
2. **kokoro not installed here** → `af_heart` falls back to edge Ava (surfaced, doctor warns).
   `pip install kokoro soundfile` restores the flagship female voice.
3. **Playwright/Chromium absent** → 3D shots would fail (doctor warns; house styles are 2D).
4. `ffprobe` absent — ffmpeg header fallback in `common.py` covers duration probes.
5. `music.py` is a library driven by `mix.py`, not a standalone CLI — by design, not a gap.
6. Documented grep "missing tools/*" flags were false positives (`$KIT/tools/…`).
