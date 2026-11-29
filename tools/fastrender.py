#!/usr/bin/env python3
"""Auteur Film Studio — cached parallel per-shot renderer.

Contract (read this before using):
  * SPEED comes from (a) rendering dirty shots CONCURRENTLY across N workers and
    (b) reusing pixel-identical cached segments for shots whose inputs did not change.
  * REVIEW is never reduced. This tool produces exports/final.mp4 containing EVERY
    frame of the film (segments are rendered with the same globalT code path as a
    single-pass render), and Gate 6 still runs frame-decoded QA over the whole file.
  * Cache keys cover everything that affects pixels: config (minus music/loudness),
    the full shots.json, engine + fonts, the shot's scene file and its local imports
    (plus the previous shot when a dissolve/wipe pulls its end frame), and the word
    timeline when burned captions are on. Any doubt: --fresh renders everything.

Usage:
  python3 fastrender.py <project> [--jobs N] [--only s07,s12] [--fresh] [--keep-going]
Exit 0 = exports/final.mp4 written. Exit 1 = a segment failed (see output).
"""
import argparse, concurrent.futures, hashlib, json, math, os, re, shutil, subprocess, sys, time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
KIT = SKILL / "kit"


def sha_file(p: Path) -> str:
    try:
        return hashlib.sha256(p.read_bytes()).hexdigest()
    except OSError:
        return "absent"


def find_ffmpeg() -> str:
    env = os.environ.get("FFMPEG_BIN")
    if env and Path(env).exists():
        return env
    which = shutil.which("ffmpeg")
    if which:
        return which
    try:
        import imageio_ffmpeg
        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and Path(exe).exists():
            return exe
    except Exception:
        pass
    sys.exit("ERROR: no ffmpeg found (pip install imageio-ffmpeg)")


def local_imports(js: Path, scenes_root: Path) -> set[Path]:
    """Transitive local ('./' or '../') imports of a scene file, rooted at scenes/."""
    out, stack, seen = set(), [js], set()
    while stack:
        f = stack.pop()
        if f in seen or not f.exists():
            continue
        seen.add(f)
        out.add(f)
        try:
            src = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in re.finditer(r"""(?:from\s+|import\s*)['"](\.{1,2}/[^'"]+)['"]""", src):
            cand = (f.parent / m.group(1)).resolve()
            try:
                cand.relative_to(scenes_root.resolve())
            except ValueError:
                continue  # /kit/ imports covered by the engine hash
            stack.append(cand)
    return out


def define_files(scenes_root: Path, shot_id: str) -> list[Path]:
    files = []
    pat = re.compile(r"""registerShot\s*\(\s*['"]%s['"]""" % re.escape(shot_id))
    for js in sorted(scenes_root.rglob("*.js")):
        try:
            if pat.search(js.read_text(encoding="utf-8", errors="replace")):
                files.append(js)
        except OSError:
            pass
    return files


def shot_key(proj: Path, cfg: dict, shots_raw: bytes, shot: dict, prev: dict | None,
             words_hash: str | None) -> str:
    h = hashlib.sha256()
    cfg_f = {k: v for k, v in cfg.items() if k not in ("music", "loudness", "voiceover", "title")}
    h.update(json.dumps(cfg_f, sort_keys=True, default=str).encode())
    h.update(shots_raw)  # full timeline: safe (any retime invalidates segments that shift)
    for f in sorted((KIT / "engine").glob("*.js")):
        h.update(sha_file(f).encode())
    for f in sorted((KIT / "fonts").glob("*")):
        h.update(sha_file(f).encode())
    scenes_root = proj / "scenes"
    sources = set()
    for ff in define_files(scenes_root, shot.get("id", "")):
        sources |= local_imports(ff, scenes_root)
    # dissolve/wipe pulls the PREVIOUS shot's end frame into this segment
    if prev and (shot.get("in") in ("dissolve", "wipe")):
        for ff in define_files(scenes_root, prev.get("id", "")):
            sources |= local_imports(ff, scenes_root)
    for f in sorted(sources):
        h.update(sha_file(f).encode())
    if words_hash:
        h.update(words_hash.encode())
    h.update(json.dumps(shot, sort_keys=True, default=str).encode())
    if prev and shot.get("in") in ("dissolve", "wipe"):
        h.update(json.dumps(prev, sort_keys=True, default=str).encode())
    return h.hexdigest()[:16]


def frame_range(shots: list, idx: int, fps: float, total_frames: int) -> tuple[int, int]:
    """Exact frame ownership — mirrors render.mjs --_seg (ceil with epsilon)."""
    s = shots[idx]
    f0 = max(0, math.ceil(s["start"] * fps - 1e-9))
    if idx < len(shots) - 1:
        f1 = math.ceil(shots[idx + 1]["start"] * fps - 1e-9)
    else:
        f1 = total_frames
    return f0, f1


def run_segment(proj: Path, shot_id: str, seg_out: Path) -> tuple[bool, str]:
    cmd = ["node", str(KIT / "render.mjs"), "--project", str(proj),
           "--backend", "node", "--_seg", shot_id, "--out", str(seg_out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return False, (r.stderr or r.stdout or "").strip()[-2000:]
    return True, (r.stdout or "").strip().splitlines()[-1] if r.stdout else ""


def main() -> int:
    ap = argparse.ArgumentParser(description="Cached parallel per-shot renderer (full QA still required).")
    ap.add_argument("project")
    ap.add_argument("--jobs", type=int, default=0, help="parallel workers (default: min(4, cpu_count))")
    ap.add_argument("--only", default="", help="comma list: force re-render these shot ids")
    ap.add_argument("--fresh", action="store_true", help="ignore cache entirely (delivery-grade belt & braces)")
    ap.add_argument("--keep-going", action="store_true", help="finish other segments if one fails")
    a = ap.parse_args()

    proj = Path(a.project).resolve()
    cfg_p = proj / "config.json"
    shots_p = proj / "story" / "shots.json"
    if not cfg_p.exists() or not shots_p.exists():
        print("ERROR: not an Auteur project (missing config.json / story/shots.json)")
        return 1
    cfg = json.loads(cfg_p.read_text())
    shots_raw = shots_p.read_bytes()
    shots = json.loads(shots_raw).get("shots", [])
    if not shots:
        print("ERROR: shots.json has no shots")
        return 1

    fps = float(cfg.get("fps", 24))
    duration = float(cfg.get("duration") or max(s["start"] + s["dur"] for s in shots))
    total_frames = max(1, round(duration * fps))
    segs_dir = proj / "build" / "segs"
    segs_dir.mkdir(parents=True, exist_ok=True)
    manifest_p = segs_dir / "manifest.json"
    manifest = json.loads(manifest_p.read_text()) if manifest_p.exists() else {}

    words_hash = None
    if cfg.get("captions"):
        words_hash = sha_file(proj / "timeline" / "words.json")

    only = {x.strip() for x in a.only.split(",") if x.strip()}
    unknown = only - {s["id"] for s in shots}
    if unknown:
        print(f"ERROR: --only ids not in shots.json: {sorted(unknown)}")
        return 1

    plan, hits, misses = [], 0, 0
    for i, s in enumerate(shots):
        prev = shots[i - 1] if i > 0 else None
        key = shot_key(proj, cfg, shots_raw, s, prev, words_hash)
        seg = segs_dir / f"{s['id']}.mp4"
        fresh = a.fresh or s["id"] in only
        ok = (not fresh) and seg.exists() and manifest.get(s["id"], {}).get("key") == key
        if ok:
            hits += 1
        else:
            misses += 1
        plan.append((s, key, seg, ok))

    dirty = [(s, key, seg) for (s, key, seg, ok) in plan if not ok]
    jobs = a.jobs or min(4, os.cpu_count() or 1)
    jobs = max(1, min(jobs, len(dirty))) if dirty else 0

    t0 = time.time()
    failures = []
    if dirty:
        print(f"fastrender: {len(shots)} shots | cache hits {hits} | rendering {len(dirty)} with {jobs} worker(s) [fresh={a.fresh}]")
        def work(item):
            s, key, seg = item
            ok, msg = run_segment(proj, s["id"], seg)
            return s["id"], key, seg, ok, msg
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = [pool.submit(work, it) for it in dirty]
            for fut in concurrent.futures.as_completed(futures):
                sid, key, seg, ok, msg = fut.result()
                if ok:
                    print(f"  ✓ {sid} {msg}")
                    manifest[sid] = {"key": key, "frames": None}
                else:
                    print(f"  ✗ {sid} FAILED: {msg}")
                    failures.append(sid)
        manifest_p.write_text(json.dumps(manifest, indent=1))
    else:
        print(f"fastrender: all {len(shots)} segments cached (fresh mode off) — concat only")

    if failures and not a.keep_going:
        print(f"RESULT: RED — {len(failures)} segment(s) failed: {failures}. Fix scenes, re-run (cache keeps good segments).")
        return 1

    # Verify every shot has a segment
    missing = [s["id"] for s in shots if not (segs_dir / f"{s['id']}.mp4").exists()]
    if missing:
        print(f"RESULT: RED — missing segments: {missing}")
        return 1

    # Concat (stream copy — segments are identical encode params) + mux audio + faststart
    ff = find_ffmpeg()
    list_p = proj / "build" / "segs" / "list.txt"
    list_p.write_text("".join(f"file '{segs_dir / (s['id'] + '.mp4')}'\n" for s in shots))
    concat_p = proj / "build" / "fastrender-video.mp4"
    r = subprocess.run([ff, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", str(list_p), "-c", "copy", str(concat_p)], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"RESULT: RED — concat failed: {r.stderr.strip()[-1500:]}")
        return 1

    out = proj / "exports" / "final.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    mix_wav = proj / "build" / "mix.wav"
    vo = proj / cfg["voiceover"] if cfg.get("voiceover") else None
    audio = mix_wav if mix_wav.exists() else (vo if vo and vo.exists() else None)
    if audio:
        cmd = [ff, "-y", "-loglevel", "error", "-i", str(concat_p), "-i", str(audio),
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
               "-movflags", "+faststart", str(out)]
    else:
        cmd = [ff, "-y", "-loglevel", "error", "-i", str(concat_p),
               "-c", "copy", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"RESULT: RED — mux failed: {r.stderr.strip()[-1500:]}")
        return 1

    wall = time.time() - t0
    report = {
        "shots": len(shots), "cache_hits": hits, "rendered": len(dirty),
        "jobs": jobs, "wall_sec": round(wall, 1), "total_frames": total_frames,
        "audio": str(audio) if audio else None,
        "note": "final.mp4 contains every frame; Gate 6 frame-decoded QA still mandatory",
    }
    (proj / "build" / "fastrender.json").write_text(json.dumps(report, indent=1))
    print(f"fastrender: {hits} cached + {len(dirty)} rendered in {wall:.1f}s ({jobs} workers)")
    print(f"wrote {out} ({total_frames} frames expected)")
    print("REMINDER: exports/final.mp4 must still pass Gate 6 — qa.py decodes EVERY frame. Run it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
