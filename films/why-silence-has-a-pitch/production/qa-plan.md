# Production QA Plan

## Story and claims
- [x] 40 shots; 180 seconds total; 16:9 at 24 fps.
- [x] Nine short voice cues; no medical advice or universal tinnitus claim.
- [x] The first explicit question is in s02, before the title and before 0:15: “When the room goes quiet, what do you hear, if anything?”
- [x] Voice frames the auditory-pathway mechanism as a leading theory, not a settled explanation.
- [x] Single red light is a visual metaphor and is never evidence that every listener perceives a tone.
- [x] Add a hosted-runner acceptance check that enforces exactly 40 shots / 180s, measured TTS and mixed speech ratios ≤0.40, and ≥30% wordless shots; it writes `build/acceptance.json` for the artifact.
- [ ] Confirm the Actions acceptance report passes with the measured synthesis and final mix.

## Current local inspection
- [x] Project Gates 1, 3, and 4 pass locally with zero warnings.
- [x] All 40 scene modules and the shared drawing library pass `node --check`.
- [x] Contact-sheet structural inspection reports no flags; human review recorded in `sheet-notes.md`.
- [x] Full-frame room still confirms left listener / right window / desk recorder, restrained dark palette, and one red point.
- [ ] Local MP4, audio mix, captions, and frame decode have not run: this workspace does not have FFmpeg or the Python render dependencies installed.

## Hosted Actions acceptance
- [ ] Confirm Gate 2 measured speech ratio and wordless-shot percentage meet the brief.
- [ ] Review subtitles against the TTS wavs and shot timeline; confirm no voice overlaps a visual cut or the 180-second endpoint.
- [ ] Listen to the complete mix on headphones and a normal speaker. Check narration intelligibility, quiet-room texture, no clipped peaks, and smooth fades.
- [ ] Watch the 30-second preview for blink/breath/audio timing and any visual pop.
- [ ] Confirm final MP4 is 1920×1080, 24fps, 180s; inspect QA frame report and overview for black gaps, corrupt frames, cadence, and safe margins.
- [ ] Human sign-off required before any publishing; workflow uploads a private-to-the-run artifact only and never publishes.
