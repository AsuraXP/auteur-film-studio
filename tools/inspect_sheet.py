#!/usr/bin/env python3
"""Mechanical framing-variety assist (Gate 4). Eyes remain mandatory — this flags
what a quick scan might miss, using shots.json (not pixel ML).

Usage: python3 inspect_sheet.py <project_dir>
Exit 0 = no structural flags. Exit 1 = flags to review against exports/sheet.png.
"""
import json, os, re, sys

def main():
    P = os.path.abspath(sys.argv[1])
    shots_path = os.path.join(P, "story", "shots.json")
    sheet = os.path.join(P, "exports", "sheet.png")
    if not os.path.exists(shots_path):
        print("RED: missing story/shots.json"); return 1
    if not os.path.exists(sheet):
        print("RED: missing exports/sheet.png — run render.mjs --sheet first"); return 1
    shots = json.load(open(shots_path)).get("shots", [])
    flags = []

    # 1. consecutive same-location runs (possible missing palette/setting change)
    run, loc = 1, None
    for s in shots + [{"location": None}]:
        if s.get("location") == loc and loc is not None:
            run += 1
        else:
            if run >= 5:
                flags.append(f"{run} consecutive shots in '{loc}' — check whether the eye is tiring (direction.md §4)")
            run, loc = 1, s.get("location")

    # 2. copy-pasted summaries = likely placeholder shots
    seen = {}
    for s in shots:
        key = (s.get("summary") or "").strip().lower()
        if len(key) > 12:
            seen.setdefault(key, []).append(s.get("id"))
    for k, ids in seen.items():
        if len(ids) > 1:
            flags.append(f"identical summary on {ids} — write unique visual descriptions")

    # 3. very short shots (blink-and-miss cuts) and very long static-risk shots
    for s in shots:
        d = float(s.get("dur", 0))
        if 0 < d < 0.6:
            flags.append(f"{s.get('id')} is {d:.2f}s — confirm the cut lands on motion/audio, else merge")
        if d > 7.0 and not s.get("hold"):
            flags.append(f"{s.get('id')} is {d:.1f}s without hold:true — verify it stays alive (breathe/blink/camera)")

    # 4. text density from captions (max 2 text elements/shot rule proxy)
    for s in shots:
        if s.get("caption") and s.get("summary") and re.search(r"(?i)title|endcard|label", s.get("summary", "")):
            flags.append(f"{s.get('id')} likely has caption + card — text budget is 2 elements/shot (Style DNA)")

    print("=== inspect_sheet — framing/structure assist ===")
    print(f"sheet: {sheet}   shots: {len(shots)}")
    if not flags:
        print("RESULT: no structural flags. NOW open sheet.png and inspect with your eyes (mandatory).")
        return 0
    for f in flags:
        print(f"  FLAG  {f}")
    print(f"RESULT: {len(flags)} flag(s) — review each against exports/sheet.png before Gate 4 passes.")
    return 1

if __name__ == "__main__":
    sys.exit(main())
