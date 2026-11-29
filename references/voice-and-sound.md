# Voice, Score & Sound — Three Audited Modes

The kit's audio chain is shared by all modes; only thresholds, budgets, and mix intent change. **Mode is fixed at Gate 1** (`config.json → voiceMode` ∈ `sparse | narrated | hybrid | none`).

---

## 1. Voice engines (free, offline-friendly)

| Role | Engine | Default ID | Notes |
|---|---|---|---|
| Main male / narrator | `edge-tts` | `brian` → `en-US-BrianMultilingualNeural` | warm, calm 2nd-person |
| Main female / co-star | `Kokoro` | `af_heart` | intimate, wry |
| Cast extras | `edge-tts` / `Kokoro` | `--list-voices` (`andrew`, `eric`, `christopher`, `guy`, `ryan`, `roger`, `af_bella`, `af_sarah`, `af_nicole`, `af_nova`, `af_sky`, `bf_emma`) | character-matched via `@voice:auto` |

Override per character in `cues.json` (`voice` field). Never silently swap a speaker mid-film; if a voice fails, say so and re-ask — don't substitute.

## 2. Mode thresholds (what tts.py + validate_project.py enforce)

| | SPARSE | NARRATED | HYBRID |
|---|---|---|---|
| `speech_ratio` | ≤ 0.40 (warn 0.42) | 0.70–0.95 | 0.40–0.70 |
| words / cue | 5–14 | unbounded but cut on clause boundaries | ≤ 22 |
| wordless shots | ≥ 30% | 0 (every shot has VO) | ≥ 15% |
| post-line breathing | 1.2–2.5s | cut immediately on next clause | ≥ 1.5s after every claim |
| words / 300s | 90–160 | 600–780 | 350–520 |
| music intent | swells in gaps, ducks −9 dB under lines | quiet bed **under** voice at all times | swells in proof beats, ducks under lines |

`cues.json` shape (all modes):
```json
[
  { "id": "s01", "voice": "brian",    "text": "Line spoken in shot s01." },
  { "id": "s07", "voice": "af_heart", "text": "Reaction line." }
]
```
Run: `python3 "$KIT/audio/tts.py" --project <dir> --cues <dir>/audio/cues.json` → `audio/tts_report.json` (exact durations, speech_start/end, breath pauses ≥ 0.20s). **If `[PACING WARN]` or over-ceiling: trim and re-run before Gate 3.** (`none`/silent mode skips cues entirely → `plan_timeline.py --project <dir> --write-shots`.)

## 3. Placement rules

- SPARSE/HYBRID dialogue enters at `at: 0.8–1.6s` inside its shot (visuals establish first) — never at 0.0 by default.
- L-cuts allowed: `mix.py` doesn't truncate at shot end; a two-clause line may bridge a cut at a measured breath pause.
- NARRATED: shot boundaries come from **word-boundary metadata** (`vo.words.json` via `plan_shots.py` in Ink-style flow; here: place cues, then cut `shots.json` at `speech_start`/`speech_end` ± 0.15s clause padding).
- Never place a cue across a location change.

## 4. Score (`music.py` — procedural, original)

**Sonic signature first:** before laying sections, read the style's row in `style-dna.md §1 (Sonic signature)` — bed + recurring motif define the film's audio identity. The motif repeats ≥ 1× per act **only in speech gaps** (SPARSE/HYBRID) or between clauses (NARRATED), never masking the voice.

`config.json → music.sections`: 3–5 entries for a 3–5 minute film (e.g. `curious → tense → uplift` at 0 / 0.4·dur / 0.75·dur / end). Moods: `wonder curious tense uplift action somber playful none`. Gains ≈ −15.5…−14.5. The mix ducks −9 dB under speech and **blooms back up in every gap** — that swell is the emotional engine of SPARSE/HYBRID films.

## 5. Foley & ambience (`sfx.py --list`)

- Ambience per shot (`room wind city rain crowd hum`, −26…−22 dB) — never leave a location silent; room tone is continuity.
- 1–4 precise `sfx` cues per shot in shot-local seconds. Signature picks: `footstep pop chime tick heartbeat` (subtle), `whoosh riser impact boom` (transitions/climax). NARRATED films use fewer accents (≤ 2/shot) so they don't fight the voice.

## 6. Mix & master (`mix.py`)

Two-pass EBU R128: `cfg.loudness` = **−14.0 LUFS** (web/default) or **−16.0** (narrative/quiet), ceiling **−1.5 dBTP**. `build/mix_stats.json` records `speech_ratio` — the validator cross-checks it against your mode. Subtitles: `tools/export_srt.py --project <dir> --vtt`.
