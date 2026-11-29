#!/usr/bin/env python3
"""Side-by-side specimen of prepared fonts with the real copy (port of OpenMotion font-specimen).

  font_specimen.py --text "Fevicol ka mazboot jod" --font ArchivoBlack-Regular.ttf --font Inter.ttf \
      [--size 96] [--width 1080] [--bg "#111"] [--ink "#fff"] --out specimen.png

Same size/colour/width for every candidate so only the face differs. Reports characters a face
lacks (rendered as .notdef). This is a quick check; confirm the pick on a real raea still at
phone size (typography.md). Variable fonts render their default instance.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

ap = argparse.ArgumentParser()
ap.add_argument("--text", required=True); ap.add_argument("--font", action="append", required=True)
ap.add_argument("--size", type=int, default=96); ap.add_argument("--width", type=int, default=1080)
ap.add_argument("--bg", default="#111111"); ap.add_argument("--ink", default="#ffffff"); ap.add_argument("--out", required=True)
a = ap.parse_args()
rows, missing = [], {}
for fp in a.font:
    f = ImageFont.truetype(fp, a.size)
    cmap = TTFont(fp, lazy=True).getBestCmap()
    miss = sorted({c for c in a.text if not c.isspace() and ord(c) not in cmap})
    missing[os.path.basename(fp)] = miss
    words, lines, cur = a.text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) > a.width - 80 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    rows.append((os.path.basename(fp), f, lines))
H = sum(30 + len(l) * int(a.size * 1.15) + 30 for _, _, l in rows)
im = Image.new("RGB", (a.width, H), a.bg); d = ImageDraw.Draw(im); y = 0
label = ImageFont.load_default()
for name, f, lines in rows:
    d.text((40, y + 8), name + ("  MISSING: " + "".join(missing[name]) if missing[name] else ""), fill="#e0a030", font=label); y += 30
    for l in lines:
        d.text((40, y), l, fill=a.ink, font=f); y += int(a.size * 1.15)
    y += 30
im.save(a.out)
print({"out": a.out, "missing_glyphs": missing})
