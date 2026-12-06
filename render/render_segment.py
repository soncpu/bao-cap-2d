#!/usr/bin/env python3
"""Render ONE segment (default 30s) of a bao-cap 2D episode.

Usage (run from repo root):
    python3 -m render.render_segment --spec episodes/<tap>/segments.json \\
        --segment seg-01 --out out/seg-01.mp4 [--seconds 2]

- The spec names a shots module (e.g. render.shots_sample) that exposes
  SHOT_MAP: shot id -> (draw_fn, duration_s, camera_center, (zoom0, zoom1)).
- Each shot function f(t) -> PIL Image, t in [0, 1] within the shot.
- Frames are piped as raw video to ffmpeg (libx264, 1080x1920, 24fps).
- If the segment lists audio wavs, they are concatenated and muxed in
  (AAC, -shortest). Narration wavs are rendered on the local VM with the
  KCLS voice and committed under episodes/<tap>/audio/ -- this script
  never does TTS.
- --seconds N renders only the first N seconds (quick local smoke test).
"""
import argparse
import importlib
import json
import os
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from PIL import Image  # noqa: E402
from render.palette import W, H, FPS, clamp, ease_in_out  # noqa: E402


def load_spec(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def apply_camera(img, center, zoom):
    if abs(zoom - 1.0) < 1e-6:
        return img
    cw, ch = int(W / zoom), int(H / zoom)
    cx, cy = int(center[0] * W), int(center[1] * H)
    x0 = max(0, min(W - cw, cx - cw // 2))
    y0 = max(0, min(H - ch, cy - ch // 2))
    return img.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)


def render_video(shots, duration, out_video, max_seconds=None):
    total = duration if max_seconds is None else min(duration, max_seconds)
    nframes = int(total * FPS)
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-r", str(FPS), out_video]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    timeline = []
    t = 0.0
    for fn, dur, center, zoom in shots:
        timeline.append((fn, t, t + dur, center, zoom))
        t += dur
    for n in range(nframes):
        tt = n / FPS
        fn, t0, t1, center, (z0, z1) = next(
            s for s in timeline if s[1] <= tt < s[2] or (s is timeline[-1] and tt >= s[1]))
        lt = (tt - t0) / (t1 - t0)
        img = fn(clamp(lt))
        z = z0 + (z1 - z0) * ease_in_out(lt)
        img = apply_camera(img, center, z)
        proc.stdin.write(img.tobytes())
        if n % 120 == 0:
            print(f"frame {n}/{nframes} t={tt:.1f}s", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg video render failed rc={proc.returncode}")
    print(f"video done: {out_video}", flush=True)


def concat_audio(wavs, out_wav):
    lst = out_wav + ".list.txt"
    with open(lst, "w", encoding="utf-8") as f:
        for w in wavs:
            f.write(f"file '{os.path.abspath(w)}'\n")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                        "-i", lst, "-c", "copy", out_wav])
    os.remove(lst)
    if r.returncode != 0:
        raise RuntimeError("ffmpeg audio concat failed")


def mux(video, audio_wav, out_mp4):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", audio_wav,
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                        "-shortest", out_mp4])
    if r.returncode != 0:
        raise RuntimeError("ffmpeg mux failed")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, help="duong dan segments.json cua tap")
    ap.add_argument("--segment", required=True, help="id segment, vd seg-01")
    ap.add_argument("--out", required=True, help="file mp4 dau ra")
    ap.add_argument("--seconds", type=float, default=None,
                    help="chi render N giay dau (test nhanh local)")
    args = ap.parse_args()

    spec = load_spec(args.spec)
    spec_dir = os.path.dirname(os.path.abspath(args.spec))
    seg = next((s for s in spec["segments"] if s["id"] == args.segment), None)
    if seg is None:
        raise SystemExit(f"segment {args.segment} khong co trong {args.spec}")
    if seg.get("status", "ready") != "ready":
        raise SystemExit(f"segment {args.segment} chua ready (status={seg.get('status')})")

    mod = importlib.import_module(spec["shots_module"])
    shots, total = [], 0.0
    for sid in seg["shots"]:
        if sid not in mod.SHOT_MAP:
            raise SystemExit(f"shot {sid} khong co trong {spec['shots_module']}.SHOT_MAP")
        fn, dur, center, zoom = mod.SHOT_MAP[sid]
        shots.append((fn, dur, center, zoom))
        total += dur
    if abs(total - spec["segment_seconds"]) > 0.01:
        raise SystemExit(
            f"tong thoi luong shot ({total}s) != segment_seconds ({spec['segment_seconds']}s)")

    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    tmp_video = out_abs + ".video-only.mp4"
    render_video(shots, spec["segment_seconds"], tmp_video, args.seconds)

    audio = seg.get("audio") or []
    if audio:
        wavs = [os.path.join(spec_dir, a) for a in audio]
        for w in wavs:
            if not os.path.exists(w):
                raise SystemExit(f"thieu file audio: {w}")
        tmp_wav = out_abs + ".mix.wav"
        concat_audio(wavs, tmp_wav)
        mux(tmp_video, tmp_wav, out_abs)
        os.remove(tmp_video)
        os.remove(tmp_wav)
    else:
        os.replace(tmp_video, out_abs)
    print(f"DONE {out_abs}", flush=True)


if __name__ == "__main__":
    main()
