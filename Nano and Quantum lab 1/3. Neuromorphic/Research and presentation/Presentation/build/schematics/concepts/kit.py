"""Small SVG kit for the concept graphics (style: _workstation/SLIDE_STYLE.md).

Canvas is 240 px per inch of slide, so 13 pt on the slide = 43 px here.
Text mark-up used in every label:
    *V*        italic (mathematical symbol)
    _{set}     subscript (upright), _{*ji*} italic subscript
    ^{2}       superscript
"""
import math
import os
import subprocess

from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
ASSETS = os.path.join(PRES, "assets")
RSVG = "/opt/homebrew/bin/rsvg-convert"

# palette of SLIDE_STYLE.md
INK, SLATE, LINE, MIST, PAPER = "#13233A", "#4A5568", "#CBD2DC", "#F3F5F8", "#FFFFFF"
HOT, COLD, GREEN, AMBER, SKY, PURPLE = "#D55E00", "#0072B2", "#009E73", "#E69F00", "#56B4E9", "#CC79A7"

HALF = (1488, 1104)
WIDE = (2832, 1176)

FS = 44      # label, 13 pt on the slide
FS_S = 44    # smallest label: 13 pt as well (nothing on a slide goes below 13 pt)
FS_C = 46    # caption line under a panel
FS_T = 54    # panel heading
SW = 4       # outline stroke (1.2 pt)
CW = 7       # curve stroke (2.2 pt)
FONT = "Inter, Arial, sans-serif"

_FONT_DIRS = [os.path.expanduser("~/Library/Fonts"), os.path.join(ASSETS, "fonts")]
_FONT_FILES = {
    (400, False): "Inter-Regular.ttf", (400, True): "Inter-Italic.ttf",
    (500, False): "Inter-Medium.ttf", (500, True): "Inter-MediumItalic.ttf",
    (600, False): "Inter-SemiBold.ttf", (600, True): "Inter-SemiBoldItalic.ttf",
    (700, False): "Inter-Bold.ttf", (700, True): "Inter-BoldItalic.ttf",
}
_cache = {}


def _font(size, weight, italic):
    key = (int(round(size)), weight, italic)
    if key not in _cache:
        name = _FONT_FILES.get((weight, italic), "Inter-Regular.ttf")
        for d in _FONT_DIRS:
            p = os.path.join(d, name)
            if os.path.exists(p):
                _cache[key] = ImageFont.truetype(p, key[0])
                break
        else:
            _cache[key] = ImageFont.truetype(os.path.join(_FONT_DIRS[1], "Inter-Regular.ttf"), key[0])
    return _cache[key]


def tint(color, a):
    """flat mix of a palette colour with Paper (a = share of the colour): a calm, de-emphasised version"""
    c = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 + (v - 255) * a):02X}" for v in c)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def parse(s):
    """mark-up -> list of (text, italic, level) with level 0 normal, -1 subscript, +1 superscript"""
    runs = []

    def scan(part, level):
        italic = False
        buf = ""
        i = 0
        while i < len(part):
            c = part[i]
            if c == "*":
                if buf:
                    runs.append((buf, italic, level))
                    buf = ""
                italic = not italic
                i += 1
            elif c in "_^" and level == 0 and part[i + 1:i + 2] == "{":
                if buf:
                    runs.append((buf, italic, level))
                    buf = ""
                j = part.index("}", i)
                scan(part[i + 2:j], -1 if c == "_" else 1)
                i = j + 1
            else:
                buf += c
                i += 1
        if buf:
            runs.append((buf, italic, level))

    scan(s, 0)
    return runs


SUB = 0.72  # size of a subscript relative to the text


def width(s, size=FS, weight=400):
    w = 0.0
    for t, it, lvl in parse(s):
        fs = size if lvl == 0 else size * SUB
        w += _font(fs, weight, it).getlength(t)
    return w


def text(x, y, s, size=FS, anchor="start", fill=INK, weight=400, rotate=None, opacity=None):
    runs = parse(s)
    a = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-size="{size}"', f'fill="{fill}"',
         'xml:space="preserve"']
    if anchor != "start":
        a.append(f'text-anchor="{anchor}"')
    if weight != 400:
        a.append(f'font-weight="{weight}"')
    if rotate is not None:
        a.append(f'transform="rotate({rotate} {x:.1f} {y:.1f})"')
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    out = "<text " + " ".join(a) + ">"
    cur = 0.0
    for t, it, lvl in runs:
        target = {0: 0.0, -1: 0.24 * size, 1: -0.40 * size}[lvl]
        dy = target - cur
        cur = target
        b = []
        if abs(dy) > 1e-6:
            b.append(f'dy="{dy:.1f}"')
        if lvl:
            b.append(f'font-size="{size * SUB:.1f}"')
        if it:
            b.append('font-style="italic"')
        out += ("<tspan " + " ".join(b) + ">" if b else "<tspan>") + esc(t) + "</tspan>"
    return out + "</text>"


def wrap(s, size, maxw, weight=400):
    """greedy word wrap of a marked-up string (mark-up tokens must not contain spaces)"""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word) if cur else word
        if cur and width(trial, size, weight) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def tblock(x, y, lines, size=FS, lh=1.28, **kw):
    """several lines, the first baseline at y"""
    return "".join(text(x, y + i * size * lh, ln, size, **kw) for i, ln in enumerate(lines))


def rect(x, y, w, h, fill="none", stroke=INK, sw=SW, rx=8, dash=None, opacity=None):
    a = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"'
    if stroke and sw:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return a + "/>"


def line(x1, y1, x2, y2, stroke=INK, sw=SW, dash=None, cap="round", opacity=None):
    a = (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
         f'stroke-width="{sw}" stroke-linecap="{cap}"')
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return a + "/>"


def path(d, stroke=INK, sw=SW, fill="none", dash=None, cap="round", join="round", opacity=None):
    a = (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
         f'stroke-linecap="{cap}" stroke-linejoin="{join}"')
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return a + "/>"


def poly(pts, stroke=INK, sw=SW, fill="none", dash=None, opacity=None, close=False):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + (" Z" if close else "")
    return path(d, stroke, sw, fill, dash, opacity=opacity)


def circle(cx, cy, r, fill=PAPER, stroke=INK, sw=SW, opacity=None, dash=None):
    a = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"'
    if stroke and sw:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return a + "/>"


def head(x, y, ang, color=INK, size=26, opacity=None):
    """filled arrow head with its tip at (x, y), pointing along ang (degrees, SVG sense: +y is down)"""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    L, W = size, size * 0.42
    pts = [(x, y), (x - L * ux + W * px, y - L * uy + W * py), (x - L * ux - W * px, y - L * uy - W * py)]
    o = f' opacity="{opacity}"' if opacity is not None else ""
    return ('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) +
            f'" fill="{color}"{o}/>')


def arrow(x1, y1, x2, y2, color=INK, sw=SW, size=26, dash=None, both=False, opacity=None):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = math.radians(ang)
    cut = size * 0.85
    ex, ey = x2 - cut * math.cos(a), y2 - cut * math.sin(a)
    sx, sy = x1, y1
    out = ""
    if both:
        sx, sy = x1 + cut * math.cos(a), y1 + cut * math.sin(a)
        out += head(x1, y1, ang + 180, color, size, opacity)
    out += line(sx, sy, ex, ey, color, sw, dash, cap="butt", opacity=opacity)
    return out + head(x2, y2, ang, color, size, opacity)


def mid_head(x1, y1, x2, y2, color, size=28, t=0.5, opacity=None):
    """arrow head on a segment, at fraction t, pointing from 1 to 2 (sweep direction marker)"""
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = math.radians(ang)
    mx, my = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
    return head(mx + size * 0.5 * math.cos(a), my + size * 0.5 * math.sin(a), ang, color, size, opacity)


# ---- circuit symbols (IEC) -------------------------------------------------------------------

def res_h(cx, cy, w=120, h=46, fill=PAPER, stroke=INK):
    """IEC resistor box, horizontal, centred on the wire"""
    return rect(cx - w / 2, cy - h / 2, w, h, fill, stroke, SW, rx=4)


def res_v(cx, cy, w=46, h=120, fill=PAPER, stroke=INK):
    return rect(cx - w / 2, cy - h / 2, w, h, fill, stroke, SW, rx=4)


def vo2_v(cx, cy, w=56, h=136):
    """the VO2 threshold switch exactly as in the circuit schematics of this deck
    (build/schematics/svgkit.py, device(vertical=True)): an IEC box, the upper half Cold
    (insulating, HRS) and the lower half Hot (metallic, LRS)"""
    x, y = cx - w / 2, cy - h / 2
    return (rect(x, y, w, h, COLD, None, 0, rx=3)
            + f'<path d="M {x:.1f} {cy:.1f} H {x + w:.1f} V {y + h - 3:.1f} Q {x + w:.1f} {y + h:.1f} '
              f'{x + w - 3:.1f} {y + h:.1f} H {x + 3:.1f} Q {x:.1f} {y + h:.1f} {x:.1f} {y + h - 3:.1f} Z" '
              f'fill="{HOT}"/>'
            + rect(x, y, w, h, "none", INK, SW, rx=4))


def split_drops(pts, jump):
    """cut a relaxation waveform into its slow (charging) pieces and its fast drops"""
    slow, fast, cur = [], [], [pts[0]]
    for p, q in zip(pts, pts[1:]):
        if q[1] - p[1] > jump:
            slow.append(cur)
            fast.append((p, q))
            cur = [q]
        else:
            cur.append(q)
    slow.append(cur)
    return slow, fast


def cap_v(cx, cy, plate=74, gap=22, stroke=INK):
    """capacitor in a vertical wire: two horizontal plates centred at (cx, cy)"""
    return (line(cx - plate / 2, cy - gap / 2, cx + plate / 2, cy - gap / 2, stroke, SW + 2, cap="butt") +
            line(cx - plate / 2, cy + gap / 2, cx + plate / 2, cy + gap / 2, stroke, SW + 2, cap="butt"))


def cap_h(cx, cy, plate=74, gap=22, stroke=INK):
    """capacitor in a horizontal wire: two vertical plates"""
    return (line(cx - gap / 2, cy - plate / 2, cx - gap / 2, cy + plate / 2, stroke, SW + 2, cap="butt") +
            line(cx + gap / 2, cy - plate / 2, cx + gap / 2, cy + plate / 2, stroke, SW + 2, cap="butt"))


def ground(cx, cy, stroke=INK):
    """ground symbol hanging below (cx, cy)"""
    out = line(cx, cy, cx, cy + 22, stroke, SW, cap="butt")
    for i, w in enumerate((60, 38, 16)):
        out += line(cx - w / 2, cy + 22 + i * 13, cx + w / 2, cy + 22 + i * 13, stroke, SW, cap="butt")
    return out


def dot(cx, cy, r=9, fill=INK):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"/>'


# ---- document ---------------------------------------------------------------------------------

def svg(size, body, defs=""):
    w, h = size
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}">\n'
            + (f"<defs>{defs}</defs>\n" if defs else "")
            + f'<rect width="{w}" height="{h}" fill="{PAPER}"/>\n'
            + body + "\n</svg>\n")


def save(name, size, body, defs=""):
    """write assets/<name>.svg and assets/<name>.png (PNG at the canvas width)"""
    os.makedirs(ASSETS, exist_ok=True)
    p_svg = os.path.join(ASSETS, name + ".svg")
    p_png = os.path.join(ASSETS, name + ".png")
    with open(p_svg, "w", encoding="utf-8") as f:
        f.write(svg(size, body, defs))
    subprocess.run([RSVG, "-w", str(size[0]), "-o", p_png, p_svg], check=True)
    return p_png
