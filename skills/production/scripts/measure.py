#!/usr/bin/env python3
"""Reference-video measurement CLI (Reel Studio port of HyperFrames/OpenMotion `measure`).

Needs ffmpeg/ffprobe, numpy, Pillow (OpenCV optional, used by `curve`). Images go to --out.

  measure.py probe   REF
  measure.py cuts    REF [--threshold 0.35] [--min-gap 0.2]
  measure.py events  REF --map --out DIR [--fps 10]
  measure.py frames  REF --range A,B [--roi x,y,w,h] [--max 16] --out DIR
  measure.py frames  REF --events --out DIR [--max 24]
  measure.py curve   REF --start A --end B --roi x,y,w,h
  measure.py ink     REF --at T --roi x,y,w,h [--threshold 60]
  measure.py look    REF --at T [--grid 8x6]
  measure.py extract REF --at T --roi x,y,w,h --out FILE.png

All times in seconds. Prints JSON. Overviews are for navigation only; judge motion
on consecutive native frames (`frames --range` with every_nth_frame == 1).
"""
import argparse, json, math, os, subprocess, sys
from fractions import Fraction

import numpy as np
from PIL import Image, ImageDraw


def sh(cmd):
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{p.stderr.decode()[-600:]}")
    return p.stdout


def probe(ref):
    j = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", ref]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    a = [s for s in j["streams"] if s["codec_type"] == "audio"]
    rate = v.get("avg_frame_rate", "0/1")
    r = Fraction(v.get("r_frame_rate", "0/1"))
    avg = Fraction(rate) if Fraction(rate).denominator else Fraction(0)
    vdur = float(v.get("duration") or j["format"].get("duration") or 0)
    return {
        "width": v["width"], "height": v["height"], "r_frame_rate": v.get("r_frame_rate"),
        "avg_frame_rate": rate, "fps": float(r) if r else float(avg), "variable_rate": bool(r and avg and abs(float(r) - float(avg)) > 0.01),
        "video_duration": vdur, "container_duration": float(j["format"].get("duration") or 0),
        "frames": int(v.get("nb_frames") or round(vdur * float(r or avg or 0))), "codec": v.get("codec_name"),
        "audio": [{"codec": s.get("codec_name"), "rate": s.get("sample_rate"), "channels": s.get("channels")} for s in a],
        "note": "Use video_duration (picture), not a longer audio container. Keep a constant source's rational rate.",
    }


def frames_at(ref, start, end, fps=None, scale=None, roi=None):
    """Decode frames in [start,end) as RGB arrays; returns (times, list)."""
    info = probe(ref)
    vf = []
    if roi:
        x, y, w, h = roi
        vf.append(f"crop={w}:{h}:{x}:{y}")
    if fps:
        vf.append(f"fps={fps}")
    if scale:
        vf.append(f"scale={scale}:-2")
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.4f}", "-to", f"{end:.4f}", "-i", ref]
    if vf:
        cmd += ["-vf", ",".join(vf)]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = sh(cmd)
    W, H = info["width"], info["height"]
    if roi:
        W, H = roi[2], roi[3]
    if scale:
        H = int(round(H * scale / W / 2) * 2); W = scale
    n = len(raw) // (W * H * 3)
    arr = np.frombuffer(raw[: n * W * H * 3], np.uint8).reshape(n, H, W, 3)
    step = 1.0 / (fps or info["fps"] or 30)
    return [start + i * step for i in range(n)], arr


def grab(ref, t, roi=None):
    _, a = frames_at(ref, t, t + 0.5, roi=roi)
    if not len(a):
        sys.exit(f"no frame at {t}")
    return a[0]


def diffs(arr):
    g = arr.mean(axis=3).astype(np.float32)
    d = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2)) / 255.0
    hist = []
    for f in arr:
        h = np.concatenate([np.histogram(f[..., c], 32, (0, 256))[0] for c in range(3)]).astype(np.float32)
        hist.append(h / h.sum())
    hd = np.array([0.5 * np.abs(hist[i + 1] - hist[i]).sum() for i in range(len(hist) - 1)])
    return d, hd


def cmd_cuts(a):
    info = probe(a.ref)
    t, arr = frames_at(a.ref, 0, info["video_duration"] + 1, scale=160)
    d, hd = diffs(arr)
    score = 0.5 * d / max(d.max(), 1e-6) + 0.5 * hd
    cuts, last = [], -1e9
    med = np.median(score) if len(score) else 0
    for i, s in enumerate(score):
        local = score[max(0, i - 3): i + 4]
        if s > a.threshold and s >= local.max() and s > 3 * med and (t[i + 1] - last) >= a.min_gap:
            cuts.append(round(t[i + 1], 3)); last = t[i + 1]
    shots = [[0.0] + cuts, cuts + [round(info["video_duration"], 3)]]
    out = {"fps": info["fps"], "cuts": cuts,
           "shots": [{"start": s, "end": e} for s, e in zip(*shots)],
           "note": "First draft. Verify each cut on adjacent native frames; gradients/morph films need content-based segmentation."}
    print(json.dumps(out, indent=2))


def cmd_events(a):
    info = probe(a.ref)
    t, arr = frames_at(a.ref, 0, info["video_duration"] + 1, fps=a.fps, scale=320)
    d, _ = diffs(arr)
    thr = max(0.004, float(np.percentile(d, 60)))
    ev, state, start = [], None, 0
    for i, v in enumerate(d):
        s = "change" if v > thr else "hold"
        if s != state:
            if state:
                ev.append({"kind": state, "start": round(t[start], 3), "end": round(t[i], 3), "peak": round(float(d[start:i].max() if i > start else 0), 4)})
            state, start = s, i
    if state:
        ev.append({"kind": state, "start": round(t[start], 3), "end": round(t[len(d)], 3)})
    out = {"fps_sampled": a.fps, "threshold": round(thr, 4), "events": ev}
    if info["audio"]:
        wav = sh(["ffmpeg", "-v", "error", "-i", a.ref, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"])
        x = np.frombuffer(wav, np.int16).astype(np.float32) / 32768
        hop = 400
        e = np.array([np.sqrt((x[i:i + hop] ** 2).mean() + 1e-12) for i in range(0, len(x) - hop, hop)])
        flux = np.maximum(0, np.diff(e)); th = flux.mean() + 2 * flux.std()
        on = [round((i + 1) * hop / 8000, 3) for i in range(1, len(flux) - 1) if flux[i] > th and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1]]
        out["sound_onsets"] = on
        if len(on) > 4:
            iv = np.diff(on); iv = iv[(iv > 0.25) & (iv < 1.5)]
            out["beat_estimate_bpm"] = round(60 / float(np.median(iv)), 1) if len(iv) else None
    if a.map and a.out:
        os.makedirs(a.out, exist_ok=True)
        Wd, Hd = 1600, 260
        im = Image.new("RGB", (Wd, Hd), "white"); dr = ImageDraw.Draw(im)
        dur = info["video_duration"] or 1
        mx = d.max() or 1
        for i, v in enumerate(d):
            x = int(t[i] / dur * Wd); dr.line([(x, 180), (x, 180 - int(v / mx * 160))], fill=(30, 30, 30))
        for o in out.get("sound_onsets", []):
            x = int(o / dur * Wd); dr.line([(x, 190), (x, 250)], fill=(200, 40, 40))
        for s in range(int(dur) + 1):
            x = int(s / dur * Wd); dr.text((x + 2, 182), str(s), fill=(90, 90, 90))
        p = os.path.join(a.out, "events_map.png"); im.save(p); out["map"] = p
    print(json.dumps(out, indent=2))


def sheet(imgs, labels, path, cols=4):
    w, h = imgs[0].shape[1], imgs[0].shape[0]
    s = min(1.0, 360 / w); tw, th = int(w * s), int(h * s)
    rows = math.ceil(len(imgs) / cols)
    im = Image.new("RGB", (cols * tw, rows * (th + 18)), "white"); dr = ImageDraw.Draw(im)
    for i, (f, l) in enumerate(zip(imgs, labels)):
        x, y = (i % cols) * tw, (i // cols) * (th + 18)
        im.paste(Image.fromarray(f).resize((tw, th)), (x, y + 18)); dr.text((x + 4, y + 3), l, fill="black")
    im.save(path)


def cmd_frames(a):
    os.makedirs(a.out, exist_ok=True)
    info = probe(a.ref)
    roi = tuple(map(int, a.roi.split(","))) if a.roi else None
    out = {}
    if a.events:
        t, arr = frames_at(a.ref, 0, info["video_duration"] + 1, scale=640)
        d, _ = diffs(arr)
        idx = sorted(np.argsort(d)[::-1][: a.max] + 1)
        imgs = [arr[i] for i in idx]; labels = [f"{t[i]:.3f}s f{int(round(t[i]*info['fps']))}" for i in idx]
        p = os.path.join(a.out, "event_frames.png"); sheet(imgs, labels, p)
        out = {"sheet": p, "times": [round(t[i], 3) for i in idx], "thinned": True,
               "note": "Strongest changes only. Read consecutive frames with --range for motion."}
    else:
        s, e = map(float, a.range.split(","))
        t, arr = frames_at(a.ref, s, e, roi=roi)
        n = len(arr); nth = max(1, math.ceil(n / a.max))
        idx = list(range(0, n, nth))
        p = os.path.join(a.out, f"frames_{s:.2f}-{e:.2f}.png")
        sheet([arr[i] for i in idx], [f"{t[i]:.3f}s f{int(round(t[i]*info['fps']))}" for i in idx], p)
        out = {"sheet": p, "decoded_frames": n, "every_nth_frame": nth,
               "consecutive": nth == 1}
    print(json.dumps(out, indent=2))


EASES = {
    "linear": lambda x: x,
    "power1.out": lambda x: 1 - (1 - x) ** 2, "power2.out": lambda x: 1 - (1 - x) ** 3, "power3.out": lambda x: 1 - (1 - x) ** 4,
    "power1.in": lambda x: x ** 2, "power2.in": lambda x: x ** 3,
    "power1.inOut": lambda x: 2 * x * x if x < .5 else 1 - (-2 * x + 2) ** 2 / 2,
    "power2.inOut": lambda x: 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2,
    "expo.out": lambda x: 1 if x == 1 else 1 - 2 ** (-10 * x),
    "back.out": lambda x: 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2,
}


def cmd_curve(a):
    roi = tuple(map(int, a.roi.split(",")))
    t, arr = frames_at(a.ref, a.start, a.end, roi=roi)
    if len(arr) < 3:
        sys.exit("too few frames")
    g = arr.mean(axis=3)
    pos = []
    for f in g:
        # background = the ROI border's typical luma (ROI should be drawn with margin around the move)
        border = np.concatenate([f[0], f[-1], f[:, 0], f[:, -1]])
        m = np.abs(f - np.median(border)) > 25
        ys, xs = np.nonzero(m)
        pos.append((xs.mean() if len(xs) else np.nan, ys.mean() if len(ys) else np.nan, float(m.mean())))
    P = np.array(pos)
    x, y = P[:, 0], P[:, 1]
    dist = np.sqrt((x - x[0]) ** 2 + (y - y[0]) ** 2)
    total = dist[-1] if np.isfinite(dist[-1]) and dist[-1] > 0 else np.nanmax(dist)
    prog = np.clip(dist / (total or 1), 0, 1.5)
    moving = np.nonzero(np.abs(np.diff(dist)) > 0.5)[0]
    i0, i1 = (int(moving[0]), int(moving[-1]) + 1) if len(moving) else (0, len(dist) - 1)
    seg = prog[i0:i1 + 1]; u = np.linspace(0, 1, len(seg))
    fits = {k: float(np.nanmean((np.array([f(v) for v in u]) - seg) ** 2)) for k, f in EASES.items()}
    best = min(fits, key=fits.get)
    print(json.dumps({
        "motion_start": round(t[i0], 3), "motion_end": round(t[i1], 3), "duration": round(t[i1] - t[i0], 3),
        "travel_px": {"x": round(float(x[i1] - x[i0]), 1), "y": round(float(y[i1] - y[i0]), 1)},
        "overshoot": round(float(max(0, np.nanmax(prog) - 1)), 3),
        "closest_ease": best, "fit_mse": {k: round(v, 5) for k, v in sorted(fits.items(), key=lambda kv: kv[1])[:4]},
        "note": "Starting estimate from the foreground centroid against the ROI border. ROI must frame the whole move with margin and only one moving thing; for textured backgrounds use recreate/scripts/measure_motion.py (optical flow); multi-phase motion needs a richer model. raea: interpolate with Easing.bezier / spring.",
    }, indent=2))


def cmd_ink(a):
    roi = tuple(map(int, a.roi.split(",")))
    f = grab(a.ref, a.at, roi=roi).mean(axis=2)
    border = np.concatenate([f[0], f[-1], f[:, 0], f[:, -1]])
    bg = np.median(border)
    m = np.abs(f - bg) > a.threshold
    ys, xs = np.nonzero(m)
    if not len(xs):
        print(json.dumps({"ink": None, "note": "no ink above threshold"})); return
    box = [int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)]
    edge = box[0] == 0 or box[1] == 0 or box[0] + box[2] >= f.shape[1] or box[1] + box[3] >= f.shape[0]
    print(json.dumps({"ink_box_in_roi": box, "ink_width": box[2], "ink_height": box[3], "background": round(float(bg), 1),
                      "touches_roi_edge": edge, "note": "For one line of text ink_height ≈ cap/ascender height. Compare reference vs render at the same time."}, indent=2))


def cmd_look(a):
    f = grab(a.ref, a.at)
    gx, gy = map(int, a.grid.lower().split("x"))
    H, W = f.shape[:2]
    cells = []
    for j in range(gy):
        row = []
        for i in range(gx):
            c = f[j * H // gy:(j + 1) * H // gy, i * W // gx:(i + 1) * W // gx].reshape(-1, 3)
            row.append("#%02x%02x%02x" % tuple(int(v) for v in np.median(c, axis=0)))
        cells.append(row)
    lum = f.mean(axis=2)
    print(json.dumps({"at": a.at, "grid": cells, "mean_luma": round(float(lum.mean()), 1),
                      "top_to_bottom_luma": [round(float(lum[j * H // 6:(j + 1) * H // 6].mean()), 1) for j in range(6)],
                      "left_to_right_luma": [round(float(lum[:, i * W // 6:(i + 1) * W // 6].mean()), 1) for i in range(6)]}, indent=2))


def cmd_extract(a):
    roi = tuple(map(int, a.roi.split(",")))
    f = grab(a.ref, a.at, roi=roi)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    Image.fromarray(f).save(a.out)
    print(json.dumps({"saved": a.out, "size": [f.shape[1], f.shape[0]], "at": a.at}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("probe"); p.add_argument("ref")
    p = sp.add_parser("cuts"); p.add_argument("ref"); p.add_argument("--threshold", type=float, default=0.35); p.add_argument("--min-gap", type=float, default=0.2)
    p = sp.add_parser("events"); p.add_argument("ref"); p.add_argument("--map", action="store_true"); p.add_argument("--out"); p.add_argument("--fps", type=float, default=10)
    p = sp.add_parser("frames"); p.add_argument("ref"); p.add_argument("--range"); p.add_argument("--roi"); p.add_argument("--max", type=int, default=16); p.add_argument("--events", action="store_true"); p.add_argument("--out", required=True)
    p = sp.add_parser("curve"); p.add_argument("ref"); p.add_argument("--start", type=float, required=True); p.add_argument("--end", type=float, required=True); p.add_argument("--roi", required=True)
    p = sp.add_parser("ink"); p.add_argument("ref"); p.add_argument("--at", type=float, required=True); p.add_argument("--roi", required=True); p.add_argument("--threshold", type=float, default=60)
    p = sp.add_parser("look"); p.add_argument("ref"); p.add_argument("--at", type=float, required=True); p.add_argument("--grid", default="8x6")
    p = sp.add_parser("extract"); p.add_argument("ref"); p.add_argument("--at", type=float, required=True); p.add_argument("--roi", required=True); p.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.cmd == "probe":
        print(json.dumps(probe(a.ref), indent=2))
    elif a.cmd == "frames" and not a.events and not a.range:
        sys.exit("frames needs --range A,B or --events")
    else:
        globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
