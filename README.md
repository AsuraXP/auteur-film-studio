# Auteur Film Studio

Universal **3–5 minute** code-drawn film skill — remastered from [AsuraXP/UPdateSkill](https://github.com/AsuraXP/UPdateSkill) (Awaken + Ink Explainer) with the [agency-agents](https://github.com/msitarzewski/agency-agents) roster as the crew.

**One pipeline · any genre · one owned style · works on middle-tier agents.**

## Quality & speed hardening (built in)

- **Sheet-first render policy** — contact sheet (1 frame/shot) is the first visual check; preview only when motion/audio changed, at 854px; full render last. Kills the biggest wait.
- **`tools/fastrender.py` — parallel + per-shot cache, ZERO review loss** — dirty shots render concurrently; unchanged shots reuse pixel-identical segments (PSNR 51 dB vs single-pass = same source frames); final.mp4 still contains EVERY frame and Gate 6's qa.py still decodes them all (validator fails if frames_decoded ≠ duration×fps). Measured: first render ≈ single-pass (2-core box), **cache re-run 0.26s**, **surgical `--only s07` re-render ~15s** vs ~68s full. `--fresh` for delivery-grade belt-and-braces.
- **Parallel TTS** — up to 6 cues synthesized concurrently (measured **14.5×**: 16.2s → 1.1s for 6 cues), report order preserved.
- **Bundled house fonts** — Fredoka · Nunito · Playfair Display shipped in `kit/fonts/` and registered in both render backends, so headless renders never fall back to DejaVu.
- **Anti-artifact QA** — temporal grain (per-frame offset, no static dirt), CRF 17 / yuv420p / faststart encode, frame-decoded QA for drift/freezes/flashes/LUFS, flash-safety audit.
- **Lints that catch style forks** — G4 fails on >16 hardcoded hexes or >2 text elements per shot; G6 requires a **Style DNA audit** (signature move, one-red, sonic motif, ending family).
- **Sonic signatures** — each house style ships a bed + recurring motif (`style-dna.md §1`), audited per act; sound is half the identity.
- **Retro loop** — `templates/retro.md`: exactly ONE DNA growth item per film (Workflow Optimizer), so the look evolves deliberately instead of drifting.

## What changed vs the original

- **Autonomous channel production** — `SKILL.md §6`: idea → publish-package without stopping (validators = automatic checkpoints); team contracts written per gate (brief+dispatch, script, ledger, eyes-notes, publish package, verdict). **Payoff Law** (Non-Negotiable #5): entertainment alone is a Gate 1 RED; Gate 6 verifies where the takeaway lands.
- **Engagement pass (round 2, post first-film postmortem)** — **Grip Law** + mandatory `## Story Audit` (hook / Turn ≤60% / Second-20) at G2 · **Clarity Law** + per-frame darkness & all-pairs near-duplicate pixel pass in `inspect_sheet` with id-level cross-checks in sheet-notes at G4 · noir **Shadow floor** · un-scored (`pending`) rubric now fails G6. AUDIT.md round 2.
- **Channel charter** — `channel/saiki-films.md`: SaikiFilms positioning, 5-series slate with payoffs, packaging system (title/thumb/160px), cadence + growth thesis. The team's north star.

- **Style DNA instead of one overused look** — **creator signature: neo-noir** (obsidian shadow, single red accent, silhouette holds), with 3 more house candidates the agent may select per genre (`style-dna.md §1b`); all rendered side-by-side in `sampler/exports/style-candidates.png`.
- **Three voice modes** (`sparse` / `narrated` / `hybrid` / `none`) — the sparse-vs-full-narration fork is now a Gate-1 flag; one audio chain, one QA.
- **8 genre structures** scaled to 180/240/300s: story, essay, explainer, tutorial, doc, brand, silent, social.
- **6 mechanical gates**, each with a template, a validator command, and a GREEN→advance loop — quality comes from the loop, not the model's mood.
- **23 agency roles** dispatched per gate as 10-line procedures (`references/roles-and-pipeline.md`).
- **Problem audit** of the original: `PROBLEMS.md` (28 problems → fixes).

## Layout

```
auteur-film-studio/
├── SKILL.md                  # entry: non-negotiables, modes, 6 gates
├── PROBLEMS.md               # audit of the original
├── references/
│   ├── direction.md          # universal laws, mode law, 8 genre structures, framing
│   ├── style-dna.md          # THE house look (SIGNATURE) + candidates + extension rules
│   ├── voice-and-sound.md    # TTS engines, mode thresholds, score, foley, mix
│   ├── engine-and-rig.md     # kit APIs, bootstrap, render commands, tool index
│   ├── roles-and-pipeline.md # agency roster → gates, SOPs, checklists, failure loops
│   └── qa-and-delivery.md    # qa.py, rubric, thumbnail, verdict, package
├── templates/                # brief · script-{sparse,narrated,hybrid} · continuity · qa · shots.schema
├── tools/
│   ├── validate_project.py   # authoritative gate validator (RED names the fix)
│   └── inspect_sheet.py      # mechanical framing/structure flags (eyes still mandatory)
├── kit/                      # vendored Workshop engine (render, audio, tools) + new styles
└── sampler/                  # style study project (renders the candidates)
```

## Install

```bash
# Claude Code
cp -R auteur-film-studio ~/.claude/skills/auteur-film-studio
# Cursor / Codex / Qwen / OpenCode
cp -R auteur-film-studio .agents/skills/auteur-film-studio
# or reference directly: @auteur-film-studio/SKILL.md
```

## Use

> Make a 4-minute film about <idea>          → genre/mode/style picked at Gate 1, gates run to exports/
> @genre:tutorial @mode:narrated @duration:240 Make a video that teaches <skill>
> @vertical @genre:social @mode:hybrid <topic>
> @pause <idea>                              → stop after Gate 3 for a look-see

Every run: `verify_kit.py` → scaffold → brief → … → `validate_project.py --gate N` must be GREEN before advancing.

## Environment

Python 3.10+ · Node 18+ · `pip install numpy scipy pillow opencv-python-headless imageio-ffmpeg edge-tts soundfile kokoro` · `npm --prefix kit install @napi-rs/canvas --no-save` (headless 2D; Playwright optional for 3D). Everything renders offline.

## License note

`kit/` is vendored from the Workshop skill for this remaster; agency role files stay in the agency-agents clone (MIT).
