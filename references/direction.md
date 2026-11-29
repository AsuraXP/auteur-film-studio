# Direction Bible — Universal 3–5 Minute Storytelling

One pipeline, three voice modes, any genre. This file replaces the old single-style direction: structure comes from the **genre**, discipline comes from the **mode**, identity comes from the **Style DNA** (`style-dna.md`).

---

## 1. The Universal Laws (all modes)

1. **Never narrate the visible.** Words add what the frame cannot: interiority, stakes, time jumps, precision. If the image says it, the line goes.
2. **Every shot earns its place.** Cut any shot that neither advances story, reveals character, delivers information, nor sets mood — in that priority order.
3. **Audio-first timing.** Shot durations come from measured audio (`tts_report.json`), never from estimated reading speed.
4. **Breathing room is structure.** After every spoken beat: ≥ 1.2s (SPARSE/HYBRID) of visual+music payoff. Silence is where the audience thinks.
5. **One throughline.** One curiosity question, one argument, one story. Lists of disconnected facts are the enemy of 4-minute films.
6. **Continuity is law.** 180° sides, world-space `rim.dir`, prop sockets via `handPos()`, one light vector per location — locked in `production/continuity.md` before any scene code.
7. **End on an image, not a button.** Final shot is a held tableau or endCard with a poetic/implication line — never "subscribe".
8. **Payoff Law — entertainment is the vehicle, not the destination.** Before writing, state the film's ONE payoff: *"The viewer walks away with ___"* (a retellable truth, a resolved curiosity, a usable skill, an evidenced understanding). The script must place the payoff where its genre table says (`channel/saiki-films.md §2`), and Gate 6 requires pointing at the exact shot/line that delivers it. A beautiful film with nothing to keep is a rewrite, not a cut.
9. **Grip Law — facts are fuel, questions are the engine.** Every ~20 seconds something must *change* (a want, a stake, a knowledge, a frame of reference) — list those changes in the Story Audit; atmosphere alone never carries 20s. State the **Turn** (what breaks against expectation) and place it at ≤ 60% runtime. The **second-20 test**: name the question a bored viewer is still asking at 0:20 — if the script can't, the hook is broken, fix it now. Every ≥15s wordless stretch must contain a visual *event* (action / reveal / transition), not just mood.
10. **Clarity Law — no viewer should ever be lost.** Any frame that carries story information must decode in one sentence without narration (the sheet-notes viewer walk). Diagram frames sit next to the line that explains them — never isolated. A shot may be near-black or static for ≤ 3s; beyond that it needs `hold: true`, a sheet-notes justification, and a *change* it carries (light state, entrance, reveal). After every location change the next frame orients: who, where.

## 2. Mode Law (from `SKILL.md §1` — thresholds repeated here for the writer)

- **SPARSE:** ≤ 40% speech · cues 5–14 words · ≥ 30% shots wordless · beat = setup 0.8–1.8s → line → payoff 1.2–2.5s. Word budget ≈ 90–160 words per 300s.
- **NARRATED:** 70–95% speech · one VO voice · cuts on word/clause boundaries · music −9 dB under voice, never masking it · word budget ≈ 600–780 per 300s (scale linearly: ≈ 3.5–4.3 words/sec target; check against `tts_report.json`, not the estimate).
- **HYBRID:** 40–70% speech · cues ≤ 22 words · every claim followed by ≥ 1.5s silent visual proof beat · word budget ≈ 350–520 per 300s.

## 3. Genre Structures (pick at Gate 1; scale to 180/240/300s)

**Structures are frames, not formulas — the Variation Mandate:** a structure tells you which *jobs* each act performs, never what the film is *about*. Within a series, every episode changes at least two of: world/location type, recurring prop, act emphasis, ending family, tone (warm vs cold), and of course the idea itself. The brief's **novel element** field makes variation a Gate 1 requirement (channel charter §2b: fixed frame, free content — zero plots are ever prescribed).

Durations below are for **240s**; scale proportionally. Shot counts are targets, not quotas.

### 3.1 `story` — Short Narrative
| Beat | % | ~240s | Job |
|---|---|---|---|
| Hook | 0–12% | 0–29s | Establish protagonist + world + one disruption. Cold open; no title card before motion. |
| Setup | 12–35% | 29–84s | Want vs obstacle; recurring prop introduced; rules of the world shown once. |
| Turn | 35–60% | 84–144s | Complication escalates; location pivot (midpoint contrast); score shifts section. |
| Ordeal | 60–82% | 144–197s | Darkest/highest beat; extreme close-ups; SPARSE: biggest wordless run here. |
| Payoff | 82–100% | 197–240s | Return to the opening prop/location transformed; held final tableau; endCard line. |

### 3.2 `essay` — Idea Film (the old Awaken shape, generalized)
Hook (mystery in the everyday, 0–15%) → Mechanism reveal (cutaway world, 15–40%) → Breather (palette reset + wry beat, 40–55%) → Stakes (what-if escalation, 55–80%) → Twilight payoff (return to human scale, 80–100%).

### 3.3 `explainer` — How/Why
Question (0–10%) → Model/analogy (10–35%) → Walkthrough of the mechanism (35–65%) → Edge case or misconception killed (65–85%) → One-sentence takeaway + implication (85–100%). **NARRATED default.** Every VO clause needs its panel illustrating those exact words.

### 3.4 `tutorial` — Step-by-Step
Promise + end-state preview (0–8%) → Prerequisites card (8–15%) → Steps N (15–85%, one beat per step: show state → act → result) → Common failure + fix (85–93%) → Recap strip (93–100%). **NARRATED or HYBRID.** On-screen text only for values that must be read (commands, numbers).

### 3.5 `doc` — Documentary-Style
Cold open moment (0–12%) → Context (12–35%) → Evidence sequence: claim → visual proof → source line (35–70%) → Human thread returns (70–90%) → Open question (90–100%). Factual claims need `production/research.md` with established-vs-uncertain marked.

### 3.6 `brand` — Product/Company
Tension in the world without it (0–18%) → The thing arrives / idea introduced (18–45%) → It in use: three proof shots max (45–75%) → Values beat, no features list (75–90%) → Mark + one line, held (90–100%). Feature dumps are banned; three proof shots, not seven.

### 3.7 `silent` — Zero-Speech Cinematic
Pure SPARSE with no cues at all: mood arc via score sections + Foley + performance. Needs a stronger visual throughline — one prop, one transformation, one character. 36–50 shots typical.

### 3.8 `social` — Vertical-First
`@vertical`. Hook in first 1.5s (motion + conflict, not logo). 180s target but 120s acceptable. One idea only; text safe zones via `V()`; captions burned in for sound-off viewing.

## 4. Framing & Coverage Rules (Gate 4)

- **No two consecutive shots share both scale and angle.** Change ≥ 2 of: scale (establishing/medium/close/ECU), angle (eye/low/overhead/profile/silhouette), subject placement (left/center/right), dominant shape.
- **Scale curve per act:** don't plateau — a 4-minute film should move between wide and ECU at least 8 times.
- **Rule of thirds by code:** place eyes on thirds lines (`E.W*0.33/0.66`, `E.H*0.4/0.45`), leave lookroom in the facing direction.
- **Cut on motion** (or on the audio word boundary in NARRATED). Never cut mid-breath.
- **Insert shots** carry information cheaply: hands, props, screens, details — 15–25% of shots in essays/tutorials.
- **Held shots** (`"hold": true`) are punctuation: max 1 per 30s, ≥ 0.75s.

## 5. 180°, Light & Prop Continuity (Gate 3 ledger, enforced in Gate 4)

Per location, one row in `production/continuity.md`:
`location | set module | light vector rim.dir | screen sides (A left / B right) | prop socket owner | V() reflow notes`
Characters keep their screen side across every cut in a scene. `rim.dir` is world-space and identical for everyone in that room regardless of `facing`. Props attach only through `handPos(opts,'F'|'B')` — never hardcoded offsets.

## 6. Ending Library (choose one family)

1. **Return:** opening location + opening prop, changed (stories/essays).
2. **Zoom out:** human scale → world scale → tiny again, with one line of implication.
3. **Question:** held face/scene + a single unanswered question (essays/docs).
4. **Gesture:** a small physical action completes (button pressed, door closed, page turned) → hold.
Never: subscribe buttons, feature lists, "thanks for watching" cards.
