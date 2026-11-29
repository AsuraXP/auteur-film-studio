# QA, Thumbnails & Delivery

---

## 1. Frame-decoded QA (`kit/tools/qa.py`)

```bash
python3 "$KIT/tools/qa.py" --project <dir>
```
Decodes every frame (O(1) memory) → `qa/overview.jpg`, per-shot 8-frame strips `qa/sXX.jpg`, `qa/report.json`. Checks:
1. Frame/fps/duration match vs `story/shots.json` (zero A/V drift)
2. **Mode-aware speech ratio** (SPARSE ≤ 0.45 · NARRATED 0.70–0.95 · HYBRID 0.40–0.70 — validator applies your `voiceMode`)
3. Unintended freezes (≥ 0.75s without `hold: true`) and mid-shot jump spikes
4. Flash/luminance safety + integrated LUFS (±2.5 LU of target) and true peak ≤ −0.5 dBTP

## 2. Rubric (`templates/qa.md`) — score AFTER looking at frames with your own eyes

8 categories × 4 points = **32**; gate needs **≥ 26**, no category < 2, and 0 `qa.py` errors:
Story & Clarity · Visual Contrast (figure separation) · Composition & Camera · Animation & Acting · Continuity (sides, rim, props) · Voice/Music/Foley balance · Pacing & Breathing Room · Captions & Safety.

**Mechanical aids (never a substitute for eyes):**
- `node "$KIT/render.mjs" --project <dir> --sheet` → inspect `exports/sheet.png`
- `python3 "$SKILL_DIR/tools/inspect_sheet.py" <dir>` → flags repeated framing & text crowding
- `python3 "$SKILL_DIR/tools/validate_project.py" <dir> --gate 6 --final`

## 3. Thumbnail

Default = AI + code composite:
```bash
python3 "$KIT/tools/thumbnail.py" --project <dir> --mode prompt --hook "<0-3 WORDS>"
# generate high-res art with the host image tool (ref: exports/thumbnail_ref.png,
#   prompt: production/thumbnail_prompt.md) → exports/thumbnail_ai_raw.png
python3 "$KIT/tools/thumbnail.py" --project <dir> --mode overlay --in-image exports/thumbnail_ai_raw.png --hook "<0-3 WORDS>"
```
Fallbacks: `--mode code` (`@thumb:code`) or no image tool. Legibility test: readable at 160px wide (Video Optimization Specialist check). Hook = tension, not summary.

## 4. Reality Checker verdict (Gate 6 sign-off)

Append to `production/qa.md`:
```
VERDICT: NEEDS WORK | APPROVED
EVIDENCE:
- qa/report.json: errors=0 warnings=0 speech_ratio=<v> lufs=<v>
- sheet inspected: <yes, date> — notes:
- rubric: <n>/32, min category <v>
- fixes since last QA: <list or "none — first pass">
```
Default is **NEEDS WORK**. APPROVED requires the three evidence lines above, honestly filled. First implementations normally need 2–3 revision cycles — that is normal, not failure.

## 5. Delivery package (`exports/`)

| File | Source |
|---|---|
| `final.mp4` | full render (1920×1080 or 1080×1920, 24fps) |
| `preview.mp4` | half-res check (optional keep) |
| `final.srt` / `.vtt` | `export_srt.py --vtt` |
| `thumbnail.png` + `<2MB thumbnail.jpg` | thumbnail pipeline |
| `sheet.png` | contact sheet (evidence) |
| `production/metadata.md` | title, description, chapters, tags (Video Optimization Specialist) |

Naming: `<slug>-<genre>-<yyyymmdd>.mp4`. Publish matrix (verticals, crops, captions per platform) = Multi-Platform Publisher role.

## 6. Screening room (optional)

```bash
node "$KIT/serve.mjs" --project <dir> --port 4173   # binds 0.0.0.0, Range streaming + vtt + sheet
```
