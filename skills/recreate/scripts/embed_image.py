#!/usr/bin/env python3
"""Turn images into raea-importable data-URL modules for canvas drawing.

  embed_image.py src/media/panel.png [more.png ...]   -> writes panel.gen.ts beside each image

Each module: export default { src: "data:image/png;base64,...", width, height }.
raea's canvas can only draw images it can size synchronously (data: URLs). Keep atlases
reasonably small (a few MB); downscale or crop to the region the shot needs first.
"""
import base64, mimetypes, os, sys
from PIL import Image

for p in sys.argv[1:]:
    w, h = Image.open(p).size
    mt = mimetypes.guess_type(p)[0] or "image/png"
    b64 = base64.b64encode(open(p, "rb").read()).decode()
    out = os.path.splitext(p)[0] + ".gen.ts"
    with open(out, "w") as f:
        f.write(f'export default {{ src: "data:{mt};base64,{b64}", width: {w}, height: {h} }};\n')
    print(f"{out}  {w}x{h}  {len(b64)//1024} KB")
