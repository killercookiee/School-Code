#!/usr/bin/env python
"""render.py <deck.pdf> : slide images (render/slide-NN.png, 110 dpi) and contact sheets (render/sheet-N.png)."""
import sys
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageFont

pdf = Path(sys.argv[1])
out = pdf.parent
for old in list(out.glob("slide-*.png")) + list(out.glob("sheet-*.png")):
    old.unlink()
doc = pymupdf.open(pdf)
thumbs = []
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=110)
    f = out / f"slide-{i + 1:02d}.png"
    pix.save(f)
    im = Image.open(f).convert("RGB")
    im.thumbnail((640, 360))
    thumbs.append(im)
cols, rows = 3, 3
try:
    font = ImageFont.truetype(str(Path.home() / "Library/Fonts/Inter-Bold.ttf"), 22)
except Exception:
    font = ImageFont.load_default()
for s in range(0, len(thumbs), cols * rows):
    part = thumbs[s:s + cols * rows]
    sheet = Image.new("RGB", (cols * 660 + 20, rows * 400 + 20), "#8a8f98")
    d = ImageDraw.Draw(sheet)
    for k, im in enumerate(part):
        x, y = 20 + (k % cols) * 660, 20 + (k // cols) * 400
        sheet.paste(im, (x, y + 30))
        d.text((x, y), f"slide {s + k + 1}", fill="white", font=font)
    sheet.save(out / f"sheet-{s // (cols * rows) + 1}.png")
print(f"{len(doc)} slides rendered into {out}")
