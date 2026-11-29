# Production QA Plan

## Story and claims
- [x] 40 shots; 180 seconds total; 16:9 at 24 fps.
- [x] Nine short voice cues; no medical advice or universal tinnitus claim.
- [x] The first explicit question is in s02, before the title and before 0:15: “When the room goes quiet, what do you hear, if anything?”
- [x] Voice frames the auditory-pathway mechanism as a leading theory, not a settled explanation.
- [x] Single red light is a visual metaphor and is never evidence that every listener perceives a tone.
- [x] Hosted acceptance checker enforces exactly 40 shots / 180s, measured TTS and mixed speech ratios ≤0.40, and ≥30% wordless shots; it writes `build/acceptance.json`.
- [x] Actions run 46239194610 passed the measured acceptance check; 31/40 shots are wordless (77.5%). Exact TTS and mix ratios are in the artifact report.

## Contact-sheet / local inspection
- [x] Project Gates 1, 3, and 4 pass locally with zero warnings.
- [x] All 40 scene modules and the shared drawing library pass `node --check`.
- [x] Contact-sheet structural inspection reports no flags; human contact-sheet review is recorded in `sheet-notes.md`.
- [x] Full-frame stills confirm s02 opening, s08 single-red room frame, and s40 reaching gesture / extinguished recorder light.

## Hosted Actions acceptance
- [x] Gate 2 synthesis and Gate 3 storyboard validation passed; the exact speech/wordless limits also pass `build/acceptance.json`.
- [x] GitHub-hosted `ubuntu-latest` runner rendered the delivery MP4, generated subtitles/thumbnail, decoded the full film with `qa.py`, and passed Gate 5.
- [ ] Review the MP4, hosted preview, audio, SRT/VTT, `qa/report.json`, and overview from the 14-day artifact; verify narration timing, mix, cadence, contrast, and warnings.
- [ ] Human rubric and sign-off before any publishing. Workflow uploads an artifact only and never publishes.
