"""crossbar_product (half): a 3 x 3 memristor crossbar does one matrix-vector product.
Top lines (horizontal) carry the input voltages V_i, bottom lines (vertical) collect the currents I_j,
the memristor between top line i and bottom line j has the conductance G_ji. Amber = stored weight."""
from kit import *

NAME = "crossbar_product"


def memristor(b, xa, ya, xb, yb, fill=AMBER, length=84, wid=38):
    """IEC box with the memristor end bar, drawn on the straight wire from a to b"""
    ang = math.degrees(math.atan2(yb - ya, xb - xa))
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    b.append(line(xa, ya, xb, yb, INK, SW, cap="butt"))
    b.append(f'<g transform="translate({mx:.1f} {my:.1f}) rotate({ang:.1f})">'
             + rect(-length / 2, -wid / 2, length, wid, fill, INK, SW, rx=4)
             + rect(length / 2 - 16, -wid / 2, 16, wid, INK, INK, SW, rx=0)
             + "</g>")


def build():
    W, H = HALF
    b = []
    rows = [170, 350, 530]
    cols = [500, 760, 1020]
    xl, xr = 262, 1140
    yt, yb = 86, 668
    d = 104

    # bottom lines (vertical), drawn first so that the top lines pass over them
    for j, x in enumerate(cols):
        b.append(arrow(x, yt, x, yb + 34, INK, 6, 30))
        b.append(text(x, yb + 96, "*I*_{%d}" % (j + 1), 48, "middle"))
    # top lines (horizontal) with a small gap where they pass over a bottom line
    for i, y in enumerate(rows):
        for x in cols:
            b.append(line(x - 3, y, x + 3, y, PAPER, 26, cap="butt"))
        b.append(line(xl + 14, y, xr, y, INK, 6, cap="butt"))
        b.append(circle(xl, y, 14, PAPER, INK, SW))
        b.append(text(xl - 34, y + 16, "*V*_{%d}" % (i + 1), 48, "end"))
    # one memristor at each crossing, from the top line to the bottom line
    for i, y in enumerate(rows):
        for j, x in enumerate(cols):
            memristor(b, x - d, y, x, y + d)
            b.append(dot(x - d, y))
            b.append(dot(x, y + d))
            b.append(text(x + 24, y + 62, "*G*_{%d%d}" % (j + 1, i + 1), FS))

    # what the symbols are
    b.append(text(92, rows[1], "voltages on the top lines, *V*_{*i*}", FS, "middle", SLATE, rotate=-90))
    b.append(text(cols[1], yb + 166, "currents in the bottom lines, *I*_{*j*}", FS, "middle", SLATE))
    # key for the device symbol, in the right margin
    nx = xr + 52
    ky = rows[1] - 122
    memristor(b, nx, ky, nx + 150, ky)
    b.append(tblock(nx, ky + 86, ["memristor", "conductance", "*G*_{*ji*}"], FS, fill=SLATE))

    # the product
    b.append(text(W / 2, 962, "*I*_{*j*}  =  Σ_{*i*} *G*_{*ji*} *V*_{*i*}", 68, "middle"))
    b.append(text(W / 2, 1056, "one matrix-vector product in one step (Ohm and Kirchhoff)", FS, "middle"))
    return save(NAME, HALF, "\n".join(b))


if __name__ == "__main__":
    print(build())
