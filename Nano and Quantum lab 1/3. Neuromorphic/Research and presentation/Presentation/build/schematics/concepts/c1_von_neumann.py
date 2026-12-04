"""von_neumann_vs_neuromorphic: separate processor and memory joined by a narrow bus,
against a neural network where the weights sit in the connections.
Colour code inside this graphic: Sky = element that computes, Amber = stored information.

Review round 2: drawn on a canvas of 2064 x 1200 px (ratio 1.72) instead of the wide canvas (2832 x 1176, ratio 2.4).
On slide 2 the picture stands beside a column of three cards, in a box of 8.5 x 4.95 in; the wide canvas was shown
there at 72 % (labels of 9 to 10 pt, 1.3 in empty above and below). The same drawing on the narrower canvas fills the
box and its 44 px labels are shown at 13 pt."""
from kit import *

NAME = "von_neumann_vs_neuromorphic"
SIZE = (2064, 1200)          # the box of slide 2 beside the card column (8.5 x 4.95 in at 242 px per inch)


def build():
    W, H = SIZE
    b = []
    half = W / 2
    cl, cr = half / 2, half + half / 2

    # headings
    b.append(text(cl, 104, "Conventional computer", FS_T, "middle", weight=600))
    b.append(text(cl, 166, "von Neumann architecture", FS, "middle", SLATE))
    b.append(text(cr, 104, "Neural network", FS_T, "middle", weight=600))
    b.append(text(cr, 166, "neuromorphic architecture", FS, "middle", SLATE))
    b.append(line(half, 60, half, H - 60, LINE, 3))

    # ---------------- left: processor | bus | memory
    bw, bh = 290, 690
    y0 = 262
    xp = cl - 186 - bw          # processor block
    xm = cl + 186               # memory block
    ymid = y0 + bh / 2
    for x in (xp, xm):
        b.append(rect(x, y0, bw, bh, MIST, INK, SW, rx=8))
    b.append(text(xp + bw / 2, y0 + 86, "Processor", 50, "middle", weight=600))
    b.append(text(xp + bw / 2, y0 + 142, "computes", FS, "middle", SLATE))
    b.append(text(xm + bw / 2, y0 + 86, "Memory", 50, "middle", weight=600))
    b.append(text(xm + bw / 2, y0 + 142, "stores", FS, "middle", SLATE))

    # processor motif: multiply, then add
    cy = y0 + 430
    c1, c2 = xp + bw / 2 - 64, xp + bw / 2 + 64
    r = 46
    b.append(arrow(c1 + r, cy, c2 - r, cy, INK, SW, 22))
    for cx, sym in ((c1, "×"), (c2, "+")):
        b.append(circle(cx, cy, r, SKY, INK, SW))
        s = 23
        if sym == "+":
            b.append(line(cx - s, cy, cx + s, cy, INK, 7, cap="butt"))
            b.append(line(cx, cy - s, cx, cy + s, INK, 7, cap="butt"))
        else:
            q = s * 0.74
            b.append(line(cx - q, cy - q, cx + q, cy + q, INK, 7, cap="butt"))
            b.append(line(cx - q, cy + q, cx + q, cy - q, INK, 7, cap="butt"))

    # memory motif: grid of stored numbers
    cell, gap = 54, 12
    cols, rows = 4, 4
    gx = xm + bw / 2 - (cols * cell + (cols - 1) * gap) / 2
    gy = cy - (rows * cell + (rows - 1) * gap) / 2
    for i in range(cols):
        for j in range(rows):
            b.append(rect(gx + i * (cell + gap), gy + j * (cell + gap), cell, cell, AMBER, INK, SW, rx=4))

    # the bus: a narrow channel with data going both ways
    x1, x2 = xp + bw, xm
    ch = 64
    b.append(rect(x1 - 4, ymid - ch + 2, x2 - x1 + 8, 2 * ch - 4, MIST, None, 0, rx=0))
    b.append(line(x1, ymid - ch, x2, ymid - ch, INK, SW, cap="butt"))
    b.append(line(x1, ymid + ch, x2, ymid + ch, INK, SW, cap="butt"))
    ya, yb = ymid - 27, ymid + 27
    b.append(arrow(x1 + 26, ya, x2 - 26, ya, INK, SW, 24))
    b.append(arrow(x2 - 26, yb, x1 + 26, yb, INK, SW, 24))
    pk = 30
    for fx, yy in ((0.30, ya), (0.58, ya), (0.42, yb), (0.70, yb)):
        px = x1 + (x2 - x1) * fx
        b.append(rect(px - pk / 2, yy - pk / 2, pk, pk, AMBER, INK, 3, rx=3))
    xc = (x1 + x2) / 2
    b.append(text(xc, ymid - ch - 30, "bus", FS, "middle", weight=600))
    b.append(tblock(xc, ymid + ch + 62, ["data shuttled", "back and forth"], FS, anchor="middle"))

    b.append(text(cl, H - 70, "memory and computing in separate places", FS_C, "middle"))

    # ---------------- right: neurons and synapses
    layers = [(cr - 340, [412, 582, 752]),
              (cr, [327, 497, 667, 837]),
              (cr + 340, [492, 672])]
    # weights: fixed pattern of line widths (thin = small weight, thick = large weight)
    wts = [4, 11, 6, 13, 5, 9, 14, 4, 10, 6, 12, 8,     # input -> hidden (3 x 4)
           12, 5, 7, 13, 14, 6, 4, 10]                   # hidden -> output (4 x 2)
    k = 0
    for (xa, ysa), (xb, ysb) in zip(layers[:-1], layers[1:]):
        for ya_ in ysa:
            for yb_ in ysb:
                b.append(line(xa, ya_, xb, yb_, AMBER, wts[k]))
                k += 1
    rn = 50
    for x, ys in layers:
        for y in ys:
            b.append(circle(x, y, rn, SKY, INK, SW))

    # legend: two rows under the network, left-aligned with each other and centred as a block
    t1, t2 = "synapse: stores a weight", "neuron: sums and fires"
    sw1, pad = 84, 22
    total = sw1 + pad + max(width(t1, FS), width(t2, FS))
    lx = cr - total / 2
    yl1, yl2 = 962, 1030
    b.append(line(lx, yl1 - 15, lx + sw1, yl1 - 15, AMBER, 13))
    b.append(text(lx + sw1 + pad, yl1, t1, FS))
    b.append(circle(lx + sw1 / 2, yl2 - 15, 28, SKY, INK, SW))
    b.append(text(lx + sw1 + pad, yl2, t2, FS))

    b.append(text(cr, H - 70, "memory and computing in the same place", FS_C, "middle"))
    return save(NAME, SIZE, "\n".join(b))


if __name__ == "__main__":
    print(build())
