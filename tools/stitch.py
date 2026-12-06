#!/usr/bin/env python3
"""Stitch step cua workflow render: noi cac segment mp4 (cung codec,
cung thong so — deu do render_segment.py sinh ra) thanh tap hoan chinh
bang ffmpeg concat demuxer (-c copy, khong encode lai).

Usage:
    python3 tools/stitch.py episodes/<tap>/segments.json segments/ out/<tap>-final.mp4

Kiem tra du thoi luong: ket qua phai ~ so_segment * segment_seconds
(lech > 1s thi in canh bao nhung van tra artifact ve).
"""
import json
import os
import subprocess
import sys


def ffprobe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    spec_path, seg_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    ids = [s["id"] for s in spec["segments"] if s.get("status", "ready") == "ready"]
    files = []
    for sid in ids:
        p = os.path.join(seg_dir, f"{sid}.mp4")
        if not os.path.exists(p):
            raise SystemExit(f"thieu segment: {p}")
        files.append(p)
    lst = "/tmp/concat-segments.txt"
    with open(lst, "w", encoding="utf-8") as f:
        for p in files:
            f.write(f"file '{os.path.abspath(p)}'\n")
    out_abs = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                        "-i", lst, "-c", "copy", out_abs])
    if r.returncode != 0:
        raise SystemExit("ffmpeg concat that bai")
    dur = ffprobe_duration(out_abs)
    expect = len(files) * spec["segment_seconds"]
    print(f"OK {out_abs}: {len(files)} segment, {dur:.1f}s (du kien ~{expect}s)")
    if abs(dur - expect) > 1.0:
        print(f"CANH BAO: thoi luong lech {dur - expect:.1f}s so voi du kien")


if __name__ == "__main__":
    main()
