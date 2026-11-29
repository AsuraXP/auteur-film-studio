#!/usr/bin/env python3
"""Auteur Film Studio — gate validator (authoritative pass/fail for middle agents).

Usage:
  python3 validate_project.py <project_dir> --gate 1..6 [--final]

Design rules:
  * Every failure names the exact file/field to fix, then how.
  * Mode-aware thresholds (sparse | narrated | hybrid | none) from config.json.
  * Exit 0 = all green for that gate. Exit 1 = red (fix and re-run).
  * Missing prerequisites are RED with instructions, never silent skips
    (gate 5 media probes degrade to warnings only if no probe backend exists).
"""
import argparse, json, os, re, sys, subprocess, shutil

# ---------- thresholds ----------
DUR_MIN, DUR_MAX = 180.0, 300.0
MODE_BANDS = {          # speech_ratio inclusive bands
    "sparse":   (0.00, 0.40),
    "narrated": (0.70, 0.95),
    "hybrid":   (0.40, 0.70),
    "none":     (0.00, 0.00),
}
WORD_CAP = {"sparse": 14, "hybrid": 22, "narrated": 999, "none": 0}
WORDLESS_MIN = {"sparse": 0.30, "hybrid": 0.15, "narrated": 0.0, "none": 1.0}
WORD_BUDGET_300 = {"sparse": (90, 160), "narrated": (600, 780), "hybrid": (350, 520), "none": (0, 0)}
SHOT_COUNT_240 = {"sparse": (36, 55), "narrated": (45, 75), "hybrid": (40, 65), "none": (36, 55)}
MUSIC_SECTIONS = (3, 5)
RUBRIC_MIN = 26

errors, warnings = [], []

def err(gate, msg, fix=None):
    errors.append(f"[G{gate}] {msg}" + (f"\n        FIX: {fix}" if fix else ""))

def warn(gate, msg):
    warnings.append(f"[G{gate}] {msg}")

def load_json(path, gate, what):
    if not os.path.exists(path):
        err(gate, f"missing {what}: {path}", f"create it (template in $SKILL_DIR/templates/)")
        return None
    try:
        with open(path) as f:
            return json.load(f)
    except Exception as e:
        err(gate, f"invalid JSON in {path}: {e}", "fix the JSON syntax")
        return None

def read(path):
    try:
        with open(path) as f:
            return f.read()
    except Exception:
        return ""

def probe_duration(path):
    """Return video duration seconds or None."""
    try:
        import cv2
        cap = cv2.VideoCapture(path)
        if cap.isOpened():
            n = cap.get(cv2.CAP_PROP_FRAME_COUNT)
            fps = cap.get(cv2.CAP_PROP_FPS)
            cap.release()
            if n > 0 and fps > 0:
                return n / fps
    except Exception:
        pass
    for cmd in (["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                 "-of", "csv=p=0", path],
                ["ffmpeg", "-i", path]):
        if shutil.which(cmd[0]):
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                if cmd[0] == "ffprobe":
                    return float(r.stdout.strip())
                m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", r.stderr)
                if m:
                    h, mnt, s = m.groups()
                    return int(h) * 3600 + int(mnt) * 60 + float(s)
            except Exception:
                continue
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--gate", type=int, required=True, choices=range(1, 7))
    ap.add_argument("--final", action="store_true")
    a = ap.parse_args()
    P = os.path.abspath(a.project)
    G = a.gate

    cfg = load_json(os.path.join(P, "config.json"), 1, "project config")
    if cfg is None:
        return report(G)
    mode = (cfg.get("voiceMode") or "sparse").lower()
    if mode not in MODE_BANDS:
        mode = "sparse"
    dur = float(cfg.get("duration") or 0)
    style = cfg.get("style") or ""

    # ---------------- G1: brief & mode lock ----------------
    if G == 1:
        if not (DUR_MIN <= dur <= DUR_MAX):
            err(1, f"duration {dur}s outside 180-300s", "set config.json duration to 180..300 (or @duration tag)")
        if not style:
            err(1, "config.json style missing", "set style to a house id (style-dna.md §2), e.g. 'noir' (signature)")
        if str(cfg.get("voiceMode") or "").strip().lower() not in MODE_BANDS:
            err(1, f"voiceMode '{cfg.get('voiceMode')}' missing/invalid", "set config.json voiceMode: sparse|narrated|hybrid|none (locked at Gate 1)")
        brief = os.path.join(P, "production", "brief.md")
        if not os.path.exists(brief):
            err(1, "missing production/brief.md", "copy $TPL/brief.md and fill every field")
        else:
            b = read(brief)
            for field in ("Genre", "Voice mode", "Duration", "Style", "Throughline", "Payoff", "Novel element"):
                if field.lower() not in b.lower():
                    err(1, f"brief.md missing section '{field}'", "fill the brief template completely")
            for label, pat in (
                ("Payoff", r"(?i)walks away with[:\s|*_]*([^\n|]+)"),
                ("Novel element", r"(?i)novel element[:\s|*_|*]*([^\n|]+)"),
            ):
                m = re.search(pat, b)
                if m:
                    val = m.group(1).strip()
                    if len(val) < 8 or val.startswith("(") or val.startswith("_"):
                        err(1, f"brief {label} field is empty/template text",
                            "Payoff = one concrete takeaway (Non-Negotiable #5); Novel element = one thing no previous Saiki film did (Creative Contract)"
                            if label == "Payoff" else
                            "state one genuinely new element — creativity is a required field (channel charter §2b)")
        for sub in ("scenes", "story", "production", "exports"):
            if not os.path.isdir(os.path.join(P, sub)):
                err(1, f"missing project dir {sub}/", "re-run new_project.py scaffold")

    # ---------------- G2: script & voice ----------------
    if G == 2:
        script = os.path.join(P, "production", "script.md")
        if not os.path.exists(script):
            err(2, "missing production/script.md", "write script from $TPL/script-<mode>.md")
        else:
            # word budget counts the script, not the Story Audit block
            words = len(re.findall(r"[A-Za-z0-9']+",
                                   re.split(r"(?im)^#+\s*Story Audit", read(script))[0]))
            lo, hi = WORD_BUDGET_300[mode]
            if lo:
                scaled_lo = int(lo * dur / 300); scaled_hi = int(hi * dur / 300)
                if words < scaled_lo * 0.6 or words > scaled_hi * 1.4:
                    err(2, f"script has ~{words} words; mode={mode} expects ~{scaled_lo}-{scaled_hi} at {dur:.0f}s",
                        "expand/cut the script to the mode word budget (direction.md §2)")
            # Story Audit (Grip Law): hook, turn position, second-20 question
            sc = read(script)
            m_aud = re.search(r"(?im)^#+\s*Story Audit", sc)
            if not m_aud:
                err(2, "script.md has no '## Story Audit' section",
                    "fill the Story Audit block from $TPL/script-<mode>.md (Grip Law, direction.md)")
            else:
                aud = sc[m_aud.start():]

                def _aud(key):
                    m = re.search(rf"(?im)^[-*]\s*\*\*{key}[^*]*\*\*:?\s*(.+)$", aud)
                    return m.group(1).strip() if m else None

                hook = _aud("Hook")
                if not hook or hook.startswith(("(", "_")) or len(hook) < 15:
                    err(2, "Story Audit: Hook line missing or template text",
                        "quote the actual opening line (it must land ≤0:15)")
                mt = re.search(r"(?i)turn[^0-9%]{0,40}(\d{1,3})\s*%", aud)
                if not mt:
                    err(2, "Story Audit: no 'Turn @ __%' entry",
                        "name the turn (what changes against expectation) and its position (direction.md Grip Law)")
                elif int(mt.group(1)) > 60:
                    err(2, f"Story Audit: turn at {mt.group(1)}% > 60% — a late turn means a slow middle",
                        "place the turn ≤60% runtime, or add an earlier escalation")
                s20 = _aud("Second-20")
                if not s20 or s20.startswith(("(", "_")):
                    err(2, "Story Audit: Second-20 question missing",
                        "name the question still open at 0:20 — if there is none, the hook failed (rewrite)")
        cap = WORD_CAP[mode]
        if mode != "none":
            cues_path = os.path.join(P, "audio", "cues.json")
            cues = load_json(cues_path, 2, "voice cues")
            if cues is not None:
                if not isinstance(cues, list) or not cues:
                    err(2, "cues.json must be a non-empty array", "author cues per $REFS/voice-and-sound.md §1")
                else:
                    for c in cues:
                        wc = len(re.findall(r"[A-Za-z0-9']+", str(c.get("text", ""))))
                        if wc > cap:
                            err(2, f"cue '{c.get('id')}' has {wc} words (cap {cap})",
                                "trim to one sharp thought; split with a silent beat")
            rep_path = os.path.join(P, "audio", "tts_report.json")
            rep = load_json(rep_path, 2, "tts_report (run tts.py first)")
            if rep is not None:
                for le in rep.get("errors", []):
                    err(2, f"cue '{le.get('id')}' synthesis failed: {le.get('error')}",
                        "run doctor.py and install the missing engine (e.g. pip install kokoro soundfile), or change that voice in cues.json, then re-run tts.py")
                for ln in rep.get("lines", []):
                    if ln.get("fallback"):
                        warn(2, f"[{ln.get('id')}] voice fallback: {ln['fallback']} — surface this substitution to the creator; never ship a silently swapped voice")
                ratio = float(rep.get("estimated_speech_ratio", rep.get("speech_ratio", -1)))
                lo, hi = MODE_BANDS[mode]
                if ratio < 0:
                    warn(2, "tts_report has no speech ratio field — check tts.py output")
                elif not (lo - 0.02 <= ratio <= hi + 0.02):
                    err(2, f"speech_ratio {ratio:.3f} outside {mode} band [{lo},{hi}]",
                        "trim or expand cues, re-run tts.py, re-run this validator")
                for line in rep.get("warnings", []) + rep.get("pacing_warnings", []):
                    err(2, f"tts pacing warning: {line}", "shorten that cue and re-run tts.py")
        else:
            tl = os.path.join(P, "story", "shots.json")
            if not os.path.exists(tl):
                err(2, "silent mode needs story/shots.json", "run plan_timeline.py --write-shots")

    # ---------------- G3: storyboard & score ----------------
    if G == 3:
        shots_doc = load_json(os.path.join(P, "story", "shots.json"), 3, "shots.json")
        cont = os.path.join(P, "production", "continuity.md")
        if not os.path.exists(cont) or len(read(cont).strip()) < 80:
            err(3, "production/continuity.md missing/too thin", "fill $TPL/continuity.md (one row per location)")
        if shots_doc is not None:
            shots = shots_doc.get("shots", [])
            if not shots:
                err(3, "shots.json has no shots", "build the beat map from real audio durations")
            else:
                total = sum(float(s.get("dur", 0)) for s in shots)
                if abs(total - dur) > 2.0:
                    err(3, f"shots total {total:.1f}s != config duration {dur:.1f}s",
                        "add/trim shots so they cover the film exactly")
                n = len(shots); scale = dur / 240.0
                lo, hi = SHOT_COUNT_240[mode]
                lo_s, hi_s = max(8, int(lo * scale)), int(hi * scale)
                if not (lo_s <= n <= hi_s):
                    err(3, f"{n} shots outside {mode} band [{lo_s},{hi_s}] for {dur:.0f}s",
                        "merge filler shots or split dense beats (direction.md §3)")
                wordless = [s for s in shots if not s.get("speaker") and not s.get("caption")]
                wmin = WORDLESS_MIN[mode]
                if shots and len(wordless) / len(shots) < wmin - 0.001 and mode in ("sparse", "hybrid"):
                    err(3, f"wordless shots {len(wordless)}/{n} < {int(wmin*100)}% required for {mode}",
                        "remove captions/speakers from visual beats or cut lines")
                for s in shots:
                    if float(s.get("dur", 0)) <= 0:
                        err(3, f"shot {s.get('id')} has dur<=0", "set measured duration")
                    if not s.get("ambience") and mode != "none":
                        warn(3, f"shot {s.get('id')} has no ambience (room-tone continuity)")
        music = (cfg.get("music") or {}).get("sections") or []
        if not (MUSIC_SECTIONS[0] <= len(music) <= MUSIC_SECTIONS[1]):
            err(3, f"music.sections has {len(music)} entries (need {MUSIC_SECTIONS[0]}-{MUSIC_SECTIONS[1]})",
                "design a 3-5 section score arc across the full runtime (voice-and-sound.md §4)")

    # ---------------- G4: scenes & sheet ----------------
    if G == 4:
        idx = os.path.join(P, "scenes", "index.js")
        if not os.path.exists(idx):
            err(4, "missing scenes/index.js", "create scene entry that imports shots (engine-and-rig.md §5)")
        else:
            code = read(idx)
            for s in os.listdir(os.path.join(P, "scenes")):
                if s.endswith(".js"):
                    code += read(os.path.join(P, "scenes", s))
            reg = len(re.findall(r"registerShot\s*\(", code))
            shots_doc = load_json(os.path.join(P, "story", "shots.json"), 4, "shots.json")
            n = len((shots_doc or {}).get("shots", []))
            if n and reg < n:
                err(4, f"only {reg} registerShot() calls for {n} shots",
                    "implement every shot id in shots.json")
            if re.search(r"key\(\s*info\.globalT|key\(\s*globalT", code):
                err(4, "scene code passes global time into key()", "use shot-local t only (engine-and-rig.md §3)")
            # Style-fork lint: hardcoded hexes bypass the style switch (style-dna §2/§4)
            hexes = set(re.findall(r"['\"]#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})['\"]", code))
            if len(hexes) > 16:
                err(4, f"{len(hexes)} distinct hardcoded hex colors in scenes/ — palette fork risk",
                    "pull colors from mood()/S()/COATS so the house style grades the film (engine-and-rig §7)")
            elif len(hexes) > 10:
                warn(4, f"{len(hexes)} distinct hex literals in scenes/ — prefer mood()/S() over hexes")
            # Text budget: max 2 text/card elements per shot (Style DNA typography)
            parts = re.split(r"(registerShot\s*\(\s*['\"][^'\"]+['\"])", code)
            for i in range(1, len(parts), 2):
                sid_m = re.search(r"['\"]([^'\"]+)['\"]", parts[i])
                sid = sid_m.group(1) if sid_m else f"block{i//2}"
                body = parts[i + 1] if i + 1 < len(parts) else ""
                n_txt = len(re.findall(r"\b(?:text|titleCard|endCard|storyCaption|callout|readout|dimension|card)\s*\(", body))
                if n_txt >= 3:
                    err(4, f"shot {sid} has {n_txt} text/card elements (max 2 per shot)",
                        "cut to <=2 text elements — let the frame speak (Style DNA typography)")
        sheet = os.path.join(P, "exports", "sheet.png")
        if not os.path.exists(sheet):
            err(4, "missing exports/sheet.png", "run: node $KIT/render.mjs --project <p> --sheet")
        # eyes-mandatory marker: sheet notes must exist by G4 inspection note
        notes = os.path.join(P, "production", "sheet-notes.md")
        if not os.path.exists(notes):
            err(4, "missing production/sheet-notes.md (your eyes on the sheet)",
                "open exports/sheet.png, write 3-6 bullets of what you SAW (framing, overlaps, contrast)")
        # pixel pass report: near-empty frames + near-duplicate pairs must be answered
        irep = load_json(os.path.join(P, "production", "inspect_report.json"), 4,
                         "inspect_report (run inspect_sheet.py after rendering the sheet)")
        if irep is not None:
            if not irep.get("pixel_pass"):
                err(4, "inspect_report has no pixel pass: " + str(irep.get("pixel_reason", "")),
                    "pip install pillow numpy (doctor.py), then re-run inspect_sheet.py")
            else:
                notes_txt = read(notes) if os.path.exists(notes) else ""
                for e in (irep.get("empty") or [])[:12]:
                    if e.get("id") not in notes_txt:
                        err(4, f"near-empty frame {e.get('id')} (ink {e.get('ink')}%, p95 {e.get('p95')}) not discussed in sheet-notes",
                            "reader sees near-black here — add subject/rim/motion or justify it in sheet-notes (Clarity Law)")
                for pr in (irep.get("pairs") or [])[:20]:
                    if pr.get("a") not in notes_txt or pr.get("b") not in notes_txt:
                        err(4, f"near-duplicate shots {pr.get('a')}~{pr.get('b')} (sim {pr.get('sim')}) not discussed in sheet-notes",
                            "vary framing/prop/light between them, or name BOTH ids in sheet-notes with what CHANGES (Variation Mandate)")

    # ---------------- G5: mix, render, package ----------------
    if G == 5:
        mix = load_json(os.path.join(P, "build", "mix_stats.json"), 5, "mix stats (run mix.py)")
        if mix is not None:
            lufs = mix.get("integrated_lufs", mix.get("lufs"))
            target = float(cfg.get("loudness", -14.0))
            if lufs is not None and abs(float(lufs) - target) > 2.5:
                err(5, f"loudness {lufs} LUFS vs target {target} (±2.5 allowed)", "re-run mix.py two-pass")
        final = os.path.join(P, "exports", "final.mp4")
        if not os.path.exists(final):
            err(5, "missing exports/final.mp4", "run full render (SKILL.md Gate 5 step 3)")
        else:
            d = probe_duration(final)
            if d is None:
                warn(5, "could not probe final.mp4 duration (no ffprobe/ffmpeg/cv2) — verify manually")
            elif abs(d - dur) > 2.0:
                err(5, f"final.mp4 is {d:.1f}s vs config {dur:.1f}s", "shots/config drift — re-check shots.json + re-render")
        srt = [f for f in (os.path.join(P, "exports", "final.srt"), os.path.join(P, "exports", "final.vtt"))
               if os.path.exists(f)]
        if mode != "none" and not srt:
            err(5, "no subtitles in exports/", "run export_srt.py --vtt")
        if not (os.path.exists(os.path.join(P, "exports", "thumbnail.png"))
                or os.path.exists(os.path.join(P, "exports", "thumbnail.jpg"))):
            err(5, "no thumbnail in exports/", "run thumbnail.py (qa-and-delivery.md §3)")
        if not os.path.exists(os.path.join(P, "production", "publish-package.md")):
            warn(5, "production/publish-package.md missing — channel runs need it ($TPL/publish-package.md)")

    # ---------------- G6: QA & sign-off ----------------
    if G == 6:
        rep = load_json(os.path.join(P, "qa", "report.json"), 6, "qa/report.json (run qa.py)")
        if rep is not None:
            def _cnt(v):
                if isinstance(v, list):
                    return len(v)
                try:
                    return int(v)
                except (TypeError, ValueError):
                    return -1
            e = _cnt(rep.get("errors", rep.get("error_count")))
            w = _cnt(rep.get("warnings", rep.get("warning_count")))
            if e != 0 or w != 0:
                err(6, f"qa.py reports errors={e} warnings={w}", "fix each item in report.json, re-run qa.py")
            if str(rep.get("status", "")).lower() == "fail":
                err(6, "qa/report.json status=fail", "resolve every error in report.json, re-run qa.py")
            # Full-review guarantee: qa must have decoded (nearly) EVERY final frame
            fd = rep.get("frames_decoded")
            if fd is not None:
                exp_frames = round(dur * float(cfg.get("fps", 24)))
                if abs(int(fd) - exp_frames) > 1:
                    err(6, f"qa decoded {fd} frames but the film has ~{exp_frames} (duration x fps)",
                        "run qa.py against the FINAL exports/final.mp4 — partial reviews are not reviews")
            vd, ed = rep.get("duration_sec"), rep.get("expected_duration_sec")
            if vd is not None and ed is not None and abs(float(vd) - float(ed)) > 0.5:
                err(6, f"qa duration {vd}s != expected {ed}s", "A/V drift — re-check shots.json, re-render, re-run qa.py")
            ratio = rep.get("speech_ratio", None)
            if ratio is not None and mode != "none":
                lo, hi = MODE_BANDS[mode]
                if not (lo - 0.02 <= float(ratio) <= hi + 0.02):
                    err(6, f"qa speech_ratio {ratio} outside {mode} band [{lo},{hi}]", "script/mix mismatch — revisit G2")
        qa_md = os.path.join(P, "production", "qa.md")
        if not os.path.exists(qa_md):
            err(6, "missing production/qa.md", "score $TPL/qa.md after inspecting frames")
        else:
            q = read(qa_md)
            m = re.search(r"(?i)total\**\s*\|?\s*\**(\d{1,2})\s*/\s*32", q)
            if not m:
                m = re.search(r"(?i)rubric[^0-9]{0,20}(\d{1,2})\s*/\s*32", q)
            if not m:
                err(6, "qa.md has no rubric total n/32", "score all 8 categories (templates/qa.md)")
            elif int(m.group(1)) < RUBRIC_MIN:
                err(6, f"rubric {m.group(1)}/32 below {RUBRIC_MIN}", "fix lowest categories, re-inspect, re-score")
            if not re.search(r"(?i)verdict\**\s*:?\s*`?(APPROVED|NEEDS WORK)", q):
                err(6, "qa.md missing VERDICT line", "Reality Checker fills NEEDS WORK/APPROVED with evidence")
            if not re.search(r"(?i)dna audit", q):
                err(6, "qa.md missing Style DNA audit section", "fill the DNA audit block in templates/qa.md (signature move, one red, ending, sonic motif)")
            if not re.search(r"(?i)payoff", q):
                err(6, "qa.md missing Payoff verification section",
                    "fill the Payoff block in templates/qa.md — point at the shot/line that delivers the promised takeaway (Non-Negotiable #5)")
        if not os.path.exists(os.path.join(P, "production", "retro.md")):
            warn(6, "production/retro.md missing — run the Workflow Optimizer retro (one DNA growth item, templates/retro.md)")
        if a.final:
            for f in ("final.mp4", "thumbnail.png", "sheet.png"):
                if not os.path.exists(os.path.join(P, "exports", f)) and not (
                        f == "thumbnail.png" and os.path.exists(os.path.join(P, "exports", "thumbnail.jpg"))):
                    err(6, f"final package missing exports/{f}", "complete Gate 5")

    return report(G)

def report(gate):
    print(f"=== Auteur validate — Gate {gate} ===")
    for w in warnings:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  RED   {e}")
    if errors:
        print(f"RESULT: RED ({len(errors)} error(s), {len(warnings)} warning(s)) — fix above, re-run this gate.")
        return 1
    print(f"RESULT: GREEN ({len(warnings)} warning(s)) — advance to gate {gate+1 if gate < 6 else '(done)'}.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
