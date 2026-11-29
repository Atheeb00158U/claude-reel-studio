#!/usr/bin/env python3
"""Technical verifier for a finished delivery MP4 (Reel Studio port of OpenMotion's verify-export).

Checks a delivery copy against an expected spec taken from the composition and brief
(never from the file being tested). Prints JSON; exits 0 only when every check passed.

  python3 verify_export.py final.mp4 --width 1080 --height 1920 --fps 30 \
      --duration 47.2 --audio required|silent|optional

Statuses per check: passed / failed / blocked (tool missing) / not_run.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys
from fractions import Fraction


def run(cmd, timeout=900):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def frac(s):
    try:
        f = Fraction(s)
        return float(f) if f.denominator else 0.0
    except Exception:
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--width", type=int, required=True)
    ap.add_argument("--height", type=int, required=True)
    ap.add_argument("--fps", type=float, required=True)
    ap.add_argument("--duration", type=float, required=True, help="expected seconds")
    ap.add_argument("--audio", choices=["required", "silent", "optional"], default="optional")
    a = ap.parse_args()

    checks = {}
    out = {"file": os.path.abspath(a.file), "expected": vars(a).copy(), "checks": checks}
    out["expected"].pop("file", None)

    def put(name, status, detail=None):
        checks[name] = {"status": status, **({"detail": detail} if detail is not None else {})}

    if not os.path.isfile(a.file) or os.path.getsize(a.file) == 0:
        put("file", "failed", "missing or empty")
        print(json.dumps(out, indent=2)); sys.exit(1)
    h = hashlib.sha256()
    with open(a.file, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    out["sha256"] = h.hexdigest(); out["bytes"] = os.path.getsize(a.file)
    put("file", "passed")

    if not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
        for n in ("container", "video_stream", "spec", "audio_policy", "duration", "decode", "seek", "loudness"):
            put(n, "blocked", "ffprobe/ffmpeg not installed")
        print(json.dumps(out, indent=2)); sys.exit(1)

    rc, so, se = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", a.file])
    if rc != 0:
        put("container", "failed", se.strip()[-400:])
        print(json.dumps(out, indent=2)); sys.exit(1)
    info = json.loads(so); put("container", "passed", info.get("format", {}).get("format_name"))
    vs = [s for s in info["streams"] if s.get("codec_type") == "video" and not s.get("disposition", {}).get("attached_pic")]
    aus = [s for s in info["streams"] if s.get("codec_type") == "audio"]

    if len(vs) == 1 and vs[0].get("codec_name") == "h264" and vs[0].get("pix_fmt") == "yuv420p":
        put("video_stream", "passed", {"codec": "h264", "profile": vs[0].get("profile"), "pix_fmt": "yuv420p"})
    else:
        put("video_stream", "failed", [{"codec": s.get("codec_name"), "pix_fmt": s.get("pix_fmt")} for s in vs])
    v = vs[0] if vs else {}
    rfps, afps = frac(v.get("r_frame_rate", "0")), frac(v.get("avg_frame_rate", "0"))
    spec_ok = v.get("width") == a.width and v.get("height") == a.height and abs(rfps - a.fps) < 0.01 and abs(afps - a.fps) < 0.05
    put("spec", "passed" if spec_ok else "failed", {"width": v.get("width"), "height": v.get("height"), "r_fps": round(rfps, 3), "avg_fps": round(afps, 3)})

    if a.audio == "required":
        ok = len(aus) >= 1 and all(s.get("codec_name") == "aac" for s in aus)
    elif a.audio == "silent":
        ok = len(aus) == 0
    else:
        ok = all(s.get("codec_name") == "aac" for s in aus)
    put("audio_policy", "passed" if ok else "failed", [s.get("codec_name") for s in aus])

    dur = float(info.get("format", {}).get("duration") or v.get("duration") or 0)
    tol = max(0.1, 1.0 / a.fps)
    rc, so, se = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                      "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", a.file])
    nb = int(re.sub(r"\D", "", so) or 0)
    dur_ok = abs(dur - a.duration) <= tol and abs(nb - round(a.duration * a.fps)) <= max(2, round(tol * a.fps))
    put("duration", "passed" if dur_ok else "failed", {"seconds": round(dur, 3), "frames": nb, "tolerance_s": round(tol, 3)})

    rc, so, se = run(["ffmpeg", "-v", "error", "-xerror", "-i", a.file, "-map", "0:v", "-map", "0:a?", "-f", "null", "-"])
    put("decode", "passed" if rc == 0 and not se.strip() else "failed", se.strip()[-400:] or None)

    seek_fail = []
    for t in (0.0, a.duration / 2, max(0.0, a.duration - 1.5 / a.fps)):
        rc, so, se = run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", a.file, "-frames:v", "1", "-f", "null", "-"])
        if rc != 0 or se.strip():
            seek_fail.append(round(t, 3))
    put("seek", "passed" if not seek_fail else "failed", {"failed_at": seek_fail} if seek_fail else None)

    if aus:
        rc, so, se = run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.file, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"])
        mi = re.findall(r"I:\s+(-?[\d.]+) LUFS", se); tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", se)
        put("loudness", "passed" if mi else "failed", {"integrated_lufs": float(mi[-1]) if mi else None,
                                                       "true_peak_dbtp": float(tp[-1]) if tp else None,
                                                       "target": "-14 LUFS / -1.5 dBTP (informational)"})
    else:
        put("loudness", "not_run", "no audio stream")

    bad = [k for k, c in checks.items() if c["status"] in ("failed", "blocked")]
    out["overall"] = "passed" if not bad else "failed"
    out["note"] = "Technical integrity only. Motion, continuity, intended sound and sync need separate review."
    print(json.dumps(out, indent=2))
    sys.exit(0 if not bad else 1)


if __name__ == "__main__":
    main()
