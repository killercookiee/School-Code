"""three_families (half): the landscape of neuromorphic hardware as three cards, with the two
families that this lab exercise touches marked. Amber = stored weight, Hot = spike (firing),
Amber / Sky = two oscillator phases, as in the other concept graphics."""
from kit import *

NAME = "three_families"


def icon_crossbar(b, cx, cy):
    s, n = 100, 3
    half = s * (n - 1) / 2 + 56
    for k in range(n):
        o = (k - 1) * s
        b.append(line(cx + o, cy - half, cx + o, cy + half, SLATE, 6, cap="butt"))
    for k in range(n):
        o = (k - 1) * s
        b.append(line(cx - half, cy + o, cx + half, cy + o, INK, 6, cap="butt"))
    for i in range(n):
        for j in range(n):
            b.append(rect(cx + (i - 1) * s - 19, cy + (j - 1) * s - 19, 38, 38, AMBER, INK, SW, rx=4))


def icon_spikes(b, cx, cy):
    x0, x1, yb = cx - 170, cx + 170, cy + 96
    b.append(arrow(x0, yb, x1 + 14, yb, INK, SW, 24))
    b.append(line(x0, yb, x0, cy - 122, INK, SW, cap="butt"))
    base = yb - 30
    d = f"M {x0} {base}"
    for xs in (x0 + 62, x0 + 150, x0 + 196, x0 + 290):
        d += f" L {xs - 9} {base} L {xs} {cy - 104} L {xs + 9} {base}"
    d += f" L {x1 - 6} {base}"
    b.append(path(d, HOT, CW, join="miter"))


def icon_waves(b, cx, cy):
    x0, x1 = cx - 170, cx + 170
    yb = cy + 96
    b.append(arrow(x0, yb, x1 + 14, yb, INK, SW, 24))
    b.append(line(x0, yb, x0, cy - 122, INK, SW, cap="butt"))
    amp, per = 46, 136
    for ym, shift, col in ((cy - 62, 0.0, AMBER), (cy + 18, 0.5, SKY)):
        pts = [(x, ym - amp * math.sin(2 * math.pi * ((x - x0) / per + shift)))
               for x in range(int(x0 + 6), int(x1 - 6) + 1, 3)]
        b.append(poly(pts, col, CW))


def build():
    W, H = HALF
    b = []
    cw, gap, x0 = 456, 30, 30
    yt, ch = 70, 1004
    cards = [
        ("In-memory", "computing", ["non-volatile", "memristor", "crossbars"], ["the synapses"],
         icon_crossbar, False),
        ("Spiking", "neurons", ["volatile", "threshold switches", "or CMOS"], ["the neurons"],
         icon_spikes, True),
        ("Oscillator", "computing", ["networks of", "coupled", "oscillators"], ["physics solves", "the problem"],
         icon_waves, True),
    ]
    for k, (t1, t2, body, role, icon, lab) in enumerate(cards):
        x = x0 + k * (cw + gap)
        cx = x + cw / 2
        b.append(rect(x, yt, cw, ch, MIST, HOT if lab else LINE, SW if lab else 3, rx=8))
        icon(b, cx, yt + 250)
        b.append(text(cx, yt + 500, t1, 52, "middle", weight=600))
        b.append(text(cx, yt + 562, t2, 52, "middle", weight=600))
        for ln in body:
            assert width(ln, FS) <= cw - 36, (ln, width(ln, FS))
        b.append(tblock(cx, yt + 648, body, FS, anchor="middle", fill=SLATE))
        yh = yt + 824                                     # hairline, then what the family stands for
        b.append(line(cx - 60, yh, cx + 60, yh, LINE, 3))
        yr = yh + (110 if len(role) == 1 else 82)
        b.append(tblock(cx, yr, role, FS, anchor="middle", weight=600))
        if lab:
            pw_, ph_ = 216, 64
            b.append(rect(cx - pw_ / 2, yt - ph_ / 2, pw_, ph_, HOT, None, 0, rx=32))
            b.append(text(cx, yt + 15, "this lab", FS_S, "middle", PAPER, 600))
    return save(NAME, HALF, "\n".join(b))


if __name__ == "__main__":
    print(build())
