# Why Silence Has a Pitch

A three-minute, sparse-voice noir micro-essay for SaikiFilms. The visual throughline travels from an apartment radiator to an abstract ear and auditory pathway, then returns to the listener and switches off the recorder light. The recurring red point is a visual motif, not an assertion that everyone hears a tone.

## Production lock

- `180s · 1920×1080 · 24fps · noir · SPARSE`
- Payoff: tinnitus is perceived sound without an external source; quiet may make it more noticeable for some people, but silence has no universal pitch.
- Exact checks: 40 shots / 180s, measured TTS and final-mix speech ≤40%, at least 30% wordless shots. The runner writes `build/acceptance.json`.
- Research and uncertainty notes: `production/research.md`
- Script and exact voice cues: `production/script.md`, `audio/cues.json`

## Render on GitHub Actions

Push changes to this film or run **Actions → Render — Why Silence Has a Pitch → Run workflow**. The hosted runner synthesizes narration, validates the gates, mixes the procedural score, renders contact sheet and MP4 with four parallel shot workers, runs full-frame QA, and uploads a downloadable `why-silence-has-a-pitch` artifact. MP4s, WAVs, and per-shot cache are deliberately not committed.

The `fresh` workflow input bypasses the segment cache for a delivery-grade full render. Uploading to YouTube remains a human action.
