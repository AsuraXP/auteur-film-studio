# Problem Inventory — why the original needed remastering

Audited: `AsuraXP/UPdateSkill` (Awaken `Skill/` + `InkExplainerSkill/`) against the goals: **universal 3–5 min films, one owned style, faster & safer for middle-tier agents, zero quality compromise.** Each problem → the remaster's fix.

---

## A. Creative homogenization (the "too repetitive" core)

| # | Problem | Evidence | Fix here |
|---|---|---|---|
| A1 | **One baked look** — every film is Awaken twilight: same palette, same rim light, same endcard. Public skill → everyone's videos look identical. | `awaken-direction.md` hardcodes the look as "Non-Negotiable Creative Identity" | `references/style-dna.md`: a **locked-but-yours** SIGNATURE with an identity statement, 3 signature moves, anti-repertoire rules, and 4 switchable house candidates rendered side-by-side (`sampler/`) |
| A2 | **Structure hardwired to one essay shape** — the 5-act arc assumes a science-curiosity essay; stories/tutorials/brands don't fit. | `awaken-direction.md §3` (5-act table) | `references/direction.md §3`: **8 genre structures** scaled to 180/240/300s, chosen at Gate 1 |
| A3 | **Style = palette switch only** — typography, grain, motion language, composition weren't part of "style", so switching palettes never changed identity. | `styles.js` grade/luts only | Style DNA locks palette **+ grade + typography + camera language + texture + composition + motion** as one system |
| A4 | **No freshness mechanism** — retro pass doesn't exist; DNA drifts or stays frozen. | — | Style DNA §3: signature moves rotate per film; DNA grows deliberately |

## B. Wrong universality (two skills instead of one)

| # | Problem | Evidence | Fix here |
|---|---|---|---|
| B1 | **Sparse-voice law imposed on everything** — wrong for docs/tutorials/stories that need full VO; qa/tts actively *warn* at 42%. | `SKILL.md §1`, `voice-and-sound.md` | **Three audited modes** (sparse/narrated/hybrid/none) with per-mode bands enforced by validator — chosen once at Gate 1 |
| B2 | **The fork tax** — InkExplainer exists only because sparse couldn't bend: now two skills, two TTS paths, two QAs, two rulebooks, a literal "Separation Contract" forbidding them to merge. | `InkExplainerSkill/SKILL.md` | **One pipeline**; mode is a config value. Audio chain, mix, QA shared |
| B3 | **Contradictory rules across packages** — Ink says "do not use sparse rules…", Awaken says "never wall-to-wall narration". A middle agent given both freezes or picks wrong. | separation contract vs §1 | Mode table in `SKILL.md §1` is the single source of truth; thresholds repeat in direction/voice docs with identical numbers |
| B4 | **Duration ceiling unstated** — demos are 18–70s; nothing guides a 4-minute film's shot counts (10–12 shots → would be a 20-minute film at that pace). | examples: 18s | **180–300s enforced**; shot-count bands per mode & duration; word budgets scaled per mode |

## C. Too hard for middle-tier agents

| # | Problem | Evidence | Fix here |
|---|---|---|---|
| C1 | **Big-bang autonomy** — "run all 7 gates automatically": a weak model drowns in a 6k-char SKILL + 4 manuals + engine API with no checkpoints. | original `SKILL.md` §2 | 6 gates, each: steps → **validator command → GREEN/RED loop**; `@pause` after Gate 3; failure-loop rule (`SKILL.md §5`) |
| C2 | **No fill-in templates** — script/brief/continuity/QA formats are described in prose, not provided as files to copy. | references only | `templates/`: brief, 3 mode scripts, continuity ledger, qa rubric, shots schema |
| C3 | **No authoritative pass/fail** — original has warnings scattered across tts/qa, but no single gate command that says RED with *the exact file to fix*. | `verify_kit`, `doctor` only | `tools/validate_project.py --gate N`: every error names file + field + FIX line; mode-aware thresholds |
| C4 | **Eyes not enforced** — "visually inspect" is a suggestion; nothing records that a human/agent actually looked. | Gate 5/7 prose | Gate 4 requires `production/sheet-notes.md` (what you SAW) or validator is red; `inspect_sheet.py` adds mechanical flags |
| C5 | **Role-less single agent** — one model does producer/director/editor/QA with no structure; quality = model mood. | — | `references/roles-and-pipeline.md`: **23 agency roles mapped to gates** with input/output contracts and a 10-line "procedure not persona" SOP |
| C6 | **Hidden context load** — engine API reference forces reading 75 lines before first frame. | `engine-and-rig.md` | Engine ref reorganized around *what Gate N needs*; scaffold + preview-first loop; tool index table |
| C7 | **No escalation path** — when a gate stalls twice, the agent just retries blindly. | — | Failure loop: 2 reds → checklist walk → Producer splits gate (roles §4) |

## D. Quality gaps

| # | Problem | Evidence | Fix here |
|---|---|---|---|
| D1 | **QA thresholds assume sparse** — speech_ratio ≤0.45 would fail any narrated film; freeze/hold logic tuned to 60s. | `qa.py` per `qa-and-thumbnail.md` | Validator applies **mode-aware bands**; rubric minimums stated; longer-film pacing guidance in direction §4 |
| D2 | **Estimated timing risk** — Ink warns about it; Awaken's flow can drift if cues/shots get out of sync. | Ink `SKILL.md` gate 3 | Gate 3 validator: shots total must match config duration ±2s; word caps enforced pre-render; final.mp4 duration probed at Gate 5 |
| D3 | **Continuity enforced by memory** — 180°, rim.dir, prop sockets are prose rules with no pre-flight artifact. | `continuity.md` advice | `templates/continuity.md` ledger required at Gate 3 (validator: exists + non-thin) |
| D4 | **Thumbnail/hook delegated but unspecified at scale** — 0–3 word hook works, but no legibility test. | thumbnail.py flow | QA §3: 160px legibility test + metadata artifact (`production/metadata.md`) |
| D5 | **No research step for factual films** — essays can assert anything. | — | brief template has claim/status/source table; direction §3.5 doc structure requires it |

## E. Speed (faster without losing quality)

| # | Problem | Fix here |
|---|---|---|
| E1 | Full render is the first check → minutes wasted on broken scenes | **Preview-first**: `--preview` mandatory at Gate 5 step 2; sheet at Gate 4 |
| E2 | Re-reading manuals every run | Templates + validator + checklists are the interface; manuals only on demand |
| E3 | Rebuilding structure from scratch per film | Genre menu + structure tables + score section presets + ending library |
| E4 | Duplicate skill maintenance (two packages) | One pipeline; mode flag |
| E5 | Role personas burn tokens | 10-line role SOP; activate only what the genre needs |

## F. Honest limits (kept, not hidden)

- **Render backend is the kit** (your choice): all visuals are code-drawn 2D/3D — no live footage, no AI-video APIs. Universality = *any genre within code-drawn cinema*; new engine modules are allowed and encouraged (Style DNA §4).
- **3–5 minutes at 1920×1080 ≈ 4.3k–7.2k frames** — render takes minutes on any backend; the workflow (sheet → preview → final) exists precisely so you never wait on a broken film.
- Kit TTS voices default to Brian/af_heart (free engines); custom cast via `--list-voices`, but a voice swap is a visible change — never silent.
