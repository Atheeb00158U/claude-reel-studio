#!/usr/bin/env python3
"""Make Vox-collage assets for the native (raea) build.

  vox_assets.py paper   out.png  [--color "#F2C14E"] [--w 1080 --h 1920] [--halftone 0.10] [--grain 0.06]
  vox_assets.py cutout  in.jpg out.png [--mode print|subject] [--model selfie_multiclass_256x256.tflite]
                        [--treat color|bw|duotone] [--halftone 0.35] [--border 16] [--torn 1.0] [--max 1100] [--seed 1]

paper  : a flat colour field with paper grain and a faint halftone dot screen (one dominant colour per block).
cutout : an archival "photo cutout": `print` = the photo as a torn-edge print with a white paper border;
         `subject` = the person/object cut out by its matte with a rough white sticker border (MediaPipe
         multiclass matte, classes 1-4 summed). `--treat bw|duotone` + `--halftone` give the newsprint look.
Output PNGs have alpha; drop shadows are added in raea (`filter: drop-shadow`), so they stay adjustable.
"""
import argparse, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageOps


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def noise(h, w, scale, rng):
    """smooth value noise in 0..1"""
    sh, sw = max(2, h // scale + 2), max(2, w // scale + 2)
    g = rng.random((sh, sw)).astype(np.float32)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im, np.float32) / 255.0


def halftone(gray, cell=7, angle=45):
    """gray 0..1 (1 = white) -> halftone dot mask 0..1 (1 = ink)"""
    h, w = gray.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle)
    u = xx * np.cos(a) + yy * np.sin(a)
    v = -xx * np.sin(a) + yy * np.cos(a)
    fu = (u / cell) % 1 - 0.5
    fv = (v / cell) % 1 - 0.5
    d = np.sqrt(fu ** 2 + fv ** 2)  # 0 at cell centre .. ~0.7
    r = np.sqrt(np.clip(1 - gray, 0, 1)) * 0.62  # darker = bigger dot
    return np.clip((r - d) * 6 + 0.5, 0, 1)


def paper(a):
    rng = np.random.default_rng(a.seed)
    base = np.array(hexrgb(a.color), np.float32)[None, None, :] / 255
    img = np.ones((a.h, a.w, 3), np.float32) * base
    fib = noise(a.h, a.w, 3, rng) - 0.5
    blot = noise(a.h, a.w, 160, rng) - 0.5
    img *= 1 + a.grain * fib[..., None] * 2 + 0.05 * blot[..., None]
    if a.halftone > 0:
        dots = halftone(np.full((a.h, a.w), 0.82, np.float32) + 0.25 * blot, cell=9, angle=30)
        img *= 1 - a.halftone * dots[..., None]
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(a.out)
    print(f"paper -> {a.out} ({a.w}x{a.h}, {a.color})")


def matte(img, model):
    import mediapipe as mp
    from mediapipe.tasks import python as mpp
    from mediapipe.tasks.python import vision
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=mpp.BaseOptions(model_asset_path=model), output_confidence_masks=True))
    res = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img.convert("RGB"))))
    conf = [np.squeeze(np.array(m.numpy_view())) for m in res.confidence_masks]
    a = np.clip(sum(conf[1:5]), 0, 1)
    a = np.clip((a - 0.55) / 0.3, 0, 1)
    from scipy import ndimage
    lab, n = ndimage.label(a > 0.5)
    if n:
        big = 1 + np.argmax(ndimage.sum(np.ones_like(a), lab, range(1, n + 1)))
        a = a * (lab == big)
        a = np.maximum(a, ndimage.binary_fill_holes(lab == big).astype(np.float32))
    return a


def treat(img, mode, ht):
    rgb = np.asarray(img.convert("RGB"), np.float32) / 255
    if mode in ("bw", "duotone"):
        g = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
        g = np.clip((g - 0.08) / 0.84, 0, 1)
        if mode == "bw":
            rgb = np.repeat(g[..., None], 3, -1)
        else:  # navy -> warm paper
            lo, hi = np.array([0.11, 0.16, 0.29]), np.array([0.97, 0.93, 0.84])
            rgb = lo + (hi - lo) * g[..., None]
        if ht > 0:
            dots = halftone(g, cell=6, angle=45)
            rgb = rgb * (1 - ht * dots[..., None])
    elif ht > 0:
        g = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
        rgb = rgb * (1 - ht * 0.6 * halftone(g, cell=6)[..., None])
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))


def cutout(a):
    rng = np.random.default_rng(a.seed)
    img = Image.open(a.inp).convert("RGB")
    s = min(1.0, a.max / max(img.size))
    if s < 1:
        img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    w, h = img.size
    B = a.border
    pad = B * 3
    if a.mode == "subject":
        m = matte(img, a.model)
        from scipy import ndimage
        m = ndimage.binary_erosion(m > 0.5, iterations=2).astype(np.float32)  # no colour rim
        canvas_m = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
        canvas_m[pad:pad + h, pad:pad + w] = m
        dist = ndimage.distance_transform_edt(canvas_m < 0.5)
        jag = (noise(*canvas_m.shape, 9, rng) - 0.5) * B * 0.9 * a.torn
        border = (dist <= B + jag).astype(np.float32)
        border = np.asarray(Image.fromarray((border * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
        photo_a = canvas_m
    else:
        canvas_m = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
        canvas_m[pad:pad + h, pad:pad + w] = 1
        H, W = canvas_m.shape
        yy, xx = np.mgrid[0:H, 0:W]
        dx = np.minimum(xx - (pad - B), (pad + w + B) - xx)
        dy = np.minimum(yy - (pad - B), (pad + h + B) - yy)
        edge = np.minimum(dx, dy).astype(np.float32)
        jag = (noise(H, W, 7, rng) - 0.5) * B * 1.1 * a.torn + (noise(H, W, 40, rng) - 0.5) * B * 0.8 * a.torn
        border = np.clip(edge + jag, 0, 1.5)
        border = np.clip(border, 0, 1)
        photo_a = canvas_m
    photo = treat(img, a.treat, a.halftone)
    H, W = canvas_m.shape
    out = np.zeros((H, W, 4), np.float32)
    paperwhite = np.array([0.975, 0.965, 0.94], np.float32)
    out[..., :3] = paperwhite * (1 + (noise(H, W, 2, rng)[..., None] - 0.5) * 0.06)
    ph = np.zeros((H, W, 3), np.float32)
    ph[pad:pad + h, pad:pad + w] = np.asarray(photo, np.float32) / 255
    out[..., :3] = out[..., :3] * (1 - photo_a[..., None]) + ph * photo_a[..., None]
    out[..., 3] = np.maximum(border, photo_a)
    ys, xs = np.where(out[..., 3] > 0.02)
    out = out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA").save(a.out)
    print(f"cutout -> {a.out} ({out.shape[1]}x{out.shape[0]}, {a.mode}, {a.treat})")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("paper"); p.add_argument("out"); p.add_argument("--color", default="#F2C14E")
    p.add_argument("--w", type=int, default=1080); p.add_argument("--h", type=int, default=1920)
    p.add_argument("--halftone", type=float, default=0.10); p.add_argument("--grain", type=float, default=0.06); p.add_argument("--seed", type=int, default=1)
    c = sub.add_parser("cutout"); c.add_argument("inp"); c.add_argument("out")
    c.add_argument("--mode", choices=["print", "subject"], default="print")
    c.add_argument("--model", default=os.environ.get("MATTE_MODEL", "selfie_multiclass_256x256.tflite"))
    c.add_argument("--treat", choices=["color", "bw", "duotone"], default="bw")
    c.add_argument("--halftone", type=float, default=0.35); c.add_argument("--border", type=int, default=16)
    c.add_argument("--torn", type=float, default=1.0); c.add_argument("--max", type=int, default=1100); c.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    paper(a) if a.cmd == "paper" else cutout(a)


if __name__ == "__main__":
    main()
