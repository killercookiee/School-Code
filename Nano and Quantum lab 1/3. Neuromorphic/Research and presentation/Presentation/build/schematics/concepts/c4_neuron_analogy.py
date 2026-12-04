"""neuron_analogy (wide): integrate - fire - reset in a biological neuron (top row) and in the
circuit of one VO2 threshold switch with a capacitor (bottom row), each with its trace against time.
Hot = firing / metallic, Cold = insulating, Sky = membrane potential below threshold.
Numbers on the graphic: V_set and V_reset of device R5C5 (lab report, task 2)."""
from kit import *

NAME = "neuron_analogy"
V_SET, V_RESET = 2.79, 0.29      # V, own data (I-V loops of device R5C5)

CELLW = 570
CX = [425, 1025, 1625]
X0, X1 = 2130, 2580              # trace plots: axis and right end


def badge(b, x, y, n, r=26, fill=INK):
    """step number on a trace: the digit is 44 px = 13 pt, like every other label"""
    b.append(circle(x, y, r, fill, None, 0))
    b.append(text(x, y + 16, str(n), FS, "middle", PAPER, 600))


def captions(b, cx, y, lines):
    for ln in lines:
        assert width(ln, FS) <= CELLW, (ln, width(ln, FS))
    b.append(tblock(cx, y, lines, FS, anchor="middle"))


# ------------------------------------------------------------------ top row: the neuron
def neuron(b, defs, k, cx, level, firing, pulses, spike_at):
    sx, sy, r = cx - 40, 286, 96
    # dendrites (inputs) with their arriving pulses
    for dy, ang in ((-88, 180 + 27), (0, 180), (88, 180 - 27)):
        x1, y1 = cx - 272, sy + dy
        x2 = sx + (r + 4) * math.cos(math.radians(ang))
        y2 = sy + (r + 4) * math.sin(math.radians(ang))
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = uy, -ux                       # normal pointing up on the page
        if ny > 0:
            nx, ny = -nx, -ny
        pts = [(x1, y1)]
        if pulses:
            t = {-88: 0.34, 0: 0.60, 88: 0.44}[dy] * L
            pts += [(x1 + ux * (t - 15), y1 + uy * (t - 15)),
                    (x1 + ux * t, y1 + uy * t - 38),          # upright pulse on the sloping line
                    (x1 + ux * (t + 15), y1 + uy * (t + 15))]
        pts.append((x2 - ux * 18, y2 - uy * 18))
        b.append(poly(pts, INK, SW))
        b.append(head(x2, y2, math.degrees(math.atan2(uy, ux)), INK, 22))
    # axon, with the outgoing spike when there is one
    ax1, ax2 = sx + r, cx + 262
    pts = [(ax1, sy)]
    if spike_at is not None:
        xs = spike_at
        pts += [(xs - 18, sy), (xs, sy - 84), (xs + 18, sy)]
    pts.append((ax2, sy))
    b.append(poly(pts, INK, SW))
    if spike_at is not None:
        b.append(poly([(xs - 18, sy), (xs, sy - 84), (xs + 18, sy)], HOT, CW))
        b.append(arrow(xs + 30, sy - 46, xs + 82, sy - 46, HOT, SW, 22))
    b.append(dot(ax2, sy, 11))
    # soma: the level of the filling is the membrane potential
    defs.append(f'<clipPath id="soma{k}"><circle cx="{sx}" cy="{sy}" r="{r}"/></clipPath>')
    b.append(circle(sx, sy, r, PAPER, None, 0))
    ylev = sy + r - level * 2 * r
    yth = sy + r - 0.78 * 2 * r
    b.append(f'<rect x="{sx - r}" y="{ylev:.1f}" width="{2 * r}" height="{sy + r - ylev:.1f}" '
             f'fill="{HOT if firing else SKY}" clip-path="url(#soma{k})"/>')
    b.append(f'<line x1="{sx - r}" y1="{yth:.1f}" x2="{sx + r}" y2="{yth:.1f}" stroke="{INK}" '
             f'stroke-width="3" stroke-dasharray="12 9" clip-path="url(#soma{k})"/>')
    b.append(circle(sx, sy, r, "none", INK, SW))
    return sx, sy, r, yth


# ------------------------------------------------------------------ bottom row: the circuit
def circuit(b, cx, state, vlabel, leak_label=False):
    """state: 'charge' (device insulating, C charges) or 'fire' (device metallic, C discharges)"""
    yt, yb = 664, 912
    xi, xc, xd, xo = cx - 276, cx - 152, cx + 28, cx + 112
    ym = (yt + yb) / 2
    fire = state == "fire"
    loop = HOT if fire else INK
    lw = 6 if fire else SW
    # input
    b.append(line(xi + 13, yt, xc, yt, INK, SW, cap="butt"))
    b.append(circle(xi, yt, 13, PAPER, INK, SW))
    b.append(head(xi + 92, yt, 0, INK, 26))
    b.append(text(xi + 62, yt - 30, "*I*_{in}", FS, "middle"))
    # output node
    b.append(line(xd, yt, xo - 13, yt, INK, SW, cap="butt"))
    b.append(circle(xo, yt, 13, PAPER, INK, SW))
    b.append(text(xo + 28, yt + 16, vlabel, FS))
    # the mesh: capacitor branch, top rail, device branch, bottom rail
    b.append(line(xc, yt, xd, yt, loop, lw, cap="square"))
    b.append(line(xc, yb, xd, yb, loop, lw, cap="square"))
    b.append(line(xc, yt, xc, ym - 11, loop, lw, cap="butt"))
    b.append(line(xc, ym + 11, xc, yb, loop, lw, cap="butt"))
    b.append(line(xd, yt, xd, ym - 68, loop, lw, cap="butt"))
    b.append(line(xd, ym + 68, xd, yb, loop, lw, cap="butt"))
    b.append(cap_v(xc, ym))
    b.append(text(xc - 58, ym + 16, "*C*", FS, "end"))
    b.append(res_v(xd, ym, 54, 136, HOT if fire else COLD))
    b.append(text(xd + 48, ym - 8, "VO_{2}", FS, weight=600))
    b.append(text(xd + 48, ym + 48, "metallic" if fire else "insulating", FS, fill=HOT if fire else COLD))
    b.append(ground((xc + xd) / 2 + 42, yb))
    b.append(dot(xc, yt))
    b.append(dot(xd, yt))
    # currents
    if fire:
        b.append(head(xc, yt + 34, -90, HOT, 30))               # out of the capacitor
        b.append(head((xc + xd) / 2 + 16, yt, 0, HOT, 30))
        b.append(head(xd, yt + 52, 90, HOT, 30))                # through the device
        b.append(head((xc + xd) / 2 - 52, yb, 180, HOT, 30))
    else:
        b.append(head(xc, yt + 62, 90, INK, 26))                # into the capacitor
        b.append(head(xd, yt + 50, 90, SLATE, 18))              # small leak through the HRS
        if leak_label:
            b.append(text(xd - 22, yt + 50, "leak", FS_S, "end", SLATE))


def build():
    W, H = WIDE
    b, defs = [], []

    # column heads
    for k, (cx, name) in enumerate(zip(CX, ["Integrate", "Fire", "Reset"])):
        wtot = 60 + 22 + width(name, FS_T, 600)
        x = cx - wtot / 2
        b.append(circle(x + 30, 60, 30, INK, None, 0))
        b.append(text(x + 30, 76, str(k + 1), 44, "middle", PAPER, 600))
        b.append(text(x + 82, 79, name, FS_T, weight=600))
    xt = (X0 + X1) / 2
    b.append(text(xt, 79, "Against time", FS_T, "middle", weight=600))

    # row labels
    b.append(text(84, 300, "Biological neuron", FS, "middle", SLATE, 600, rotate=-90))
    b.append(text(84, 800, "VO_{2} circuit", FS, "middle", SLATE, 600, rotate=-90))
    b.append(line(140, 588, W - 40, 588, LINE, 3))

    # ---- top row
    sx, sy, r, yth = neuron(b, defs, 0, CX[0], 0.46, False, True, None)
    b.append(line(sx + r + 6, yth, sx + r + 34, yth, INK, 3, dash="12 9", cap="butt"))
    b.append(text(sx + r + 46, yth + 15, "threshold", FS))
    neuron(b, defs, 1, CX[1], 0.78, True, False, CX[1] + 92)     # the spike starts at the cell body
    neuron(b, defs, 2, CX[2], 0.14, False, False, CX[2] + 156)   # ... and has travelled on
    captions(b, CX[0], 478, ["inputs raise the", "membrane potential"])
    captions(b, CX[1], 478, ["the potential reaches the", "threshold: a spike starts"])
    captions(b, CX[2], 478, ["the spike travels on,", "the potential resets"])

    # membrane potential against time
    ya, ytop = 446, 168
    rest, thr, peak, under = 388, 276, 186, 422
    b.append(arrow(X0, ya, X1 + 14, ya, INK, SW, 24))
    b.append(line(X0, ya, X0, ytop, INK, SW, cap="butt"))
    b.append(text(X0 - 6, ytop - 24, "Membrane potential", FS))
    b.append(text(X1 + 14, ya + 52, "Time, *t*", FS, "end"))
    b.append(line(X0, thr, X1, thr, INK, 3, dash="12 9", cap="butt"))
    b.append(text(X1 + 14, thr + 15, "threshold", FS))
    x = X0
    d = (f"M {x} {rest} L {x + 56} {rest} "
         f"C {x + 62} {rest - 30} {x + 68} {rest - 36} {x + 76} {rest - 36} L {x + 104} {rest - 30} "
         f"C {x + 110} {rest - 62} {x + 116} {rest - 70} {x + 124} {rest - 70} L {x + 152} {rest - 64} "
         f"C {x + 160} {rest - 100} {x + 168} {thr} {x + 176} {thr} "
         f"C {x + 190} {thr - 6} {x + 194} {peak} {x + 202} {peak} "
         f"C {x + 212} {peak} {x + 216} {under} {x + 236} {under} "
         f"C {x + 262} {under} {x + 290} {rest} {x + 340} {rest} L {X1 - 6} {rest}")
    b.append(path(d, INK, CW))
    badge(b, X0 + 112, rest + 18, 1)
    badge(b, X0 + 142, thr - 46, 2)
    badge(b, X0 + 292, rest - 52, 3)

    # ---- bottom row
    circuit(b, CX[0], "charge", "*V*_{bias}", leak_label=True)
    circuit(b, CX[1], "fire", "*V*_{set}")
    circuit(b, CX[2], "charge", "*V*_{reset}")
    captions(b, CX[0], 1052, ["input current charges *C*;", "the VO_{2} leaks a little"])
    captions(b, CX[1], 1052, ["at *V*_{set} the VO_{2} turns", "metallic and discharges *C*"])
    captions(b, CX[2], 1052, ["at *V*_{reset} the VO_{2} turns", "insulating again"])

    # voltage on the capacitor and current through the device against time
    y0, s = 912, 76.0                        # V = 0 and px per volt
    yv = lambda v: y0 - v * s
    yi0, ih = 1092, 98                       # baseline and height of the current trace
    b.append(line(X0, y0, X0, yv(3.25), INK, SW, cap="butt"))
    b.append(line(X0, y0, X1, y0, INK, SW, cap="butt"))
    b.append(line(X0, yi0, X0, yi0 - ih - 14, INK, SW, cap="butt"))
    b.append(arrow(X0, yi0, X1 + 14, yi0, INK, SW, 24))
    b.append(text(X0 - 6, yv(3.25) - 22, "Voltage on the VO_{2}, *V*_{bias}", FS))
    b.append(text(X0 + 16, y0 + 56, "Current in the VO_{2}, *I*", FS))
    b.append(text(X1 + 14, yi0 + 52, "Time, *t*", FS, "end"))
    for v, col, name in ((V_SET, HOT, "*V*_{set}"), (V_RESET, COLD, "*V*_{reset}")):
        b.append(line(X0, yv(v), X1, yv(v), col, 3, dash="12 9", cap="butt"))
        b.append(line(X0 - 12, yv(v), X0, yv(v), INK, SW, cap="butt"))
        b.append(text(X0 - 24, yv(v) + 15, ("%.2f V" % v), FS, "end"))
        b.append(text(X1 + 14, yv(v) + 15, name, FS, fill=col))
    # relaxation oscillation: exponential charging towards V_inf, fast discharge at V_set
    v_inf, tau = 3.9, 100.0                  # sketch parameters (px), not measured values
    segs, cur, peaks = [], [], []
    x, v = X0, 0.0
    while x <= X1 - 6:
        cur.append((x, yv(v)))
        v_new = v_inf - (v_inf - v) * math.exp(-1.0 / tau)
        if v_new >= V_SET:
            peaks.append(x)
            cur.append((x, yv(V_SET)))
            segs.append(cur)
            cur = []
            x, v = x + 4, V_RESET
        else:
            x, v = x + 1, v_new
    segs.append(cur)
    for seg in segs:                         # slow charging while the VO2 is insulating
        b.append(poly(seg, COLD, CW))
    for xp in peaks:                         # fast discharge while it is metallic
        b.append(line(xp, yv(V_SET), xp + 4, yv(V_RESET), HOT, CW))
    for xp in peaks:
        b.append(dot(xp, yv(V_SET), 10, HOT))
        b.append(dot(xp + 4, yv(V_RESET), 10, COLD))
    # current pulses through the device at each discharge
    yl = yi0 - 9                               # the small HRS (leak) current between the pulses
    d = f"M {X0} {yl}"
    for xp in peaks:
        d += f" L {xp} {yl} L {xp + 2} {yi0 - ih} C {xp + 8} {yl - 22} {xp + 16} {yl} {xp + 30} {yl}"
    d += f" L {X1 - 6} {yl}"
    b.append(path(d, HOT, 5))
    badge(b, X0 + 83, yv(0.92), 1)
    badge(b, peaks[1] + 39, yv(V_SET) + 36, 2)        # centred in the gap between drop and next rise
    badge(b, peaks[-1] + 56, yv(0.80), 3)
    return save(NAME, WIDE, "\n".join(b), "".join(defs))


if __name__ == "__main__":
    print(build())
