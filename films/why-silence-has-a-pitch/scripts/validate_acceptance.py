#!/usr/bin/env python3
"""Enforce the film brief against measured TTS and mixed-audio timings."""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

PROJECT = Path(__file__).resolve().parents[1]
EXPECTED_SHOTS = 40
EXPECTED_DURATION = 180.0
MAX_SPEECH_RATIO = 0.40
MIN_WORDLESS_RATIO = 0.30


def load_json(path: Path) -> Any:
    if not path.is_file():
        raise SystemExit(f"Missing required production report: {path}")
    try:
        return json.loads(path.read_text("utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read {path}: {exc}") from exc


def fail(message: str) -> None:
    raise SystemExit(f"ACCEPTANCE: FAIL — {message}")


def main() -> int:
    cfg = load_json(PROJECT / "config.json")
    shots_doc = load_json(PROJECT / "story/shots.json")
    tts = load_json(PROJECT / "audio/tts_report.json")
    mix = load_json(PROJECT / "build/mix_stats.json")
    shots = shots_doc.get("shots", [])
    duration = float(cfg.get("duration", 0))

    if len(shots) != EXPECTED_SHOTS:
        fail(f"expected {EXPECTED_SHOTS} shots, found {len(shots)}")
    if not math.isclose(duration, EXPECTED_DURATION, abs_tol=1e-6):
        fail(f"config duration is {duration:.3f}s, expected {EXPECTED_DURATION:.0f}s")
    timeline_duration = sum(float(shot.get("dur", 0)) for shot in shots)
    if not math.isclose(timeline_duration, EXPECTED_DURATION, abs_tol=1e-6):
        fail(f"shot timeline totals {timeline_duration:.3f}s, expected {EXPECTED_DURATION:.0f}s")
    cursor = 0.0
    for shot in shots:
        start = float(shot.get("start", -1))
        if not math.isclose(start, cursor, abs_tol=1e-3):
            fail(f"timeline gap/overlap before {shot.get('id')}: starts {start:.3f}s, expected {cursor:.3f}s")
        cursor += float(shot.get("dur", 0))

    tts_errors = tts.get("errors", [])
    if tts_errors:
        fail(f"TTS contains {len(tts_errors)} error(s): {tts_errors}")
    lines = tts.get("lines", [])
    cues = load_json(PROJECT / "audio/cues.json")
    if len(lines) != len(cues) or not lines:
        fail(f"expected {len(cues)} measured TTS lines, found {len(lines)}")
    if any(line.get("fallback") for line in lines):
        fail("TTS substituted one or more locked voices; review the report before delivery")

    voiced_seconds = 0.0
    for line in lines:
        try:
            start = float(line["speech_start"])
            end = float(line["speech_end"])
        except (KeyError, TypeError, ValueError) as exc:
            fail(f"TTS line {line.get('id', '?')} has no measured speech bounds: {exc}")
        if not math.isfinite(start) or not math.isfinite(end) or end < start:
            fail(f"TTS line {line.get('id', '?')} has invalid speech bounds {start}–{end}")
        voiced_seconds += end - start
    tts_ratio = voiced_seconds / EXPECTED_DURATION
    if tts_ratio > MAX_SPEECH_RATIO:
        fail(f"measured TTS occupies {tts_ratio:.3%} of runtime; limit is {MAX_SPEECH_RATIO:.0%}")

    wordless = [shot for shot in shots if not shot.get("speaker") and not shot.get("caption")]
    wordless_ratio = len(wordless) / len(shots)
    if wordless_ratio + 1e-12 < MIN_WORDLESS_RATIO:
        fail(f"only {len(wordless)}/{len(shots)} shots are wordless ({wordless_ratio:.1%}); minimum is {MIN_WORDLESS_RATIO:.0%}")

    if not mix.get("has_speech"):
        fail("audio mix reports no speech")
    mix_duration = float(mix.get("duration_sec", 0))
    if not math.isclose(mix_duration, EXPECTED_DURATION, abs_tol=0.05):
        fail(f"audio mix is {mix_duration:.3f}s, expected {EXPECTED_DURATION:.0f}s")
    try:
        mix_ratio = float(mix["speech_ratio"])
    except (KeyError, TypeError, ValueError) as exc:
        fail(f"mix has no measured speech ratio: {exc}")
    if not math.isfinite(mix_ratio) or mix_ratio < 0 or mix_ratio > MAX_SPEECH_RATIO:
        fail(f"measured mixed speech ratio is {mix_ratio:.3%}; limit is {MAX_SPEECH_RATIO:.0%}")

    report = {
        "status": "pass",
        "shots": len(shots),
        "duration_sec": round(timeline_duration, 3),
        "tts_lines": len(lines),
        "tts_speech_sec": round(voiced_seconds, 3),
        "tts_speech_ratio": round(tts_ratio, 5),
        "mix_speech_ratio": round(mix_ratio, 5),
        "wordless_shots": len(wordless),
        "wordless_ratio": round(wordless_ratio, 5),
    }
    out = PROJECT / "build/acceptance.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", "utf-8")
    print(
        "ACCEPTANCE: PASS — "
        f"{len(shots)} shots / {timeline_duration:.0f}s; "
        f"TTS {tts_ratio:.1%}, mixed speech {mix_ratio:.1%}; "
        f"{len(wordless)}/{len(shots)} wordless shots ({wordless_ratio:.1%})."
    )
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
