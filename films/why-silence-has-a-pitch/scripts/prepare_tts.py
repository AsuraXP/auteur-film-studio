#!/usr/bin/env python3
"""Attach measured TTS clips to the storyboard and write exact subtitle timings."""
from __future__ import annotations
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]


def load(path: Path, fallback):
    return json.loads(path.read_text("utf-8")) if path.exists() else fallback


def save(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf-8")


def main() -> int:
    cues = load(PROJECT / "audio/cues.json", [])
    report = load(PROJECT / "audio/tts_report.json", {})
    doc = load(PROJECT / "story/shots.json", {"shots": []})
    shots = doc.get("shots", [])
    by_shot = {shot["id"]: shot for shot in shots}
    by_line = {line.get("id"): line for line in report.get("lines", [])}
    errors = report.get("errors", [])
    if errors:
        print(f"TTS reported errors: {errors}", file=sys.stderr)
        return 1

    sentences = []
    words = []
    attached = set()
    for cue in cues:
        cue_id = cue["id"]
        shot_id = cue.get("shot", cue_id)
        shot = by_shot.get(shot_id)
        line = by_line.get(cue_id)
        if shot is None or line is None:
            print(f"Missing shot or TTS report entry for cue {cue_id} -> {shot_id}", file=sys.stderr)
            return 1
        rel_file = line.get("rel_file") or f"audio/lines/{cue_id}.wav"
        audio_path = (PROJECT / rel_file).resolve()
        if not audio_path.is_file():
            print(f"Missing synthesized audio: {audio_path}", file=sys.stderr)
            return 1
        at = float(cue.get("at", 0.25))
        clip_dur = float(line.get("duration", 0.0))
        speech_start = float(line.get("speech_start", 0.0))
        speech_end = float(line.get("speech_end", clip_dur))
        if clip_dur <= 0 or speech_end < speech_start:
            print(f"Invalid TTS timing for {cue_id}: {line}", file=sys.stderr)
            return 1
        if at + clip_dur > float(shot["dur"]) + 0.08:
            print(
                f"Cue {cue_id} ({clip_dur:.2f}s + {at:.2f}s offset) overruns {shot_id} ({shot['dur']:.2f}s). "
                "Shorten or speed up the line before rendering.",
                file=sys.stderr,
            )
            return 1

        shot["speaker"] = "Narrator"
        shot["dialogue"] = [{"at": round(at, 3), "src": rel_file, "speaker": "Narrator", "gain": 0}]
        sub_start = min(float(shot["dur"]) - 0.25, at + speech_start)
        sub_end = min(float(shot["dur"]) - 0.08, max(sub_start + 0.25, at + speech_end + 0.18))
        shot["subtitles"] = [{"at": round(sub_start, 3), "end": round(sub_end, 3), "text": cue["text"]}]
        attached.add(shot_id)
        global_start = float(shot["start"]) + at
        sentences.append({
            "start": round(float(shot["start"]) + sub_start, 3),
            "end": round(float(shot["start"]) + sub_end, 3),
            "speaker": "Narrator",
            "text": cue["text"],
        })
        for word in line.get("words", []):
            words.append({
                "word": word.get("word", ""),
                "start": round(global_start + float(word.get("start", 0.0)), 3),
                "end": round(global_start + float(word.get("end", 0.0)), 3),
            })

    for shot in shots:
        if shot["id"] not in attached:
            shot.pop("speaker", None)
            shot.pop("dialogue", None)
            shot.pop("subtitles", None)

    save(PROJECT / "story/shots.json", doc)
    save(PROJECT / "timeline/sentences.json", {"duration": 180, "sentences": sentences})
    save(PROJECT / "timeline/words.json", {"duration": 180, "source": "edge-tts word boundaries", "words": words})
    print(f"Attached {len(attached)} measured voice clips; wrote {len(words)} timed words.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
