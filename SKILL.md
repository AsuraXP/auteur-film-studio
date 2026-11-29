---
name: auteur-film-studio
description: Universal 3-5 minute code-drawn film studio — any genre (story, essay, tutorial, doc, brand, silent cinematic) in one pipeline. Three audited voice modes, a locked house Style DNA, 6 mechanical gates with validators, and an agency role roster so mid-tier agents produce frontier-grade films. Renders fully offline via the bundled kit.
---

# Auteur Film Studio — Universal 3–5 Minute Cinema

Turn any prompt into a **180–300 second (3–5 minute)** broadcast-clean film — 16:9 default, 9:16 with `@vertical`. Every frame is **newly written code** rendered by the bundled kit (no external services, no stock, no AI-video APIs). The kit is a foundation, not a cage: extend `kit/engine/` with new modules whenever the story needs them.

Resolve `SKILL_DIR` as the directory containing this `SKILL.md`, then `KIT="$SKILL_DIR/kit"`, `REFS="$SKILL_DIR/references"`, `TPL="$SKILL_DIR/templates"`.

---

## 0. The Five Non-Negotiables

1. **Style DNA is locked, not reinvented.** Every film ships one of the **four house candidates** defined in `$REFS/style-dna.md` — creator default **noir**, with agent selection per the `§1b` table (genre → style, reason recorded in the brief). Legacy styles only on explicit request. Never copy the overused public looks; the house DNA is the point.
2. **Voice mode is chosen at Gate 1 — never mid-film.** One of three audited modes governs script, timing, mix, and QA thresholds (§1). Mixing their rules is the #1 failure mode.
3. **Duration is 180–300 seconds.** `tools/validate_project.py` enforces it. Under 180 → expand beats; over 300 → cut, don't pad.
4. **Every gate ends with a validator run and a green result before the next gate.** A middle-tier agent never improvises past a red validator.
5. **Every film pays off.** The brief states one takeaway the viewer keeps (insight / truth / capability / understanding) — entertainment alone is a Gate 1 RED. For channel productions the payoff follows `channel/saiki-films.md §2 (Payoff Law)` and is re-verified with evidence at Gate 6.

---

## 1. The Three Voice Modes (pick ONE at Gate 1)

| Mode | Speech ratio | Use for | Core rule |
|------|--------------|---------|-----------|
| **SPARSE** | ≤ 40% of runtime | cinematic, mood pieces, brand films, visual essays | Visuals/Foley/score carry 60–70%. Cues ≤ 14 words. ≥ 30% shots wordless. Beat: setup 0.8–1.8s → line → payoff 1.2–2.5s. |
| **NARRATED** | 70–95% of runtime | explainers, tutorials, docs, video essays | One continuous VO from hook to payoff. Cuts land on word/clause boundaries (avg 2.2–3.5s/panel at this scale). Music stays under the voice. |
| **HYBRID** | 40–70% of runtime | stories with dialogue, demos, documentaries | Narration carries information; every claim gets a silent or Foley breathing beat ≥ 1.5s after it. Cues ≤ 22 words. |

Enforcement: `kit/audio/tts.py` warns at the ceiling; `tools/validate_project.py --mode` re-checks against `config.json → voiceMode`. **Never narrate what is already visible** (all modes).

---

## 2. Genre Menu (Gate 1 pick — each has a structure template)

`story` (short narrative) · `essay` (idea film) · `explainer` (how/why) · `tutorial` (step-by-step) · `doc` (documentary-style) · `brand` (product/company) · `silent` (zero speech, 100% visual+Foley+score) · `social` (vertical-first cut)

Structures per genre live in `$REFS/direction.md §3`. Duration splits (3-act/beat counts for 180/240/300s) live there too. Pick structure FIRST, then write — never free-draft a 4-minute film.

---

## 3. The 6-Gate Pipeline

Run gates 1→6 in order, automatically, unless `@pause` (stop after Gate 3 — storyboard & score are on disk and worth a look before scene coding). Write everything under `<project>/`; deliverables go to `<project>/exports/` (never `out/`). Keep `kit/engine/` untouched — new capabilities go in `<project>/scenes/` or new files under `kit/engine/` only when extending the kit itself.

### Gate 1 — Brief & Mode Lock
1. `python3 "$KIT/tools/verify_kit.py"` and `python3 "$KIT/tools/doctor.py"` — auto-install anything missing (see `$REFS/engine-and-rig.md §1`).
2. Scaffold: `python3 "$KIT/tools/new_project.py" <dir> --title "<Title>" --style <house-style> --aspect <16:9|9:16> --duration <180..300>` — style defaults to `noir`; if you select another house candidate (`analog`/`painterly`/`graphic`), follow `style-dna.md §1b` and record the one-line reason in the brief.
3. Fill `production/brief.md` from `$TPL/brief.md`: topic, audience, genre, **voice mode**, duration, style lock, **payoff** ("the viewer walks away with ___" — channel runs follow `channel/saiki-films.md §2`), **novel element** ("one thing no previous Saiki film did" — Creative Contract §2b), success criteria.
4. Dispatch roles: read `production/brief.md` and activate only the roster roles this genre needs (`$REFS/roles-and-pipeline.md`). Record the dispatch table in the brief's footer.
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 1`

### Gate 2 — Script & Voice (audio-first)
1. Write `production/script.md` from the genre template in `$REFS/direction.md` + `$TPL/script-<mode>.md`. Word budgets: SPARSE ≈ 90–160 words / 300s; NARRATED ≈ 600–780 words / 300s; HYBRID ≈ 350–520 words / 300s.
2. Write `audio/cues.json` (≤ 14/22 words per cue per mode) → `python3 "$KIT/audio/tts.py" --project <dir> --cues <dir>/audio/cues.json`.
3. Read `audio/tts_report.json`. Over the ceiling or `[PACING WARN]` → trim and re-run NOW. Silent mode: skip to `plan_timeline.py --write-shots`.
4. **Story Audit** (Grip Law, `$REFS/direction.md §1`): write the `## Story Audit` block into `script.md` — hook line verbatim, **Turn @ ≤60%**, Second-20 question, change-every-20s rows, longest wordless gap + its visual event. The validator REDs without it — structure is not drama, the audit is.
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 2`

### Gate 3 — Storyboard & Score
1. Build `story/shots.json` from **real audio durations** (never estimated reading speed). Shot counts at this scale: SPARSE 36–55 · NARRATED 45–75 · HYBRID 40–65. Use `$TPL/shots.schema.json` as the field reference.
2. Lock `production/continuity.md` from `$TPL/continuity.md`: locations, light vectors, 180° sides, prop sockets, `V(landscape, vertical)` reflow.
3. Spot score: `config.json → music.sections` (3–5 sections across the full runtime) + `shot.ambience` + 1–4 `shot.sfx` per shot (`python3 "$KIT/audio/sfx.py" --list`).
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 3`

### Gate 4 — Scenes & Contact Sheet
1. Code `<dir>/scenes/sXX.js` in **shot-local `t` (0..info.dur)** using `layer()`, `breathe()`, `autoBlink()`, `key/ease`, `handPos()`, `V()`. Reuse `scenes/sets/*.js` for every return location. Vary framing per `$REFS/direction.md §4` (no two consecutive shots share scale+angle).
2. Render & **visually inspect**: `node "$KIT/render.mjs" --project <dir> --sheet` → open `exports/sheet.png`, then `python3 "$SKILL_DIR/tools/inspect_sheet.py" <dir>` — structure flags **plus the pixel pass** (near-empty frames, all-pairs near-duplicates). Answer **every flagged id** in `production/sheet-notes.md` (`$TPL/sheet-notes.md`) — the validator cross-checks the ids. **Sheet-first speed policy:** the contact sheet (1 frame/shot, seconds) IS your first visual check — do **not** render a preview yet.
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 4` + your own eyes on the sheet (mandatory).

### Gate 5 — Mix, Render & Package
1. Mix: `python3 "$KIT/audio/mix.py" --project <dir>` (two-pass −14 LUFS web / −16 narrative, −1.5 dBTP).
2. Conditional preview (speed policy): **skip** `--preview` when the sheet was clean and only static/mild motion changed; **render it** when motion timing, audio sync, or a whole act changed — and render small: `node "$KIT/render.mjs" --project <dir> --preview --w 854 --out <dir>/exports/preview.mp4`. Watch it end-to-end; fix before full render.
3. Full render: `python3 "$SKILL_DIR/tools/fastrender.py" <dir>` — renders dirty shots **in parallel** with a **per-shot cache** (unchanged shots reuse pixel-identical segments); writes `exports/final.mp4` containing **every frame** via the same code path as a single-pass render. For delivery-grade belt-and-braces add `--fresh` (ignores cache entirely). If a shot's scenes change later: `--only s07,s12` re-renders just those (seconds), then re-verify. *(Preview stays on `render.mjs --preview` — fastrender is full-res only.)*
4. Subtitles: `python3 "$KIT/tools/export_srt.py" --project <dir> --vtt`. Thumbnail: `python3 "$KIT/tools/thumbnail.py" ...` per `$REFS/qa-and-delivery.md §3`.
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 5`

### Gate 6 — Frame-Decoded QA & Sign-Off
1. `python3 "$KIT/tools/qa.py" --project <dir>` → inspects `qa/overview.jpg` + per-shot strips **with your eyes** — and decodes **every frame of `exports/final.mp4`** (cached segments or not, the review is total: the validator fails if `frames_decoded` ≠ duration×fps).
2. Score the 8-category rubric + **DNA audit** in `$TPL/qa.md` (≥ 26/32, no category < 2, **Total actually scored — `pending` fails**, 0 validator errors).
3. Activate **Reality Checker** role: default verdict is `NEEDS WORK` — sign `APPROVED` only with evidence lines from `qa/report.json` + sheet inspection.
- **VALIDATE:** `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 6 --final`
- Deliver: `exports/final.mp4`, `exports/thumbnail.png`, `exports/*.srt`, `production/*`.

---

## 4. Modifiers (plain prompts work with zero tags)

`@vertical` 9:16 · `@genre:<g>` · `@mode:<sparse|narrated|hybrid>` · `@style:<id>` (house default unless set) · `@silent` (= mode SPARSE, zero speech) · `@duration:<180-300>` · `@pause` (stop after Gate 3 — storyboard ready) · `@thumb:code` / `@no-thumb`

## 5. Failure Loops (never skip)

Every gate: **VALIDATE red → read the error → fix the artifact it names → re-run the same validator → only then advance.** Two consecutive reds on the same gate → drop to the gate's checklist in `$REFS/roles-and-pipeline.md` and re-walk it line by line. Quality comes from the loop, not from the model's mood.

## 6. Autonomous Production Loop (channel mode — "produce the next episode")

Invoked when there is no single specific idea: `@next`, `@season`, "produce the next episode", or when working under `channel/saiki-films.md`. The agent runs **idea → publish-package** without stopping; validators are *automatic checkpoints*, not human gates.

1. **Analyze the channel, then pick the slot.** Read `channel/saiki-films.md` (slate history, ✅ rows), `templates/retro.md` outputs (repetition findings), `channel/analytics-log.md`, and previous `production/brief.md` novel elements — write `production/channel-analysis.md` (4 lines max: *what's been done · what must never repeat · the gap this episode fills · frame-test reminder*). On a blank channel the baseline is the slate + shipped example packages. **Then** take the first un-✅ episode from `§3 (Slate)` — or append a new idea that passes this analysis (series assigned, payoff stated, **novel element frame-tested** per `§2b`). An idea without a payoff — or one that breaks the house language — is never produced.
2. **Run Gates 1→6 in order, continuously:** GREEN → advance instantly. RED → fix the named artifact, re-run, continue. Same gate RED twice → walk its checklist. **Three REDs on one gate → STOP and report** (do not burn compute improvising).
3. **Team behavior, no skipped contracts:** each gate must write its artifacts before advancing — brief + dispatch footer (G1), approved script + clean `tts_report` (G2), complete shots + continuity + score (G3), `sheet-notes.md` from actual eyes, every `inspect_report` flag answered by id (G4), preview decision + `fastrender.json` + srt + thumbnail + `publish-package.md` (G5), scored rubric + DNA audit + payoff evidence + verdict (G6). Roles produce their contract; Studio Producer integrates; Reality Checker signs. Skipped artifact = the validator's red, by design.
4. **Deliverable set:** `exports/final.mp4`, `final.srt`, `thumbnail.*`, `sheet.png`, `production/publish-package.md` (title, payoff-first description, chapters from shot beats, tags, thumbnail hook, upload checklist) + `production/runlog.md` (gate timings). **Uploading stays human** — the team never publishes automatically.
5. **After APPROVED:** append ✅ + one-line results to the slate, remind about `templates/retro.md` (one DNA growth item + one process fix, monthly).

**Only three STOP conditions:** explicit `@pause`/user interrupt · three consecutive REDs at one gate · a decision that is legally/ethically the creator's (claims, partnerships, health/finance statements in `doc` genre).

**Scope rule for autonomy:** the agent chooses *everything inside the charter* (series, structure, cast, locations, packaging) and *nothing outside it* (the promise, the payoff law, house DNA, duration, cadence). That's what makes runs repeatable instead of random.
