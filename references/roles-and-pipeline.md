# Roles & Pipeline — Agency Roster Dispatch

The film is produced by **one orchestrating agent wearing short, scripted role hats** drawn from the [agency-agents](https://github.com/msitarzewski/agency-agents) roster (cloned at `../agency-agents/`). Each role activates **only at its gate**, for its checklist only — no long persona essays, no role drift. A middle-tier agent runs roles as *procedures*, not personalities.

**Dispatch rule:** read `production/brief.md`, activate only the roles its genre/phase needs, note them in the brief footer. Full role files live in the agency clone for deep dives.

---

## 1. Roster → Gate map

| Role (agency file) | Gate | Activates for | Input → Output contract |
|---|---|---|---|
| 🎬 **Studio Producer** (`project-management/project-management-studio-producer.md`) | 1, 6 | Scope, mode/genre decision, sign-off authority, schedule | brief → dispatch table + APPROVED/NEEDS WORK verdict |
| 🗂️ **Studio Operations** (`project-management/project-management-studio-operations.md`) | 1–5 | Pipeline hygiene: artifacts exist, gates run in order, exports land in `exports/` | checklist → green validator per gate |
| 🎞️ **Visual Storyteller** (`design/design-visual-storyteller.md`) | 2–4 | Arc structure, beat map, storyboard language, visual metaphors | script → shots.json summaries + framing notes |
| 🛡️ **Brand Guardian** (`design/design-brand-guardian.md`) | 1, 4, 6 | Style DNA lock: palette/grade/typography compliance, one house look | style-dna → defect list (hex drift, 3rd text element, mixed styles) |
| 🖼️ **Image Prompt Engineer** (`design/design-image-prompt-engineer.md`) | 5 | Thumbnail AI prompt (`thumbnail.py --mode prompt`) | hook + ref → `production/thumbnail_prompt.md` |
| ♿ **Inclusive Visuals Specialist** (`design/design-inclusive-visuals-specialist.md`) | 5–6 | Caption readability, contrast, safe zones, no flashing | srt + frames → fixes |
| 🎲 **Whimsy Injector** (`design/design-whimsy-injector.md`) | 4 | *Optional flavor pass* — one unexpected micro-beat per act, never breaking DNA | sheet → ≤3 suggested gags |
| ✍️ **Content Creator** (`marketing/marketing-content-creator.md`) | 2 | Script drafts per mode + genre template | brief → script.md within word budget |
| ✂️ **Short-Video Editing Coach** (`marketing/marketing-short-video-editing-coach.md`) | 3–5 | Pacing sense: cut points, "every frame earns its place", L-cuts, preview notes | shots/preview → cut list revisions |
| 📈 **Video Optimization Specialist** (`marketing/marketing-video-optimization-specialist.md`) | 5–6 | Hook strength, thumbnail legibility at 160px, title/description metadata | final → `production/metadata.md` |
| 📦 **Multi-Platform Publisher** (`marketing/marketing-multi-platform-publisher.md`) | 6 | Export matrix (16:9 master + 9:16 cut + srt + thumb), naming | finals → deliverables checklist |
| 🧐 **Reality Checker** (`testing/testing-reality-checker.md`) | 6 | **Final gate.** Defaults NEEDS WORK; APPROVED only with evidence lines from `qa/report.json` + sheet inspection | qa artifacts → signed verdict |
| 📎 **Evidence Collector** (`testing/testing-evidence-collector.md`) | 4–6 | Collects contact sheet, qa strips, stats as evidence pack | files → `production/qa.md` evidence section |
| 📊 **Test Results Analyzer** (`testing/testing-test-results-analyzer.md`) | 6 | Reads `qa/report.json` trends: drift, freezes, LUFS deltas → prioritized fix list | report → top-3 fixes |
| ⚡ **Workflow Optimizer** (`testing/testing-workflow-optimizer.md`) | retro | Post-film: which gate burned time, validator false-positives | log → one process improvement |
| ♿ **Accessibility Auditor** (`testing/testing-accessibility-auditor.md`) | 6 | Flash safety (qa.py), caption contrast, sound-off comprehension | frames+srt → pass/fail |
| 📈 **Performance Benchmarker** (`testing/testing-benchmarker.md`)* | 5 | Render time/throughput notes for the next film | preview/final timings → note in brief footer |
| 🛠️ **Rapid Prototyper** (`engineering/engineering-rapid-prototyper.md`) | 4 | Preview-first discipline: draft scenes fast, iterate on `--preview` | scenes → preview.mp4 loop |
| 📐 **Data Visualization Engineer** (`engineering/engineering-data-visualization-engineer.md`) | 4 | *When genre has data:* charts/cards that obey Style DNA UI tokens | numbers → `ui2d` inserts |
| 📝 **Technical Writer** (`engineering/engineering-technical-writer.md`) | 2, 5 | Tutorial step clarity, endCard lines, metadata copy | steps → script/recap text |
| 🎼 **Focus Music Architect** (`specialized/specialized-focus-music-architect.md`) | 3 | Score section design (mood/gain map across 180–300s) | arc → `music.sections` |
| 🤖 **Agents Orchestrator** (`specialized/specialized-agents-orchestrator.md`) | 1 | (Meta) builds the dispatch table for unusual genres | brief → roster picks |
| 🌍 **Cultural Intelligence Strategist** (`specialized/specialized-cultural-intelligence-strategist.md`) | 2, 6 | *When audience is cross-cultural:* idioms, imagery, color meanings | script → risk notes |
| 🌐 **Language Translator** (`specialized/language-translator.md`) | 6 | *On request:* subtitle/localization tracks | srt → localized srt |
| 📡 **Channel charter (SaikiFilms)** — Studio Producer + Video Optimization Specialist + Multi-Platform Publisher jointly own `channel/saiki-films.md` | 1, 5, 6, retro | Slate slot selection, Payoff Law, packaging (title/thumb/description), `publish-package.md`, growth metrics log | charter → episode slot + payoff + upload-ready package |

\* `testing-performance-benchmarker.md` (exact filename in roster).

## 2. Middle-agent SOP per gate (the "procedure, not persona" rule)

For each activated role, run exactly this loop — **max 10 lines of role output**:

```
ROLE: <name> @ Gate <n>
INPUT: <artifact paths>
CHECKLIST: <3-6 items copied from the role's file, specific to this gate>
FINDINGS: <bullets — each cites a file/line/shot id>
VERDICT: PASS | FIX: <exact edit> | ESCALATE: <which role next>
```

Rules:
1. No role rewrites another role's artifact; findings go back to the owner (orchestrator = Studio Producer).
2. A role with an empty checklist for this genre is **not activated** (don't pad the roster).
3. Two consecutive FIX verdicts on the same artifact → escalate one level (Producer), which either simplifies scope or splits the gate.
4. Roles are context-cheap: read the agency file only if the checklist here is insufficient.

## 3. Gate checklists (mechanical; validators confirm)

**G1 Brief & Mode Lock** — duration ∈ [180,300] · genre ∈ menu · voiceMode set · style = SIGNATURE · dispatch table written · kit verified.
**G2 Script & Voice** — script matches mode template + word budget · **Story Audit complete (hook quoted, Turn ≤60%, Second-20 named)** · cues ≤ word cap · `tts_report` clean (no PACING WARN) · speech_ratio in band · research marked (doc). *Owner: Script Editor signs the Story Audit.*
**G3 Storyboard & Score** — shots cover full duration (±1s) · shot count in band · audio-derived durations · continuity ledger complete · 3–5 music sections · ambience every location.
**G4 Scenes & Sheet** — every shot registered · `t` shot-local · sets reused · no hardcoded hex · sheet inspected by eyes · `inspect_report.json` run (pixel pass) · **every EMPTY/DUP flag answered by id in sheet-notes** · ≤2 text elements/shot. *Owner: Visual Storyteller + Camera Director.*
**G5 Mix & Render** — mix stats in band · preview watched · final.mp4 exists + duration match · srt exported · thumbnail exists · metadata written.
**G6 QA & Sign-off** — `qa.py` 0 errors/warnings · rubric ≥ 26/32 with **Total actually scored (`pending` = RED)** · inspect flags still answered · evidence pack complete · Reality Checker verdict recorded · deliverables named.

## 4. Failure loops (per SKILL.md §5)

Validator red → fix named artifact → re-run → green → advance. Same gate red twice → walk this file's checklist line-by-line. Still red → Producer splits the gate (e.g., render only the worst act, QA it, continue).
