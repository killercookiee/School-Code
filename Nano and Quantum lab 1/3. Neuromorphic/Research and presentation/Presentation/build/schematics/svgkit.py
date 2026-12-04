"""svgkit.py : small helpers for the hand-drawn schematics of the talk (style: _workstation/SLIDE_STYLE.md).

The canvases are 240 px per inch of slide, so 13 pt on the slide = 43 px here: labels are 44-48 px,
strokes 4 px, corner radius 8 px (the style file gives these numbers for a 1600 px wide slide, i.e. halved).

Text markup used by Canvas.text():   *V*  italic      _{bias}  subscript      ^{2}  superscript
Text widths are measured with the Inter font files, so labels can be centred, laid out in formulas and
checked for collisions (Canvas.check()).
"""
import math
import os
import re
import subprocess
from functools import lru_cache

from PIL import ImageFont

INK, SLATE, LINE, MIST, PAPER = "#13233A", "#4A5568", "#CBD2DC", "#F3F5F8", "#FFFFFF"
HOT, COLD, GREEN, AMBER, SKY, PURPLE = "#D55E00", "#0072B2", "#009E73", "#E69F00", "#56B4E9", "#CC79A7"
FONT = "Inter, Arial, sans-serif"
RSVG = "/opt/homebrew/bin/rsvg-convert"
FONT_DIR = os.path.expanduser("~/Library/Fonts")
_WNAME = {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold"}

SUB_SCALE, SUB_DY, SUP_DY = 0.72, 0.26, -0.40


@lru_cache(maxsize=None)
def _font(weight, italic, size10):
    name = _WNAME[weight]
    if italic:
        name = "Italic" if name == "Regular" else name + "Italic"
    return ImageFont.truetype(os.path.join(FONT_DIR, f"Inter-{name}.ttf"), size10 / 10)


def parse(s):
    """'*V*_{bias} = 2 V' -> [(text, italic, pos)] with pos in n / sub / sup"""
    runs = []
    for m in re.finditer(r"\*([^*]+)\*|_\{([^}]*)\}|\^\{([^}]*)\}|([^*_^]+|[_^])", s):
        if m.group(1) is not None:
            runs.append((m.group(1), True, "n"))
        elif m.group(2) is not None:
            runs.append((m.group(2), False, "sub"))
        elif m.group(3) is not None:
            runs.append((m.group(3), False, "sup"))
        else:
            runs.append((m.group(4), False, "n"))
    return runs


def width(s, size=44, weight=400):
    w = 0.0
    for t, it, pos in parse(s):
        sz = size * (SUB_SCALE if pos != "n" else 1)
        w += _font(weight, it, round(sz * 10)).getlength(t)
    return w


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Canvas:
    def __init__(self, w, h, name):
        self.w, self.h, self.name = w, h, name
        self.el = []
        self.defs = []
        self.boxes = []          # (x0, y0, x1, y1, text) of every text, for the collision check
        self._clip = 0

    # ------------------------------------------------------------------ primitives
    def add(self, s):
        self.el.append(s)

    def rect(self, x, y, w, h, fill=PAPER, stroke=INK, sw=4, rx=8, extra=""):
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}" {st} {extra}/>')

    def line(self, x1, y1, x2, y2, stroke=INK, sw=4, dash=None, cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}"{d}/>')

    def poly(self, pts, stroke=INK, sw=4, fill="none", close=False, dash=None, join="round", cap="round"):
        p = " ".join(f"{x:g},{y:g}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        d = f' stroke-dasharray="{dash}"' if dash else ""
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
        self.add(f'<{tag} points="{p}" fill="{fill}" {st} stroke-linejoin="{join}" stroke-linecap="{cap}"{d}/>')

    def path(self, d, stroke=INK, sw=4, fill="none", dash=None, cap="round", extra=""):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
        self.add(f'<path d="{d}" fill="{fill}" {st} stroke-linejoin="round" stroke-linecap="{cap}"{ds} {extra}/>')

    def circle(self, x, y, r, fill=INK, stroke=None, sw=4):
        st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" {st}/>')

    def clip_rect(self, x, y, w, h, rx=0):
        self._clip += 1
        cid = f"clip{self._clip}"
        self.defs.append(f'<clipPath id="{cid}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}"/></clipPath>')
        return f'clip-path="url(#{cid})"'

    def group_open(self, extra=""):
        self.add(f"<g {extra}>")

    def group_close(self):
        self.add("</g>")

    # ------------------------------------------------------------------ text
    def text(self, x, y, s, size=44, anchor="start", weight=400, fill=INK, check=True):
        runs = parse(s)
        out = [f'<text xml:space="preserve" x="{x:g}" y="{y:g}" font-family="{FONT}" font-size="{size:g}" '
               f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">']
        shift = 0.0
        for t, it, pos in runs:
            target = {"n": 0.0, "sub": SUB_DY * size, "sup": SUP_DY * size}[pos]
            a = ""
            if it:
                a += ' font-style="italic"'
            if abs(target - shift) > 1e-6:
                a += f' dy="{target - shift:.1f}"'
            if pos != "n":
                a += f' font-size="{size * SUB_SCALE:.1f}"'
            out.append(f"<tspan{a}>{esc(t)}</tspan>")
            shift = target
        out.append("</text>")
        self.add("".join(out))
        w = width(s, size, weight)
        x0 = x if anchor == "start" else (x - w / 2 if anchor == "middle" else x - w)
        has_sub = any(p == "sub" for _, _, p in runs)
        if check:
            self.boxes.append((x0, y - 0.74 * size, x0 + w, y + (0.42 if has_sub else 0.22) * size, s))
        return w

    def frac(self, xc, ybar, num, den, size=48, weight=400, fill=INK):
        """stacked fraction centred on xc, bar at ybar; returns its width"""
        w = max(width(num, size, weight), width(den, size, weight)) + 0.5 * size
        self.text(xc, ybar - 0.50 * size, num, size, "middle", weight, fill)
        self.text(xc, ybar + 1.06 * size, den, size, "middle", weight, fill)
        self.line(xc - w / 2, ybar, xc + w / 2, ybar, fill, 4)
        return w

    def formula(self, x, ybar, items, size=48, weight=400, fill=INK, anchor="start", gap=0.18):
        """items: strings (inline text on the baseline ybar + 0.36 size), ('frac', num, den), ('(', h) / (')', h)
        tall brackets of height h around the bar, ('sp', px). Returns the total width."""
        def wid(it):
            if isinstance(it, str):
                return width(it, size, weight)
            if it[0] == "frac":
                return max(width(it[1], size, weight), width(it[2], size, weight)) + 0.5 * size
            if it[0] in "()":
                return 0.34 * size
            return it[1]
        total = sum(wid(i) for i in items) + gap * size * (len(items) - 1)
        cx = x if anchor == "start" else (x - total / 2 if anchor == "middle" else x - total)
        for it in items:
            w = wid(it)
            if isinstance(it, str):
                self.text(cx, ybar + 0.36 * size, it, size, "start", weight, fill)
            elif it[0] == "frac":
                self.frac(cx + w / 2, ybar, it[1], it[2], size, weight, fill)
            elif it[0] in "()":
                h = it[1]
                xa, xb = (cx + w, cx + 0.12 * size) if it[0] == "(" else (cx, cx + w - 0.12 * size)
                self.path(f"M{xa:.1f},{ybar - h / 2:.1f} Q{2 * xb - xa:.1f},{ybar:.1f} {xa:.1f},{ybar + h / 2:.1f}", fill, 4)
            cx += w + gap * size
        return total

    # ------------------------------------------------------------------ arrows
    def head(self, x, y, ang, L=28, W=22, fill=INK):
        """filled arrow head with its tip at (x, y), pointing along ang (radians, SVG axes)"""
        c, s = math.cos(ang), math.sin(ang)
        bx, by = x - L * c, y - L * s
        pts = [(x, y), (bx - W / 2 * s, by + W / 2 * c), (bx + W / 2 * s, by - W / 2 * c)]
        self.poly(pts, None, 0, fill, close=True)

    def arrow(self, x1, y1, x2, y2, stroke=INK, sw=4, L=28, W=22, both=False, dash=None):
        ang = math.atan2(y2 - y1, x2 - x1)
        c, s = math.cos(ang), math.sin(ang)
        ex, ey = x2 - 0.8 * L * c, y2 - 0.8 * L * s
        sx, sy = (x1 + 0.8 * L * c, y1 + 0.8 * L * s) if both else (x1, y1)
        self.line(sx, sy, ex, ey, stroke, sw, dash, cap="butt")
        self.head(x2, y2, ang, L, W, stroke)
        if both:
            self.head(x1, y1, ang + math.pi, L, W, stroke)

    # ------------------------------------------------------------------ circuit symbols
    def wire(self, pts, stroke=INK, sw=4):
        self.poly(pts, stroke, sw, join="miter", cap="square")

    def dot(self, x, y, r=10, fill=INK):
        self.circle(x, y, r, fill)

    def terminal(self, x, y, r=11):
        self.circle(x, y, r, PAPER, INK, 4)

    def resistor(self, xc, yc, vertical=False, L=176, T=76, fill=PAPER):
        w, h = (T, L) if vertical else (L, T)
        self.rect(xc - w / 2, yc - h / 2, w, h, fill, INK, 4, 6)

    def device(self, xc, yc, vertical=False, L=176, T=76):
        """the VO2 memristor: an IEC resistor box, one half Cold (insulating, HRS) and one half Hot (metallic, LRS);
        the same symbol as in the concept schematics of the deck (build/schematics/concepts)"""
        w, h = (T, L) if vertical else (L, T)
        x, y = xc - w / 2, yc - h / 2
        clip = self.clip_rect(x, y, w, h, 6)
        second = (f'<rect x="{x:g}" y="{yc:g}" width="{w:g}" height="{h / 2:g}" fill="{HOT}"/>' if vertical else
                  f'<rect x="{xc:g}" y="{y:g}" width="{w / 2:g}" height="{h:g}" fill="{HOT}"/>')
        self.add(f'<g {clip}><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{COLD}"/>{second}</g>')
        self.rect(x, y, w, h, "none", INK, 4, 6)

    def ground(self, x, y, stub=26):
        """ground symbol hanging from (x, y)"""
        if stub:
            self.line(x, y, x, y + stub, INK, 4, cap="butt")
        for k, half in enumerate((34, 22, 10)):
            self.line(x - half, y + stub + 14 * k, x + half, y + stub + 14 * k, INK, 4)

    def capacitor(self, xc, yc, half=46, gap=26):
        """capacitor in a vertical wire: two horizontal plates centred on (xc, yc)"""
        self.line(xc - half, yc - gap / 2, xc + half, yc - gap / 2, INK, 6, cap="butt")
        self.line(xc - half, yc + gap / 2, xc + half, yc + gap / 2, INK, 6, cap="butt")

    def coax(self, x1, x2, y, h=52, fill=MIST):
        """coaxial line as a capsule around the signal wire"""
        self.rect(x1, y - h / 2, x2 - x1, h, fill, INK, 4, h / 2)
        self.line(x1 + h * 0.55, y, x2 - h * 0.55, y, INK, 4, cap="butt")

    def pulse_glyph(self, x, ybase, w, h_pre, h_main, h_post, stroke=INK, sw=5):
        """small picture of the pulse sequence: pre-pulse, programming pulse, after-pulse"""
        a = [0.0, 0.10, 0.28, 0.44, 0.90, 1.0]
        xs = [x + w * f for f in a]
        pts = [(xs[0], ybase), (xs[1], ybase), (xs[1], ybase - h_pre), (xs[2], ybase - h_pre), (xs[2], ybase - h_main),
               (xs[3], ybase - h_main), (xs[3], ybase - h_post), (xs[4], ybase - h_post), (xs[4], ybase), (xs[5], ybase)]
        self.poly(pts, stroke, sw, join="miter", cap="butt")

    # ------------------------------------------------------------------ output
    def svg(self):
        defs = f"<defs>{''.join(self.defs)}</defs>\n" if self.defs else ""
        body = "\n".join(self.el)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">\n'
                f'<title>{esc(self.name)}</title>\n{defs}<rect width="{self.w}" height="{self.h}" fill="{PAPER}"/>\n{body}\n</svg>\n')

    def check(self, margin=14):
        """report texts that leave the canvas or overlap each other"""
        bad = []
        for i, (x0, y0, x1, y1, s) in enumerate(self.boxes):
            if x0 < margin or y0 < margin or x1 > self.w - margin or y1 > self.h - margin:
                bad.append(f"  outside canvas: '{s}' ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})")
            for (a0, b0, a1, b1, t) in self.boxes[i + 1:]:
                if x0 < a1 and a0 < x1 and y0 < b1 and b0 < y1:
                    bad.append(f"  overlap: '{s}' ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f}) x '{t}' ({a0:.0f},{b0:.0f},{a1:.0f},{b1:.0f})")
        return bad

    def save(self, out_dir):
        os.makedirs(out_dir, exist_ok=True)
        svg_path = os.path.join(out_dir, self.name + ".svg")
        png_path = os.path.join(out_dir, self.name + ".png")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(self.svg())
        subprocess.run([RSVG, "-w", str(self.w), "-o", png_path, svg_path], check=True)
        bad = self.check()
        print(f"{self.name}: {self.w} x {self.h}, {len(self.boxes)} texts" + (", CHECK:" if bad else ", text check ok"))
        for b in bad:
            print(b)
        return png_path
