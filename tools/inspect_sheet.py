#!/usr/bin/env python3
"""Mechanical framing/variety/legibility assist (Gate 4). Eyes remain mandatory —
this flags what a quick scan might miss.

Pass A (metadata, shots.json): location runs, copy-pasted summaries, risky durations,
text budget.

Pass B (pixel, exports/sheet.png): per-frame luminance/ink stats → NEAR-EMPTY frames
(the "viewer sees black" failure) and ALL-PAIRS near-duplicate detection (the "scenes
repeat" failure — not just consecutive). Requires pillow+numpy (doctor.py).

Writes production/inspect_report.json — the Gate 4 validator requires it and checks
that every flagged id/pair is discussed in production/sheet-notes.md.

Usage: python3 inspect_sheet.py <project_dir>
Exit 0 = no flags. Exit 1 = flags to answer in sheet-notes (or fix and re-render).
"""
import json, os, re, sys

DUP_SIM = 0.90     # normalized correlation ≥ this = near-duplicate pair
EMPTY_INK = 2.0    # % pixels above 20/255 below this → frame carries almost nothing
EMPTY_P95 = 20.0   # 95th-percentile luma below this = no readable structure
MAX_PAIRS = 20


def detect_grid(img, n):
    """Sheet = tiles on white gutters. Full-height white columns → vertical gutters
    (cols+1 bands); full-width white rows → row gutters (rows+1 bands)."""
    col_ok = img.min(axis=0) > 200
    row_ok = img.min(axis=1) > 200

    def bands(mask):
        out, st = [], None
        for i, v in enumerate(mask):
            if v and st is None:
                st = i
            if not v and st is not None:
                out.append((st, i)); st = None
        if st is not None:
            out.append((st, len(mask)))
        return out

    vb, rb = bands(col_ok), bands(row_ok)
    cols = len(vb) - 1
    rows = len(rb) - 1
    if cols >= 1 and rows >= 1 and cols * rows >= n:
        return cols, rows, vb, rb
    # fallback: aspect candidates
    import math
    H, W = img.shape
    for c in (4, 6, 8, 5, 3, 10, 2):
        r = math.ceil(n / c)
        if abs((W / c) / (H / r) - 16 / 9) < 0.35 or abs((W / c) / (H / r) - 9 / 16) < 0.35:
            return c, r, None, None
    return None, None, None, None


def pixel_pass(sheet_path, shot_ids, report):
    try:
        import numpy as np
        from PIL import Image
    except Exception as e:
        report["pixel_pass"] = False
        report["pixel_reason"] = f"pillow/numpy unavailable ({e})"
        return
    img = np.asarray(Image.open(sheet_path).convert("L"), dtype=np.float32)
    n = len(shot_ids)
    cols, rows, vb, rb = detect_grid(img, n)
    if not cols:
        report["pixel_pass"] = False
        report["pixel_reason"] = "could not detect sheet grid"
        return
    H, W = img.shape
    # cell boundaries from gutter band midpoints (or uniform split in fallback)
    def edges(bands, total):
        if not bands:
            return [int(total * i / rows if total == H else total * i / cols) for i in range((rows if total == H else cols) + 1)]
        mids = [(a + b) / 2 for a, b in bands]
        return [int(round(m)) for m in mids]
    if vb and rb:
        xe = edges(vb, W)
        ye = edges(rb, H)
    else:
        xe = [int(W * i / cols) for i in range(cols + 1)]
        ye = [int(H * i / rows) for i in range(rows + 1)]

    tiles, stats = [], []
    for i in range(n):
        r, c = divmod(i, cols)
        if c + 1 >= len(xe) or r + 1 >= len(ye):
            break
        tile = img[ye[r]:ye[r + 1], xe[c]:xe[c + 1]]
        # drop bottom caption strip (~14%) — it is text, not picture
        tile = tile[:int(tile.shape[0] * 0.86)]
        if tile.size == 0:
            continue
        ink = float((tile > 20).mean() * 100)
        p95 = float(np.percentile(tile, 95))
        stats.append({"id": shot_ids[i], "ink": round(ink, 2), "p95": round(p95, 1),
                      "mean": round(float(tile.mean()), 1)})
        small = np.asarray(Image.fromarray(tile.astype(np.uint8)).resize((24, 13)),
                           dtype=np.float32).ravel()
        sd = float(small.std()) + 1e-6
        tiles.append((small - small.mean()) / sd)

    report["pixel_pass"] = True
    report["grid"] = {"cols": cols, "rows": rows}
    report["tiles"] = stats
    report["empty"] = [t for t in stats if t["p95"] < EMPTY_P95 and t["ink"] < EMPTY_INK]
    pairs = []
    for a in range(len(tiles)):
        for b in range(a + 1, len(tiles)):
            sim = float((tiles[a] * tiles[b]).mean())
            if sim >= DUP_SIM:
                pairs.append({"a": stats[a]["id"], "b": stats[b]["id"], "sim": round(sim, 3)})
    pairs.sort(key=lambda p: -p["sim"])
    report["dup_threshold"] = DUP_SIM
    report["pairs"] = pairs[:MAX_PAIRS]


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
    report = {"pixel_pass": False, "flags": [], "empty": [], "pairs": [], "tiles": []}

    # ---- Pass A: metadata structure ----
    run, loc = 1, None
    for s in shots + [{"location": None}]:
        if s.get("location") == loc and loc is not None:
            run += 1
        else:
            if run >= 5:
                flags.append(f"{run} consecutive shots in '{loc}' — check whether the eye is tiring (direction.md §4)")
            run, loc = 1, s.get("location")

    seen = {}
    for s in shots:
        key = (s.get("summary") or "").strip().lower()
        if len(key) > 12:
            seen.setdefault(key, []).append(s.get("id"))
    for k, ids in seen.items():
        if len(ids) > 1:
            flags.append(f"identical summary on {ids} — write unique visual descriptions")

    for s in shots:
        d = float(s.get("dur", 0))
        if 0 < d < 0.6:
            flags.append(f"{s.get('id')} is {d:.2f}s — confirm the cut lands on motion/audio, else merge")
        if d > 7.0 and not s.get("hold"):
            flags.append(f"{s.get('id')} is {d:.1f}s without hold:true — verify it stays alive (breathe/blink/camera)")

    for s in shots:
        if s.get("caption") and s.get("summary") and re.search(r"(?i)title|endcard|label", s.get("summary", "")):
            flags.append(f"{s.get('id')} likely has caption + card — text budget is 2 elements/shot (Style DNA)")

    # ---- Pass B: pixels ----
    pixel_pass(sheet, [s.get("id", f"s{i:02d}") for i, s in enumerate(shots, start=1)], report)
    report["flags"] = flags

    out = os.path.join(P, "production", "inspect_report.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(report, f, indent=1)

    print("=== inspect_sheet — structure + pixel assist ===")
    print(f"sheet: {sheet}   shots: {len(shots)}   report: {out}")
    for f in flags:
        print(f"  FLAG  {f}")
    if not report["pixel_pass"]:
        print(f"  PIXEL-SKIP  {report.get('pixel_reason')} — install pillow+numpy (doctor.py) and re-run")
    else:
        for e in report["empty"]:
            print(f"  EMPTY  {e['id']}  ink {e['ink']}%  p95 {e['p95']} — reader sees near-black (Clarity Law)")
        for p in report["pairs"]:
            print(f"  DUP    {p['a']}~{p['b']}  sim {p['sim']} — near-identical frames (Variation Mandate)")
    n_flags = len(flags) + len(report.get("empty", [])) + len(report.get("pairs", [])) + (0 if report["pixel_pass"] else 1)
    if n_flags == 0:
        print("RESULT: clean. NOW open sheet.png with your eyes (mandatory) and write sheet-notes.")
        return 0
    print(f"RESULT: {n_flags} flag(s) — every flagged id must be answered in production/sheet-notes.md.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
