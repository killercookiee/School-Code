"""synapse_vs_neuron_iv (wide): sketched I-V characteristics of a non-volatile (bipolar) and a
volatile (threshold) memristor on the same axes. Cold = HRS and reset, Hot = LRS and set."""
from kit import *

NAME = "synapse_vs_neuron_iv"

SX, SY = 500, 372          # px per unit of voltage and of current
GH, GL = 0.14, 1.05        # slopes of the HRS and LRS branches (same in both panels)
VMAX = 0.84


def axes(b, cx, cy):
    xl, xr, yt, yb = cx - 560, cx + 600, cy - 392, cy + 392
    b.append(arrow(xl, cy, xr, cy, INK, SW, 26))
    b.append(arrow(cx, yb, cx, yt, INK, SW, 26))
    b.append(text(xr + 4, cy - 30, "Voltage, *V*", FS, "end"))
    b.append(text(cx + 26, yt + 22, "Current, *I*", FS))


def tick(b, cx, cy, v, label, below=True, color=INK):
    x = cx + v * SX
    b.append(line(x, cy - 13, x, cy + 13, INK, SW, cap="butt"))
    b.append(text(x, cy + 62 if below else cy - 30, label, FS, "middle", color))


def build():
    W, H = WIDE
    b = []
    half = W / 2
    cy = 588
    P = lambda cx, v, i: (cx + v * SX, cy - i * SY)

    # =============== left: non-volatile, bipolar
    cx = half / 2 - 10
    b.append(text(half / 2, 96, "Non-volatile memristor", FS_T, "middle", weight=600))
    axes(b, cx, cy)
    vs, vr = 0.66, -0.58
    # intermediate (analog) states: calm grey lines through the origin (Line itself is too pale to be
    # seen from the back of a room, so a mid tint of Slate is used)
    MID = tint(SLATE, 0.55)
    for g in (0.34, 0.62):
        b.append(line(*P(cx, -0.30, -0.30 * g), *P(cx, 0.30, 0.30 * g), MID, 5))
    # HRS branch (Cold): from -VMAX up to the set voltage
    b.append(line(*P(cx, -VMAX, -VMAX * GH), *P(cx, vs, vs * GH), COLD, CW))
    # LRS branch (Hot): from VMAX down through zero to the reset voltage
    b.append(line(*P(cx, VMAX, VMAX * GL), *P(cx, vr, vr * GL), HOT, CW))
    # set (Hot) and reset (Cold) transitions
    b.append(line(*P(cx, vs, vs * GH), *P(cx, vs, vs * GL), HOT, CW, dash="2 16"))
    b.append(line(*P(cx, vr, vr * GL), *P(cx, vr, vr * GH), COLD, CW, dash="2 16"))
    # sweep direction
    b.append(mid_head(*P(cx, 0.36, 0.36 * GH), *P(cx, 0.50, 0.50 * GH), COLD, 30))
    b.append(mid_head(*P(cx, vs, vs * GH), *P(cx, vs, vs * GL), HOT, 30, t=0.52))
    b.append(mid_head(*P(cx, 0.52, 0.52 * GL), *P(cx, 0.40, 0.40 * GL), HOT, 30))
    b.append(mid_head(*P(cx, -0.26, -0.26 * GL), *P(cx, -0.38, -0.38 * GL), HOT, 30))
    b.append(mid_head(*P(cx, vr, vr * GL), *P(cx, vr, vr * GH), COLD, 30, t=0.52))
    b.append(mid_head(*P(cx, -0.50, -0.50 * GH), *P(cx, -0.36, -0.36 * GH), COLD, 30))
    # labels
    x, y = P(cx, VMAX, VMAX * GL)
    b.append(text(x + 22, y + 10, "LRS", FS, fill=HOT, weight=600))
    x, y = P(cx, -VMAX, -VMAX * GH)
    b.append(text(x - 20, y + 16, "HRS", FS, "end", COLD, 600))
    x, y = P(cx, vs, 0.40)
    b.append(text(x + 28, y, "set", FS, fill=HOT))
    x, y = P(cx, vr, -0.36)
    b.append(text(x - 28, y, "reset", FS, "end", COLD))
    tick(b, cx, cy, vs, "*V*_{set}")
    tick(b, cx, cy, vr, "*V*_{reset}", below=False)
    # the message: two states at zero voltage
    b.append(circle(cx, cy, 30, "none", INK, SW))
    tx, ty = cx - 520, cy - 250
    b.append(tblock(tx, ty, ["both states are stable", "at *V* = 0: a memory"], FS))
    b.append(arrow(cx - 196, cy - 172, cx - 30, cy - 28, INK, 3, 20))
    # legend in the empty quadrant
    lx, ly = cx + 90, cy + 208
    b.append(line(lx, ly - 15, lx + 70, ly - 15, HOT, CW))
    b.append(text(lx + 92, ly, "LRS: low resistance", FS))
    b.append(line(lx, ly + 62 - 15, lx + 70, ly + 62 - 15, COLD, CW))
    b.append(text(lx + 92, ly + 62, "HRS: high resistance", FS))
    b.append(line(lx, ly + 124 - 15, lx + 70, ly + 124 - 15, MID, 5))
    b.append(text(lx + 92, ly + 124, "states in between", FS))
    b.append(text(half / 2, H - 70, "artificial synapse: stores a weight", FS_C, "middle"))

    b.append(line(half, 60, half, H - 50, LINE, 3))

    # =============== right: volatile, threshold switching
    cx = half + half / 2 - 10
    b.append(text(half + half / 2, 96, "Volatile memristor", FS_T, "middle", weight=600))
    axes(b, cx, cy)
    vs, vr = 0.66, 0.30
    for sgn, a in ((-1, 0.40), (1, 1.0)):      # the mirrored loop is drawn in a flat tint
        Q = lambda v, i: P(cx, sgn * v, sgn * i)
        hot, cold = tint(HOT, a), tint(COLD, a)
        b.append(line(*Q(0, 0), *Q(vs, vs * GH), cold, CW))
        b.append(line(*Q(VMAX, VMAX * GL), *Q(vr, vr * GL), hot, CW))
        b.append(line(*Q(vs, vs * GH), *Q(vs, vs * GL), hot, CW, dash="2 16"))
        b.append(line(*Q(vr, vr * GL), *Q(vr, vr * GH), cold, CW, dash="2 16"))
        b.append(mid_head(*Q(0.40, 0.40 * GH), *Q(0.54, 0.54 * GH), cold, 30))
        b.append(mid_head(*Q(vs, vs * GH), *Q(vs, vs * GL), hot, 30, t=0.52))
        b.append(mid_head(*Q(0.58, 0.58 * GL), *Q(0.46, 0.46 * GL), hot, 30))
        b.append(mid_head(*Q(vr, vr * GL), *Q(vr, vr * GH), cold, 30, t=0.60))
    x, y = P(cx, VMAX, VMAX * GL)
    b.append(text(x + 22, y + 10, "LRS", FS, fill=HOT, weight=600))
    x, y = P(cx, 0.50, 0.50 * GH)
    b.append(text(x, y - 34, "HRS", FS, "middle", COLD, 600))
    x, y = P(cx, vs, 0.40)
    b.append(text(x + 28, y, "set", FS, fill=HOT))
    x, y = P(cx, vr, 0.185)
    b.append(text(x - 24, y, "reset", FS, "end", COLD))
    tick(b, cx, cy, vs, "*V*_{set}")
    tick(b, cx, cy, vr, "*V*_{reset}")
    b.append(circle(cx, cy, 30, "none", INK, SW))
    tx, ty = cx - 520, cy - 250
    # [finishing pass] "nothing stored", not "no memory": the device is still called a memristor (its state depends on
    # its history while a voltage is on), it only keeps no state at zero voltage
    b.append(tblock(tx, ty, ["only the HRS is stable", "at *V* = 0: nothing stored"], FS))
    b.append(arrow(cx - 196, cy - 172, cx - 30, cy - 28, INK, 3, 20))
    lx, ly = cx + 96, cy + 208
    b.append(tblock(lx, ly, ["same loop for the", "opposite polarity"], FS, fill=SLATE))
    b.append(arrow(lx - 18, ly + 14, cx - 262, ly + 14, SLATE, 3, 20))
    b.append(text(half + half / 2, H - 70, "artificial neuron or oscillator: threshold and reset", FS_C, "middle"))
    return save(NAME, WIDE, "\n".join(b))


if __name__ == "__main__":
    print(build())
