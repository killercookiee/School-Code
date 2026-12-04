"""vo2_transition (half): the insulator-metal transition of VO2 as a sketch.
Top: the vanadium chain in the monoclinic insulator (V atoms paired and tilted, electrons localised on
the pairs) and in the rutile metal (V atoms evenly spaced, electrons delocalised along the chain).
Bottom: resistance against temperature with the hysteresis loop. Cold = insulating / cooling,
Hot = metallic / heating, Sky = where the conduction electrons sit. A sketch: no measured values."""
from kit import *

NAME = "vo2_transition"


def chain(b, xc, yc, paired):
    a, n, r = 98, 6, 25
    x0 = xc - a * (n - 1) / 2
    b.append(line(x0 - 70, yc, x0 + a * (n - 1) + 70, yc, LINE, 3, dash="10 10", cap="butt"))
    if paired:
        dx, dy = 13, 13
        pts = [(x0 + a * k + (dx if k % 2 == 0 else -dx), yc + (-dy if k % 2 == 0 else dy)) for k in range(n)]
        for k in range(0, n, 2):                       # one localised electron pair per dimer
            (xa, ya), (xb, yb) = pts[k], pts[k + 1]
            ang = math.degrees(math.atan2(yb - ya, xb - xa))
            b.append(f'<ellipse cx="{(xa + xb) / 2:.1f}" cy="{(ya + yb) / 2:.1f}" rx="{(xb - xa) / 2 + 38:.1f}" '
                     f'ry="40" fill="{SKY}" transform="rotate({ang:.1f} {(xa + xb) / 2:.1f} {(ya + yb) / 2:.1f})"/>')
            b.append(line(xa, ya, xb, yb, INK, 7))
        fill = COLD
    else:
        pts = [(x0 + a * k, yc) for k in range(n)]
        b.append(rect(x0 - 48, yc - 40, a * (n - 1) + 96, 80, SKY, None, 0, rx=40))   # delocalised
        b.append(line(pts[0][0], yc, pts[-1][0], yc, INK, SW))
        fill = HOT
    for x, y in pts:
        b.append(circle(x, y, r, fill, INK, SW))


def key(b, xc, y, s):
    """a caption line that starts with the Sky swatch of the electrons"""
    w = 30 + 16 + width(s, FS)
    b.append(circle(xc - w / 2 + 15, y - 15, 15, SKY, None, 0))
    b.append(text(xc - w / 2 + 46, y, s, FS))


def build():
    W, H = HALF
    b = []
    xl, xr = 356, W - 356
    # ---- the two phases
    b.append(text(xl, 78, "Insulator", FS_T, "middle", COLD, 600))
    b.append(text(xl, 138, "monoclinic, below about 67 °C", FS, "middle", SLATE))
    b.append(text(xr, 78, "Metal", FS_T, "middle", HOT, 600))
    b.append(text(xr, 138, "rutile, above about 67 °C", FS, "middle", SLATE))
    yc = 256
    chain(b, xl, yc, True)
    chain(b, xr, yc, False)
    b.append(text(xl, 372, "V atoms in tilted pairs,", FS, "middle"))
    key(b, xl, 428, "electrons localised")
    b.append(text(xr, 372, "V atoms evenly spaced,", FS, "middle"))
    key(b, xr, 428, "electrons delocalised")   # [finishing pass] not "free": a correlated metal, not a free-electron gas
    # heating and cooling between them
    xm = W / 2
    b.append(arrow(xm - 62, yc - 26, xm + 62, yc - 26, HOT, 6, 30))
    b.append(text(xm, yc - 52, "heat", FS, "middle", HOT))
    b.append(arrow(xm + 62, yc + 26, xm - 62, yc + 26, COLD, 6, 30))
    b.append(text(xm, yc + 84, "cool", FS, "middle", COLD))

    # ---- resistance against temperature
    ax0, ax1, ay0, ay1 = 306, 926, 1004, 540
    b.append(arrow(ax0, ay0, ax1 + 30, ay0, INK, SW, 26))
    b.append(arrow(ax0, ay0, ax0, ay1 - 26, INK, SW, 26))
    b.append(text(ax0 - 44, (ay0 + ay1) / 2, "Resistance, *R* (log scale)", FS, "middle", rotate=-90))
    b.append(text(ax1 + 48, ay0 + 15, "Temperature, *T*", FS))
    yi0, yi1 = 602, 664          # insulating branch: falls slowly on heating (semiconductor)
    ym0, ym1 = 928, 944          # metallic branch
    xh, xc_ = 678, 578           # heating and cooling transitions
    xa, xb = ax0 + 26, ax1 - 10
    slope_i = (yi1 - yi0) / (xh - xa)
    yins = lambda x: yi0 + slope_i * (x - xa)
    ymet = lambda x: ym0 + (ym1 - ym0) * (x - xc_) / (xb - xc_)
    k = 16                       # half width of a transition
    # common parts in Ink
    b.append(line(xa, yins(xa), xc_ - k, yins(xc_ - k), INK, CW))
    b.append(line(xh + k, ymet(xh + k), xb, ymet(xb), INK, CW))
    # heating branch (Hot): stays insulating up to xh, then drops
    d = (f"M {xc_ - k} {yins(xc_ - k):.1f} L {xh - k} {yins(xh - k):.1f} "
         f"C {xh + 2} {yins(xh):.1f} {xh - 2} {ymet(xh):.1f} {xh + k} {ymet(xh + k):.1f}")
    b.append(path(d, HOT, CW))
    # cooling branch (Cold): stays metallic down to xc_, then rises
    d = (f"M {xh + k} {ymet(xh + k):.1f} L {xc_ + k} {ymet(xc_ + k):.1f} "
         f"C {xc_ - 2} {ymet(xc_):.1f} {xc_ + 2} {yins(xc_):.1f} {xc_ - k} {yins(xc_ - k):.1f}")
    b.append(path(d, COLD, CW))
    ymid = (yi1 + ym0) / 2
    b.append(head(xh, ymid + 30, 90, HOT, 32))
    b.append(head(xc_, ymid - 30, -90, COLD, 32))
    b.append(text(xh + 30, ymid + 8, "heating", FS, fill=HOT))
    b.append(text(xc_ - 30, ymid + 24, "cooling", FS, "end", COLD))
    b.append(text(xa + 6, yi0 - 30, "insulator", FS, fill=COLD, weight=600))
    b.append(text(xb, ym0 - 34, "metal", FS, "end", HOT, 600))
    # transition temperature
    xt = (xh + xc_) / 2
    b.append(line(xt, ay0 - 13, xt, ay0 + 13, INK, SW, cap="butt"))
    b.append(text(xt, ay0 + 58, "about 67 °C", FS, "middle"))
    # size of the jump
    xj = ax1 + 80
    b.append(arrow(xj, yins(xh) + 4, xj, ym1 - 4, SLATE, SW, 24, both=True))
    b.append(tblock(xj + 26, (yi1 + ym1) / 2 - 42, ["several", "orders of", "magnitude"], FS, fill=SLATE))
    return save(NAME, HALF, "\n".join(b))


if __name__ == "__main__":
    print(build())
