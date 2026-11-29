# Audit — debunk round (<date>)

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
