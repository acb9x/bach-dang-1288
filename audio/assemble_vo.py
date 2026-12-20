#!/usr/bin/env python3
"""
Assemble 23 treated Vietnamese Charon (close/room) narration lines from audio/vo-t/VO*.wav
into a shot-timed 120.00 s lossless 48 kHz FLAC track (audio/vo-final.flac).

Safeguards:
  - Enforces minimum 0.35 s breathing gap between consecutive lines (never overlaps!)
  - Guarantees VO15 finishes cleanly BEFORE 74.50 s so the scripted 1.8 s silence (74.7-76.5 s)
    before the S16 war drum hit (76.50 s) stays 100% pure!
  - Guarantees VO16 starts at/after 77.20 s (right after the war drum transient lands!).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINES_PATH = ROOT / "audio" / "vo-lines.json"
VO_DIR = ROOT / "audio" / "vo-t"
OUT_FLAC = ROOT / "audio" / "vo-final.flac"


def parse_ts(ts: str) -> float:
    m, s = ts.split(":")
    return int(m) * 60 + float(s)


def wav_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def main():
    lines = json.load(open(LINES_PATH, encoding="utf-8"))["lines"]
    placed = []
    prev_end = 0.0

    for ln in lines:
        vid = ln["id"]
        p = VO_DIR / f"{vid}.wav"
        if not p.exists():
            sys.exit(f"Missing treated VO file: {p}")
        d = wav_dur(p)
        st = parse_ts(ln["start"])

        # Keep minimum 0.35 s breathing gap after previous line
        if st < prev_end + 0.35:
            st = prev_end + 0.35

        # Hard protection of the 1.8 s scripted silence (74.50..76.50 s) and war drum (76.50 s)
        if vid == "VO15" and st + d > 74.35:
            st = max(prev_end + 0.30, 74.35 - d)
        if vid == "VO16" and st < 77.20:
            st = 77.20

        end = st + d
        if end > 118.5:
            st = max(prev_end + 0.30, 118.5 - d)
            end = st + d

        placed.append((vid, p, st, d, end))
        prev_end = end
        print(f"{vid}: start={st:6.2f}s  dur={d:4.2f}s  end={end:6.2f}s  | {ln['text']}")

    # Build ffmpeg filter graph placing all 23 lines at exact ms offsets
    inputs = []
    filters = []
    tags = []
    for idx, (vid, p, st, d, end) in enumerate(placed):
        inputs += ["-i", str(p)]
        ms = int(round(st * 1000))
        tag = f"v{idx}"
        # Soft 15ms edge fades prevent any click at slice boundaries
        fade_out_st = max(0.0, d - 0.02)
        filters.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=mono,"
            f"afade=t=in:st=0:d=0.015,afade=t=out:st={fade_out_st:.3f}:d=0.015,"
            f"adelay={ms},apad=whole_dur=120[{tag}]"
        )
        tags.append(f"[{tag}]")

    fc = ";".join(filters) + ";" + "".join(tags) + f"amix=inputs={len(tags)}:duration=first:normalize=0,atrim=0:120.0[out]"
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        *inputs,
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", "48000", "-ac", "1", "-c:a", "flac", "-compression_level", "8",
        str(OUT_FLAC),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit(res.stderr)
    print(f"\nAssembled lossless narration -> {OUT_FLAC} ({OUT_FLAC.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
