# Example Film Package — "THE SEVENTH-FLOOR WINDOW"

The best-fit first production for this skill: a **noir micro-thriller** that showcases every
machinery of Auteur Film Studio — signature style, sparse voice, sonic identity, one-red continuity —
with zero dialogue-heavy risk. This document is what Gates 1–3 deliver *before a single frame renders*.

---

## 1. Concept Card (Gate 1 — Brief & Mode Lock)

| Field | Value |
|---|---|
| Title | The Seventh-Floor Window |
| Genre | `story` (micro-thriller) |
| Voice mode | `sparse` — locked |
| Duration | 180s (3:00) · 16:9 · 24fps |
| Style | `noir` (SIGNATURE default — no override needed) |
| Throughline | *A woman who watches the same window every night discovers the window is watching back.* |
| Ending family | `return` + `gesture` (the loop closes; the last action is a light switching on) |
| Cast | **Mara** (MC v2, charcoal coat, silent except one line) · **Narrator** = `christopher` (edge-tts, deep noir voice) · one `af_heart` line as Mara |
| Success criteria | speech_ratio ≤ 0.40 · rubric ≥ 26/32 · hook lands by 0:15 · one-red visible in ≥ 4 shots |

**Dispatch:** Studio Producer (G1) · Content Creator + Visual Storyteller (G2–3) · Focus Music Architect (G3) · Brand Guardian (G4) · Reality Checker (G6).

---

## 2. The Story (one paragraph)

Every night at 11:58, Mara sets a red cup on her sill and watches the seventh-floor window across
the street — the neighbor's lamp, the plant, the passing silhouette: a ritual she knows by heart.
On night forty-seven the light clicks on at 3:12 a.m., and the figure inside isn't doing the routine —
it's facing *her* window. She crosses the empty street, climbs to the seventh floor, finds the door
open and the room bare: no furniture, just a wall of notes sketching her own window — the red cup in
every one. She looks up. Across the street, her old window lights up, and a new silhouette takes her place.

---

## 3. Script — SPARSE mode (Gate 2 approved artifact)

**Word budget check: 75 words total (band 55–100 @180s) · 11 cues ≤ 8 words each (cap 14) · 24/35 shots wordless (69% ≥ 30%) · est. speech ratio ≈ 16% (≤ 40%)**

Cue pattern everywhere: *Visual Setup (0.8–1.6s quiet) → Line → Visual Payoff (≥1.2s quiet).*

| # | Act | Shot · what we SEE | Cue (if any) |
|---|-----|-------------------|--------------|
| s01 | I | Night street canyon from height — rain-slick road, one lit seventh-floor window. Slow push. | — |
| s02 | I | Dark room. Mara enters frame carrying **the red cup** — the film's only color. | — |
| s03 | I | Push toward the opposite window through her frame. | *"Night forty-seven. The window opposite burns."* |
| s04 | I | Close-up: her face cut by venetian **blind-slash light**; eyes reflect the distant window. | — |
| s05 | I | Across: the silhouette's routine — passes the window, waters the plant. | — |
| s06 | I | Her hand sets the red cup on the sill (locked to `handPos` socket). | — |
| s07 | I | Insert: clock reads 11:58 — the ritual's hour (`tick` Foley). | — |
| s08 | I | Two-shot geography without cutting: her left window / his right window, dark street between. | *"She knew his hours better than her own."* |
| s09 | I | Wide hold: two lit windows, one black canyon of street (7s tableau). | — |
| s10 | I | His lamp dies; she dims hers. Ritual complete. | — |
| s11 | II | She startles awake — **the window opposite CLICKS on** (sudden practical light). | — |
| s12 | II | Clock: **3:12** (`chime` accent). | — |
| s13 | II | Push past her shoulder toward the lit window. | *"The light clicked on at three-twelve."* |
| s14 | II | The silhouette: not walking, not watering — **standing still**. | — |
| s15 | II | It turns. Not to the room — **to her window**. The gaze crosses the street. | — |
| s16 | II | Cut to her (180° held): the angle of its head is wrong. | *"It faced her window. Not the room."* |
| s17 | II | `bigFace`: worry — brows carry the whole performance (`heartbeat` under). | — |
| s18 | II | She leans from the sill, grip tightening. | *"Someone is standing where I usually stand."* (Mara) |
| s19 | II | She grabs her coat (socket prop); **the red cup stays behind on the sill**. | — |
| s20 | II | Stairwell: door slam; striped rail-shadows climb with her (speed of cut = panic). | — |
| s21 | II | Empty street crossing — footsteps, rain, her small figure in the headlight slash. | *"The street had never felt this long."* |
| s22 | II | Lobby: single overhead bulb, **venetian slash** across bare walls, buzzer panel dark. | — |
| s23 | III | Seventh-floor climb — silhouette broken by railings (`footstep` echo). | — |
| s24 | III | Corridor: one door ajar, a blade of light across the floorboards. | — |
| s25 | III | The opening: slow, wide, her hand on the door. | *"Seventh floor. The door stood open."* |
| s26 | III | Room reveal (6s): bare boards, no furniture, the window at the far end. | — |
| s27 | III | Pan along the wall. | *"No furniture. Only a window. And notes."* |
| s28 | III | The sill: binocular rest, and a wall of pinned sketches facing the window (6s). | — |
| s29 | III | Insert: every sketch is **her window — the red cup in each one** (the one-red payoff). | — |
| s30 | III | Her face in the sketch-light. | *"Every note was of her window."* |
| s31 | III | She looks up from the notes **through his window across the street**: | — |
| s32 | III | — her old window, dark. Then: | *"Across the street, a new light blinked awake."* |
| s33 | III | POV from the seventh floor: her room glows; a silhouette rises in her place (6s). | — |
| s34 | III | The figure picks up something red on the sill. | *"Someone had begun counting her, too."* |
| s35 | III | Final **silhouette hold** (7s): her face in one last blind-slash → slow pull to the wide — two lit windows, red glint across. Grain breathes. Hold. Cut to black. | — |

**`audio/cues.json` (exactly as Gate 2 writes it):**
```json
[
  { "id": "s03", "voice": "christopher", "text": "Night forty-seven. The window opposite burns." },
  { "id": "s08", "voice": "christopher", "text": "She knew his hours better than her own." },
  { "id": "s13", "voice": "christopher", "text": "The light clicked on at three-twelve." },
  { "id": "s16", "voice": "christopher", "text": "It faced her window. Not the room." },
  { "id": "s18", "voice": "af_heart",     "text": "Someone is standing where I usually stand." },
  { "id": "s21", "voice": "christopher",  "text": "The street had never felt this long." },
  { "id": "s25", "voice": "christopher",  "text": "Seventh floor. The door stood open." },
  { "id": "s27", "voice": "christopher",  "text": "No furniture. Only a window. And notes." },
  { "id": "s30", "voice": "christopher",  "text": "Every note was of her window." },
  { "id": "s32", "voice": "christopher",  "text": "Across the street, a new light blinked awake." },
  { "id": "s34", "voice": "christopher",  "text": "Someone had begun counting her, too." }
]
```

---

## 4. Audio Plan (Gate 3)

**Score arc** (`music.sections`, procedural, −14 LUFS master):
`somber` 0s (−15.5) → `curious` 51s (−15.0) → `tense` 105s (−15.0) → `somber` 155s (−14.5, the loop re-closes, one shade colder).

**Sonic signature (noir DNA):** tape-hiss-style `hum` bed at −26 dB in interiors · **muted-piano motif = one low `chime` after each act's first cue** (3 statements total: after s03, s13, s30 — in speech gaps only).

**Ambience:** `room` (her flat) · `rain` (street/crossing) · `hum` (lobby/corridor — building asleep).
**Foley highlights:** clock `tick` (s07) · `chime` 3:12 (s12) · coat `swish` (s19) · `hit` door (s20) · `footstep` run (s20–23) · `heartbeat` under s14–17 · `boom` none — the film never shouts.

---

## 5. How It LOOKS (Style DNA application — Gate 4 design rules)

Every frame is obsidian doing the storytelling: **≥ 50% of most frames is darkness**, one hard
silver-blue key per location (world-space `rim.dir`, one per room), ivory highlights, and **exactly
one red — Mara's cup** — the only warm object the eye can find: on her sill (s02, s06, s19), in the
sketches (s29), and finally lifted by the new silhouette across the street (s34) — the red *transfers
ownership* at the end. That's the film's visual thesis in a single prop.

- **Signature moves used:** *The one red* (5 appearances) · *Blind-slash light* (s04, s22, s35 — once per act) · *Silhouette hold* (s35, 7s: only grain + breath move).
- **Grade:** `contrast 1.18 · sat ≤ 0.75 · vignette 0.68 · grain 0.055` — faces emerge from shadow, never fully lit.
- **Camera:** slow pushes ≤ 6% per shot, `ease.sine` only; three held tableaux (s09, s26, s35). No shake anywhere — the panic lives in *cut rhythm*, not camera wobble (Growth: cutting tightens 5.5s → 4s across Act II).
- **Typography:** one text element only — spaced serif caps `THE SEVENTH-FLOOR WINDOW` over s01, fading before s02. No endcard text; the loop IS the ending.
- **Characters:** Mara via MC v2 (`breathe`+`autoBlink` always, brows carry everything — s17 is a full performance in `bigFace`); the watcher is always **silhouette** (never detailed — the unknown must stay unknown).

## 6. Continuity Ledger (Gate 3, locked before coding)

| Location | Set module | Light vector | Screen sides | Props |
|---|---|---|---|---|
| Mara's room (A) | `sets/roomA.js` | key from street window `[-1, -0.3]` | Mara LEFT, opposite window RIGHT of frame | **red cup** → `handPos(o,'F')`; coat at s19 |
| Street (B) | `sets/street.js` | sodium slash `[0.6, -0.5]` | Mara crosses L→R only | — |
| Seventh floor (C) | `sets/floor7.js` | corridor bulb `[0, -1]`, door spill from RIGHT | Mara enters LEFT; window faces A | sketches wall; binocular rest |

180°: Mara is left-of-frame whenever she watches; the *watched* is right. s31–33 invert the geography **deliberately** (she now occupies *his* side) — the violation is the twist, recorded here so QA knows it's intentional.

---

## 7. What the Viewer Experiences (the actual film, in prose)

**0:00–0:51 — The Ritual.** Rain-slicked canyon, one warm window in a wall of black. We meet Mara
and the one red thing she owns. The narrator speaks three times and shuts up; the rest is breath,
footsteps, a ticking clock. By the second minute you understand the ritual without anyone explaining it.
Two windows glow across a dark gap — *this is normal, this is warm, this is wrong to care about.*

**0:51–1:46 — The Turn.** The light snaps on at 3:12 and the film's temperature drops. The score
section shifts to `tense`; the cuts accelerate; a heartbeat sits under four straight wordless shots
where a silhouette does nothing but *face her*. Her single spoken line lands like a slap because the
film has been quiet for a minute. She runs — and the street has never felt longer.

**1:46–3:00 — The Loop.** The corridor, the open door, the bare room: the film exhales into stillness
(6–7s shots return). The reveal needs no words — a wall of sketches of *her* window, the red cup in
every one. Then the gut-punch: light on in her old room, a silhouette rising in her place, and the
final gesture — the figure picks up the red cup. The last image is her own composition from Shot 9,
now inverted: two lit windows, one of them *hers being watched*. Pull to black on a 7-second held
silhouette. The piano motif plays its third and coldest statement.

**Tone:** *Rear Window* meets a Lars Meyer short — patient, elegant, 0 jump scares, one idea:
**the watcher becomes the watched.**

---

## 8. Production Walkthrough (what the machine does with this package)

| Gate | Action (exact commands) | Est. time |
|---|---|---|
| G1 | `new_project.py … --style noir --duration 180 --mode sparse` → brief filled (above) → `validate --gate 1` | ~2 min |
| G2 | script approved → `cues.json` → `tts.py` (parallel, christopher+af_heart) → pacing check → `validate --gate 2` | ~3 min |
| G3 | 35 shots from measured audio durations → continuity ledger → score sections → `validate --gate 3` | ~10 min |
| G4 | `scenes/` code (roomA/street/floor7 sets, Mara rig, notes-wall insert, blind-slash FX) → `--sheet` → eyes + `inspect_sheet.py` → `validate --gate 4` | ~20–40 min |
| G5 | `mix.py` (−14 LUFS) → preview **only if** motion changed → `fastrender.py` (parallel + cache) → srt + thumbnail (`hook: "WHO IS WATCHING?"`, red-on-black) | first: ~10–20 min · revisions: seconds (`--only sXX`) |
| G6 | `qa.py` decodes all 4,320 frames → rubric + DNA audit → Reality Checker verdict → `validate --gate 6 --final` | ~3–5 min |

**Deliverables:** `final.mp4` (1920×1080) · `final.srt` · `thumbnail.png/jpg` · `sheet.png` · `metadata.md`
(title: *"The Seventh-Floor Window — a noir short"*; description opens with the loop question).

---

## 9. Why THIS is the skill's best foot forward

1. **Zero weaknesses exposed:** no crowd shots, no dialogue acting, no daylight palette, no data cards — every frame plays to the noir signature.
2. **The continuity system gets one clean test** (3 locations, 180°, one prop socket) without overwhelming a first run.
3. **Iteration is cheap:** fix a shot → `fastrender --only sXX` in seconds; QA still reviews all 4,320 frames.
4. **It's a demo reel of the DNA:** grain, blind-slash, the one-red transfer, sonic motif ×3, silhouette hold — a viewer who sees one frame knows whose film it is.
