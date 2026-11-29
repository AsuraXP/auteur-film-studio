# Style DNA — The House Look (locked identity)

This is the anti-repetitive core of Auteur Film Studio. The old skill's look became generic because every creator rendered the same palette. **Your films share one signature — tuned once here, enforced everywhere.**

`SIGNATURE` below is the active house style. Candidates were rendered side-by-side in `sampler/exports/style-candidates.png`. To switch: change `SIGNATURE` here **and** the `--style` default in `SKILL.md` Gate 1 / `config.json → style`. Per-film override exists only via explicit `@style:<id>`.

---

## 1. SIGNATURE (active)

```yaml
SIGNATURE: noir           # personal house default — chosen by the creator
ALSO_HOUSE: [analog, painterly, graphic]   # the agent MAY select these per film (§1b)
```

**Identity statement (say this out loud before designing a shot):**
> Neo-noir minimalism: obsidian shadow, one cold moonlight key, a single red accent that the eye follows through the film. Sparse composition — most of the frame is darkness doing the storytelling. Every frame feels lit by one window in a sleeping city.

### Shadow floor (legibility — measured at Gate 4, audited at Gate 6)
Noir is dark **by law, not unreadable by accident**: (1) any frame carrying story information keeps subject↔ground separation — rim/edge light, never fill; (2) **phone-screen test** — dim screen, dark room: if the subject vanishes, lift the rim; (3) near-black or static holds ≤3s (Clarity Law) unless `hold: true` + sheet-notes justification; (4) `inspect_sheet.py` measures per-frame ink — flagged near-empty frames get *lifted or justified*, never waved through.

### Locked parameters
| Layer | Rule |
|---|---|
| Palette | Obsidian darks (`#0b0c12` family), cool silver-blue shadows, ivory feature light, **exactly one red accent** (`#e05248`) per film — the only warm thing on screen. |
| Grade | `contrast 1.18 · sat ≤ 0.75 · vignette 0.68 · grain 0.055 · bloom 0.6` (engine enforces via style entry). |
| Light | Exactly **one hard key direction per location** (world-space `rim.dir`), motivated by a single practical (window, bulb, doorway). Slash/venetian stripes (`beam`/`seg`) encouraged; darkness fills ≥ 50% of most frames. |
| Typography | Titles: serif (`FONTS.serif`), wide `spacing ≥ 8`, spaced caps, ivory — appear sparingly. Labels/UI: `FONTS.ui` small, accent red only. **Max 2 text elements per shot.** |
| Camera | Slow-in/slow-out only (`ease.sine/inOut`), push ≤ 6% per shot. Locked-off silhouettes are house style. No whip pans; shake only on story-mandated impacts. |
| Texture | Film grain from the grade (never manual noise). Low haze (`haze()`) in light shafts; dust in beams (`motes()`). |
| Composition | Chiaroscuro rule of thirds: subject in the lit third, negative space is black. Silhouettes and profiles favored; faces in partial light. |
| Motion | Characters: `breathe()` always on, `autoBlink()` always, brows carry 70% of acting — restraint over gesture. |

### The three signature moves (use ≥ 1 per film)
1. **The one red** — a single red-accented object/word/garment guides the whole film; everything else stays desaturated.
2. **Blind-slash light** — venetian/window-stripe light cuts across a still subject at least once per act.
3. **Silhouette hold** — final tableau held ≥ 2.5s as a near-silhouette, only grain + breath moving.

### Sonic signature (half the identity — audited at Gate 6)
Every house style carries its own soundscape; the motif recurs **≥ 1× per act, only in speech gaps** (never under dense VO):

| Style | Bed (continuous) | Recurring motif |
|---|---|---|
| **noir** | tape hiss + distant low drone (ambience `hum`/`room` at −26 dB) | one muted piano note / far-off siren phrase — `chime`/`tick` family, low & rare |
| **analog** | warm projector hum + room tone | soft celesta/vibraphone 3-note phrase in every score section change |
| **painterly** | airy pad, no percussion | music-box lullaby figure (`ding`/`shimmer`, gentle) |
| **graphic** | clean sub-bass pulse | plucky synth stabs on cuts (`blip`/`pop`, quantized to cuts) |

Implementation: `music.py` sections carry the bed; motif = 1–2 precise `sfx.py` cues per act + score section moods (`voice-and-sound.md §4–5`). The QA DNA audit asks where the motif occurred — if you can't point at it, it isn't there.

## 1b. Style selection — the agent's call (creator-approved)

The creator's default is **noir**. At Gate 1 the orchestrating agent MAY select another house candidate when the genre/tone demands it — the four house styles are the brand, not a cage:

| If the film is… | Agent picks | Why |
|---|---|---|
| thriller, mystery, crime, high-stakes doc, tension pieces | **noir** (default) | house signature |
| memory pieces, emotional essays, intimate docs, brand films with warmth | **analog** | grain + halation = nostalgia |
| children's/illustrated stories, gentle emotion, dream sequences | **painterly** | soft washes = tenderness |
| tutorials, product motion, upbeat explainers, data-driven social | **graphic** | flat punch = clarity |

Rules: (1) choose at Gate 1, never mid-film; (2) write the choice **and one-line reason** into `production/brief.md` Style row; (3) legacy styles (`awaken daylight cinema emerald ember arctic sakura retro`) only on explicit user request; (4) if unsure, use **noir**.

## 2. The Candidate Library (all renderable, all on-brand)

| id | Name | Personality | Use when |
|---|---|---|---|
| `noir` | Midnight Noir | obsidian shadow, cold moonlight, red accent, tense | **SIGNATURE default** — thriller, mystery, stakes; first choice when unsure |
| `analog` | Cinematic Analog | 35mm grain, halation, teal-amber, deep vignette | memory pieces, emotional essays, warm brand films |
| `painterly` | Painterly Dusk | gouache washes, paper grain, dreamy bloom, soft contrast | illustrated/children's stories, gentle emotion, dreams |
| `graphic` | Bold Graphic | cobalt+coral blocks, flat, punchy, near-zero grain | tutorials, product motion, upbeat explainers, data social |
| `awaken`,`daylight`,`cinema`,`emerald`,`ember`,`arctic`,`sakura`,`retro` | legacy palettes | available but **not house** — use only on explicit request |

Style switching is free and deterministic: `config.json → style` (or `--style` on render) re-grades every mood, palette, UI color, and post effect. Scenes must pull colors from `mood()`/`S()` — hardcoding hexes in scenes is a Gate 4 defect.

## 3. Anti-Repertoire Rules (how we stay unmistakable AND fresh)

1. The signature fixes **look**, not **content** — vary locations, palettes-of-story (moods), prop choices, and structure every film.
2. Never reuse another creator's signature scene shapes (the "figure at twilight balcony with skyStreaks" ending is banned as a default).
3. One house style per film. Mixed styles = Gate 6 auto-fail.
4. New signature moves are added here after each film's retro — the DNA grows, the parameters don't drift silently.

## 4. Extending the kit's look (generative, allowed)

- New **palette/style**: add an entry to `kit/engine/styles.js → STYLES` (copy an existing block; keep `grade` + `moods` complete), then reference its id.
- New **effect**: new module under `kit/engine/` (e.g. `filmfx.js`), imported by scenes — never edit `core.js`/`rig2d.js` signatures.
- New **type treatment**: wrap `text()` calls in a small `scenes/type.js` helper so the DNA's typography rules live in one place.
