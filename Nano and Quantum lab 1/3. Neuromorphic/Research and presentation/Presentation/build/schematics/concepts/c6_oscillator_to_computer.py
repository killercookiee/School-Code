"""oscillator_to_computer (wide): the outlook in four steps, from one threshold switch to an
oscillator network whose phases are the solution of a problem.
Hot / Cold = metallic / insulating branch of the device; Amber, Sky, Purple = three oscillator phases."""
from kit import *

NAME = "oscillator_to_computer"
PW, GAP, X0, Y0, PH = 632, 80, 32, 36, 1104
CXS = [X0 + PW / 2 + k * (PW + GAP) for k in range(4)]
PHASE = [AMBER, SKY, PURPLE]


def sawtooth(x0, x1, y_lo, y_hi, period, shift=0.0, start_low=True):
    """relaxation waveform between y_lo (reset) and y_hi (set): RC charging, fast discharge"""
    pts = []
    tau = 0.62
    f_end = 1 - math.exp(-1 / tau)
    x = x0
    ph = shift % 1.0
    while x <= x1:
        f = (1 - math.exp(-ph / tau)) / f_end
        pts.append((x, y_lo + (y_hi - y_lo) * f))
        step = 2.0
        ph += step / period
        x += step
        if ph >= 1.0:
            pts.append((x - step, y_hi))
            pts.append((x - step + 3, y_lo))
            ph -= 1.0
    return pts


def osc_symbol(b, x, y, r, fill):
    b.append(circle(x, y, r, fill, INK, SW))
    s = r * 0.56
    b.append(poly([(x - s, y + s * 0.5), (x - s * 0.1, y - s * 0.6), (x - s * 0.1, y + s * 0.5),
                   (x + s * 0.8, y - s * 0.6), (x + s * 0.8, y + s * 0.5)], INK, SW))


def build():
    W, H = WIDE
    b = []
    titles = ["One device", "One oscillator", "Coupled oscillators", "Oscillator network"]
    lines_ = ["threshold switch", "relaxation oscillator", "phase locking", "phases encode the solution"]
    for k, cx in enumerate(CXS):
        b.append(rect(cx - PW / 2, Y0, PW, PH, MIST, None, 0, rx=8))
        b.append(text(cx, Y0 + 92, titles[k], FS_T, "middle", weight=600))
        b.append(text(cx, Y0 + PH - 50, lines_[k], FS, "middle"))
        if k < 3:
            xa = cx + PW / 2 + 10
            b.append(arrow(xa, Y0 + PH / 2, xa + GAP - 20, Y0 + PH / 2, INK, 9, 40))

    # ---------------- 1: the I-V loop of the device
    cx = CXS[0]
    ox, oy = cx - 214, 850
    sx, sy = 440, 560
    GH, GL, vs, vr, vmax = 0.14, 1.05, 0.66, 0.30, 0.84
    P = lambda v, i: (ox + v * sx, oy - i * sy)
    b.append(arrow(ox, oy, ox + 470, oy, INK, SW, 26))
    b.append(arrow(ox, oy, ox, oy - 560, INK, SW, 26))
    b.append(text(ox + 24, oy - 536, "Current, *I*", FS))
    b.append(text(ox + 474, oy + 132, "Voltage, *V*_{bias}", FS, "end"))
    b.append(line(*P(0, 0), *P(vs, vs * GH), COLD, CW))
    b.append(line(*P(vmax, vmax * GL), *P(vr, vr * GL), HOT, CW))
    b.append(line(*P(vs, vs * GH), *P(vs, vs * GL), HOT, CW, dash="2 16"))
    b.append(line(*P(vr, vr * GL), *P(vr, vr * GH), COLD, CW, dash="2 16"))
    b.append(mid_head(*P(0.40, 0.40 * GH), *P(0.54, 0.54 * GH), COLD, 30))
    b.append(mid_head(*P(vs, vs * GH), *P(vs, vs * GL), HOT, 30, t=0.52))
    b.append(mid_head(*P(0.60, 0.60 * GL), *P(0.48, 0.48 * GL), HOT, 30))
    b.append(mid_head(*P(vr, vr * GL), *P(vr, vr * GH), COLD, 30, t=0.60))
    x, y = P(vmax, vmax * GL)
    b.append(text(x - 30, y - 6, "LRS", FS, "end", HOT, 600))
    x, y = P(0.50, 0.50 * GH)
    b.append(text(x, y - 34, "HRS", FS, "middle", COLD, 600))
    for v, lab in ((vr, "*V*_{reset}"), (vs, "*V*_{set}")):
        x = ox + v * sx
        b.append(line(x, oy - 13, x, oy + 13, INK, SW, cap="butt"))
        b.append(text(x, oy + 60, lab, FS, "middle"))

    # ---------------- 2: device + resistor + capacitor, and its waveform
    cx = CXS[1]
    yt, yb = 304, 560
    xv, xr_, xc, xd = cx - 262, cx - 150, cx - 30, cx + 124
    ym = (yt + yb) / 2
    b.append(line(xv + 13, yt, xd, yt, INK, SW, cap="butt"))
    b.append(circle(xv, yt, 13, PAPER, INK, SW))
    b.append(text(xv, yt - 34, "*E*", FS, "middle"))            # [round 2] the source voltage is E, as on slide 16 (was V_0)
    b.append(res_h(xr_, yt, 124, 48))
    b.append(text(xr_, yt - 44, "*R*_{S}", FS, "middle"))
    b.append(line(xc, yb, xd, yb, INK, SW, cap="square"))
    b.append(line(xc, yt, xc, ym - 11, INK, SW, cap="butt"))
    b.append(line(xc, ym + 11, xc, yb, INK, SW, cap="butt"))
    b.append(line(xd, yt, xd, yb, INK, SW, cap="butt"))
    b.append(cap_v(xc, ym))
    b.append(text(xc - 56, ym + 16, "*C*", FS, "end"))
    b.append(vo2_v(xd, ym))
    b.append(text(xd + 48, ym + 16, "VO_{2}", FS, weight=600))
    b.append(ground((xc + xd) / 2, yb))
    b.append(dot(xc, yt))
    b.append(line(xd, yt, xd + 70, yt, INK, SW, cap="butt"))
    b.append(circle(xd + 83, yt, 13, PAPER, INK, SW))
    b.append(dot(xd, yt))
    b.append(text(xd + 76, yt - 34, "*V*_{bias}", FS, "middle"))
    # waveform
    ax, ay, aw, ah = cx - 262, 960, 400, 250
    b.append(arrow(ax, ay, ax + aw + 24, ay, INK, SW, 26))
    b.append(arrow(ax, ay, ax, ay - ah - 30, INK, SW, 26))
    b.append(text(ax + 22, ay - ah - 10, "*V*_{bias}", FS))
    b.append(text(ax + aw + 24, ay + 54, "Time, *t*", FS, "end"))
    y_lo, y_hi = ay - 40, ay - 196
    b.append(line(ax, y_hi, ax + aw, y_hi, HOT, 3, dash="12 9", cap="butt"))
    b.append(line(ax, y_lo, ax + aw, y_lo, COLD, 3, dash="12 9", cap="butt"))
    b.append(text(ax + aw + 14, y_hi + 15, "*V*_{set}", FS_S, fill=HOT))
    b.append(text(ax + aw + 14, y_lo + 15, "*V*_{reset}", FS_S, fill=COLD))
    slow, fast = split_drops(sawtooth(ax + 4, ax + aw - 8, y_lo, y_hi, 112), 100)
    for seg in slow:                        # slow charging (insulating), fast discharge (metallic)
        b.append(poly(seg, COLD, CW))
    for p, q in fast:
        b.append(line(*p, *q, HOT, CW))

    # ---------------- 3: two oscillators joined by a capacitor lock in anti-phase
    cx = CXS[2]
    yo, r = 318, 70
    xa_, xb_ = cx - 170, cx + 170
    b.append(line(xa_ + r, yo, cx - 11, yo, INK, SW, cap="butt"))
    b.append(line(cx + 11, yo, xb_ - r, yo, INK, SW, cap="butt"))
    b.append(cap_h(cx, yo))
    b.append(text(cx, yo - 58, "*C*_{c}", FS, "middle"))
    osc_symbol(b, xa_, yo, r, PHASE[0])
    osc_symbol(b, xb_, yo, r, PHASE[1])
    ax, aw = cx - 236, 452
    ya_, yb2 = 610, 856                     # base lines of the two traces
    amp, per = 124, 128
    b.append(arrow(ax, yb2 + 46, ax + aw + 24, yb2 + 46, INK, SW, 26))
    b.append(line(ax, yb2 + 46, ax, ya_ - amp - 34, INK, SW, cap="butt"))
    b.append(text(ax + 20, ya_ - amp - 30, "Voltage", FS))
    b.append(text(ax + aw + 24, yb2 + 100, "Time, *t*", FS, "end"))
    pa = sawtooth(ax + 4, ax + aw - 8, ya_, ya_ - amp, per, 0.5)
    pb = sawtooth(ax + 4, ax + aw - 8, yb2, yb2 - amp, per, 0.0)
    drops_a = [p[0] for p, q in zip(pa, pa[1:]) if q[1] - p[1] > amp * 0.8]
    drops_b = [p[0] for p, q in zip(pb, pb[1:]) if q[1] - p[1] > amp * 0.8]
    # half a period between the firing of the first and of the second oscillator
    xq1 = drops_a[0]
    xq2 = [x for x in drops_b if x > xq1][0]
    b.append(line(xq1, ya_ - amp - 4, xq1, yb2 + 46, SLATE, 3, dash="6 10", cap="butt"))
    b.append(line(xq2, ya_ + 14, xq2, yb2 + 46, SLATE, 3, dash="6 10", cap="butt"))
    b.append(poly(pa, PHASE[0], CW))
    b.append(poly(pb, PHASE[1], CW))
    yq = ya_ + 62
    b.append(arrow(xq1 + 4, yq, xq2 - 4, yq, INK, 3, 18, both=True))
    b.append(text(xq2 + 18, yq + 14, "half a period", FS_S))

    # ---------------- 4: a network whose phases colour a map
    cx = CXS[3]
    gx, gy, R, rn = cx, 420, 196, 44
    rim = [(gx + R * math.cos(math.radians(-90 + 60 * i)), gy + R * math.sin(math.radians(-90 + 60 * i)))
           for i in range(6)]
    for i in range(6):
        b.append(line(*rim[i], *rim[(i + 1) % 6], INK, SW))
        b.append(line(gx, gy, *rim[i], INK, SW))
    b.append(circle(gx, gy, rn, PHASE[0], INK, SW))
    for i, (x, y) in enumerate(rim):
        b.append(circle(x, y, rn, PHASE[1 + i % 2], INK, SW))
    # phase dial
    dx, dy, dr = cx - 156, 856, 96
    b.append(circle(dx, dy, dr, PAPER, INK, SW))
    for i, col in enumerate(PHASE):
        a = math.radians(-90 + 120 * i)
        b.append(arrow(dx, dy, dx + (dr - 8) * math.cos(a), dy + (dr - 8) * math.sin(a), col, 9, 34))
    b.append(dot(dx, dy, 9))
    b.append(tblock(dx + dr + 34, dy - 40, ["phase of", "each node:", "its colour"], FS))
    return save(NAME, WIDE, "\n".join(b))


if __name__ == "__main__":
    print(build())
