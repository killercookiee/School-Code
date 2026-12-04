#!/usr/bin/env python
"""figs.py : take figures out of a local PDF, or save a figure image from the web, with its credit.

  figs.py list <key|path.pdf>
        per page: the captions found ("Fig. 3", "Figure 2 |") and the embedded images with their place on the page.
  figs.py page <key|path.pdf> <page> <out.png> [--dpi 70]
        renders a whole page small, so you can LOOK at it (Read the PNG) and decide the crop.
  figs.py crop <key|path.pdf> <page> <ID> <name> x0 y0 x1 y1 [--dpi 200]
        crops the box given as FRACTIONS of the page (0 0 = top left, 1 1 = bottom right) and saves
        Research/figures/<ID>/<name>.png . Look at the result (Read it) and redo it if the figure is cut.
  figs.py url <image-url> <ID> <name>
        saves an image from the web (publisher figure file) as Research/figures/<ID>/<name>.<ext>;
        wide images are scaled down to 2000 px.
  figs.py credit <ID> <file> --key <bibkey> --fig "Fig. 2a" --licence "CC BY 4.0" --url <source address> --caption "<one line>"
        records the credit in Research/figures/<ID>/CREDITS.json (required for every figure that is not your own).

Keep every figure under about 1.5 MB. Prefer vector-free PNG crops at 200 dpi.
"""
import io
import json
import re
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
PAPERS = WS / "Research" / "papers"
FIGS = WS / "Research" / "figures"


def opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return v
    return default


def resolve(p):
    path = Path(p)
    if not path.exists():
        path = PAPERS / (p if p.endswith(".pdf") else p + ".pdf")
    if not path.exists():
        raise SystemExit(f"no such PDF: {p}")
    return path


def cmd_list(argv):
    import pymupdf
    doc = pymupdf.open(resolve(argv[0]))
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        caps = []
        for b in page.get_text("blocks"):
            t = b[4].strip().replace("\n", " ")
            if re.match(r"^(Fig\.|Figure|FIG\.|Extended Data Fig\.|Scheme|Table)\s*S?\d+", t):
                caps.append(f"    caption at y={b[1] / h:.2f}-{b[3] / h:.2f}: {t[:110]}")
        imgs = []
        for info in page.get_image_info():
            x0, y0, x1, y1 = info["bbox"]
            if (x1 - x0) * (y1 - y0) > 0.01 * w * h:
                imgs.append(f"    image box {x0 / w:.2f} {y0 / h:.2f} {x1 / w:.2f} {y1 / h:.2f}")
        draws = len(page.get_drawings()) if (caps and not imgs) else 0
        if caps or imgs:
            print(f"page {i + 1}:")
            print("\n".join(caps + imgs + ([f"    (vector figure: {draws} drawing objects, find the box by eye with 'page')"] if draws else [])))


def cmd_page(argv):
    import pymupdf
    dpi = int(opt(argv, "--dpi", 70))
    doc = pymupdf.open(resolve(argv[0]))
    pix = doc[int(argv[1]) - 1].get_pixmap(dpi=dpi)
    Path(argv[2]).parent.mkdir(parents=True, exist_ok=True)
    pix.save(argv[2])
    print(f"saved {argv[2]} ({pix.width}x{pix.height}); Read it to look at the page")


def cmd_crop(argv):
    import pymupdf
    dpi = int(opt(argv, "--dpi", 200))
    pdf, pno, tid, name = argv[0], int(argv[1]), argv[2], argv[3]
    x0, y0, x1, y1 = (float(v) for v in argv[4:8])
    page = pymupdf.open(resolve(pdf))[pno - 1]
    r = page.rect
    clip = pymupdf.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = page.get_pixmap(dpi=dpi, clip=clip)
    out = FIGS / tid / (name if name.endswith(".png") else name + ".png")
    out.parent.mkdir(parents=True, exist_ok=True)
    pix.save(out)
    print(f"saved {out} ({pix.width}x{pix.height}, {out.stat().st_size // 1024} kB); Read it to check nothing is cut")


def cmd_url(argv):
    import requests
    from PIL import Image
    url, tid, name = argv[0], argv[1], argv[2]
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}, timeout=60)
    ct = r.headers.get("content-type", "")
    if r.status_code != 200 or not ct.startswith("image/"):
        raise SystemExit(f"not an image (HTTP {r.status_code}, {ct})")
    out_dir = FIGS / tid
    out_dir.mkdir(parents=True, exist_ok=True)
    if "svg" in ct:
        out = out_dir / f"{name}.svg"
        out.write_bytes(r.content)
        print(f"saved {out} (SVG: convert with /opt/homebrew/bin/rsvg-convert -f pdf -o x.pdf x.svg before \\includegraphics)")
        return
    im = Image.open(io.BytesIO(r.content))
    if im.mode in ("P", "RGBA", "LA"):
        bg = Image.new("RGB", im.size, "white")
        im = im.convert("RGBA")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    if im.width > 2000:
        im = im.resize((2000, round(im.height * 2000 / im.width)), Image.LANCZOS)
    photo = "jpeg" in ct or "jpg" in ct
    out = out_dir / f"{name}.{'jpg' if photo else 'png'}"
    im.save(out, quality=90) if photo else im.save(out, optimize=True)
    print(f"saved {out} ({im.width}x{im.height}, {out.stat().st_size // 1024} kB)")


def cmd_credit(argv):
    tid, file = argv[0], argv[1]
    rec = {"file": file, "source_key": opt(argv, "--key"), "figure": opt(argv, "--fig"), "licence": opt(argv, "--licence", "unknown"),
           "url": opt(argv, "--url"), "caption": opt(argv, "--caption", "")}
    path = FIGS / tid / "CREDITS.json"
    data = json.loads(path.read_text()) if path.exists() else []
    data = [d for d in data if d.get("file") != file] + [rec]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"credit recorded ({len(data)} figures in {path})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
    else:
        {"list": cmd_list, "page": cmd_page, "crop": cmd_crop, "url": cmd_url, "credit": cmd_credit}[a[0]](a[1:])
