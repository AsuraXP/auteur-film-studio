# Engine, Rig & Toolkit Reference

`KIT = $SKILL_DIR/kit`. Scenes live in `<project>/scenes/` and import `/kit/engine/*.js` (resolved identically in Playwright Chromium and headless Node `@napi-rs/canvas`).

---

## 1. Environment bootstrap (Gate 1)

```bash
python3 "$KIT/tools/verify_kit.py"     # kit integrity (expect: all files clean)
python3 "$KIT/tools/doctor.py"         # python/node/deps check
# Auto-install if reported missing:
pip install numpy scipy pillow opencv-python-headless imageio-ffmpeg edge-tts soundfile
pip install kokoro            # or kokoro-onnx (female voice)
npm --prefix "$KIT" install @napi-rs/canvas --no-save   # headless 2D (no browser needed)
# optional 3D/WebGL shots: npm --prefix "$KIT" install && npx playwright install chromium
```
Renderer backends: Playwright Chromium (2D+3D primary) → Node `@napi-rs/canvas` (2D fallback). `render.mjs --backend node` forces fallback. **Middle-agent rule:** always `--preview` before a full render.

## 2. Project scaffold

```bash
python3 "$KIT/tools/new_project.py" <dir> --title "<T>" --style <style-id> --aspect <16:9|9:16> --duration <180..300>
```
Creates `config.json`, `story/shots.json`, `scenes/`, `production/`, `audio/`, `exports/`. Core config keys: `duration, fps(24), width(1920), verticalWidth(1080), style, voiceMode, captions, music.sections, loudness`.

## 3. Time & animation discipline (`draw(g, t, state, info)`)

- **`t` is shot-local seconds `0..info.dur`**; `info.globalT` is film-global. Never feed global timestamps into `key()`.
- `key(t, [[0, a], [dur, b]], ease.inOut)` · `anticipate()` before jumps · `spring()/ease.outBack` for lively settles · `shake(t, amp)` only for impacts.
- Keep characters alive during quiet beats: `breathe(pose, t)`, `autoBlink(t, seed)`, smooth `brow/browTilt/mouth/look` transitions.
- Deliberate stillness: `"hold": true` on tableaux > 0.75s (distinguishes artful holds from freezes for `qa.py`).

## 4. `rig2d.js` — MC v2 house rig (recurring characters)

`drawFigure(g, opts)` — 240-unit figure, feet at `[x,y]`:
- Transform: `x, y, s, facing(±1), kid, rot, shadow`
- Wardrobe: `coat: COATS.*`, `outfit: {top:'coat'|'cardigan'|'labcoat'|'hoodie'|'suit'|'tshirt'|'dress', shirtColor, pants, shoes, accent, head:'none'|'elder'|'ponytail'|'bun'|'curly'|'spiky'|'cap'|'beanie'|'fedora'|'headband'|'crown'}`, `glasses`, `aged`
- Light: `rim: {color, dir:[worldX, worldY], w}` — **world-space**, same for all characters in a location
- Acting: `pose` (POSES name: `stand idle talk explain point think shrug hold sit stride jump crouch …`) · `expr: neutral|joy|smile|smirk|worry|determined|angry|sad|surprised|shocked|awe|thinking|confused|sleepy` · floats `brow, browTilt, browArch, mouth, openMouth, talk, blink, look:[lx,ly], headTilt`
- Props: `prop: 'mug'|'phone'|'lantern'|'flashlight'|'clipboard'|'book'|'briefcase'|'wrench'` (auto-attached to hand socket)
- Helpers: `bigFace()` close-ups · `crowd()` · `breathe/posesAt/mixPose/walkPose/autoBlink` · `handPos(o,'F'|'B')` · `headPos()` · `jointPos()`

## 5. `core.js` essentials

- Stage: `E={W,H,fps,vertical,style,styleId,cfg,shots}` · `V(landscape, vertical)` — **wrap every layout value that differs by aspect**
- Math: `clamp lerp prog ease.* anticipate spring key localKeys rng noise shake`
- Color/draw: `S() mood('day|golden|dusk|night|storm|interiorWarm|interiorCool|studio|void') mix alpha shade rr seg poly circle ring linGrad radGrad glow veil fillRect backdrop text measure`
- Depth: `layer(g, cam, depth, fn)` — `0.25` bg · `0.6` mid · `1.0` stage · `1.25` fg; `blurLayer()`; `registerShot(id,{kind:'2d'|'3d', init?, draw})`
- `text(g, str, x, y, {size, font, weight, color, align, spacing, alpha, stroke, glow})` — typography rules live in Style DNA §1

## 6. `fx2d.js` / `ui2d.js` / `three-kit.js`

- FX: `beam lensStreak haze skyStreaks bokeh tileWall foliage hills skyline stars clouds motes rain lightning speedLines shockwave ripples flame`
- UI (use sparingly — max 2 text elements/shot): `card titleCard storyCaption dataCard compareBars timelineStrip blueprint callout dimension readout endCard(cta:false default)`
- 3D shots (`kind:'3d'`, needs Chromium): `THREE makeStage figure3D toonMat flatMat glowMat addOutline box tree orbitCam`

## 7. Styles (Style DNA §2 for the house rules)

`config.json → style` or `render.mjs --style <id>` re-grades everything: palettes per mood, ink colors, UI tokens, and post (`grade: contrast sat lift gamma gain vignette grain bloom`). House ids: `analog graphic painterly noir` (+ legacy `awaken daylight cinema noir emerald ember arctic sakura retro`). **Scenes must not hardcode hexes** — pull from `mood()`/`S()` or the style switch breaks.

## 8. Render commands

```bash
node "$KIT/render.mjs" --project <dir> --sheet --out <dir>/exports/sheet.png        # contact sheet
node "$KIT/render.mjs" --project <dir> --still <t> --out frame.png                  # single frame
node "$KIT/render.mjs" --project <dir> --preview --out <dir>/exports/preview.mp4    # half-res fast check
node "$KIT/render.mjs" --project <dir> --out <dir>/exports/final.mp4                # full master
node "$KIT/render.mjs" --project <dir> --serve --port 4173                          # live screening room
# flags: --aspect 9:16 --style <id> --backend node --w <width>
```
3–5 min films ≈ 4,300–7,200 frames: preview first, full render second. Expect minutes, not seconds.

## 9. Tool index

| Tool | Job |
|---|---|
| `tools/new_project.py` | scaffold |
| `tools/plan_timeline.py --write-shots` | silent-film shot timing skeleton |
| `tools/export_srt.py --vtt` | subtitles |
| `tools/thumbnail.py` | `--mode prompt` (AI ref) / `--mode overlay` / `--mode code` |
| `tools/qa.py` | frame-decoded QA: drift, freezes, flashes, LUFS |
| `tools/doctor.py`, `tools/verify_kit.py` | environment & integrity |
| `audio/tts.py`, `audio/music.py`, `audio/sfx.py`, `audio/mix.py` | voice, score, Foley, master |
| `$SKILL_DIR/tools/validate_project.py` | **gate validator (authoritative)** |
| `$SKILL_DIR/tools/fastrender.py` | **final render: parallel + per-shot cache (full QA still required)** |
| `$SKILL_DIR/tools/inspect_sheet.py` | mechanical framing-variety check |
