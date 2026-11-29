#!/usr/bin/env python3
"""Dispatcher for the recreate vision helpers (replaces OpenMotion's vision-tools.mjs).

  python3 vision_tools.py prepare
  python3 vision_tools.py measure  reference.mp4 [output.mp4] --start S --end E --roi x,y,w,h --out motion.json
  python3 vision_tools.py register reference.mp4 --anchor T --times a,b,c --out camera.json
  python3 vision_tools.py observe  reference.mp4 --times a,b,c --roi x,y,w,h [--sprites-at T] --out DIR

Needs Python 3 with NumPy and OpenCV (opencv-python-headless) and ffmpeg on PATH; all present in
the Reel Studio cloud workspace. `prepare` checks them and, when missing, installs with
`pip install --break-system-packages numpy opencv-python-headless`.
"""
import json, os, runpy, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {"measure": "measure_motion.py", "register": "register_motion.py", "observe": "observe_marks.py"}


def versions():
    out = {"python": sys.version.split()[0], "ffmpeg": bool(shutil.which("ffmpeg"))}
    for mod in ("numpy", "cv2"):
        try:
            out[mod] = __import__(mod).__version__
        except Exception:
            out[mod] = None
    return out


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("prepare", *SCRIPTS):
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "prepare":
        v = versions()
        if not (v["numpy"] and v["cv2"]):
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "numpy", "opencv-python-headless"], check=False)
            v = versions()
        print(json.dumps(v)); sys.exit(0 if v["numpy"] and v["cv2"] and v["ffmpeg"] else 1)
    sys.path.insert(0, HERE)
    sys.argv = [os.path.join(HERE, SCRIPTS[cmd])] + sys.argv[2:]
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    main()
