"""make_schematics.py : the measurement schematics of the talk, written as SVG and converted to PNG.

    /Users/killercookie/neuro_venv/bin/python make_schematics.py            # all
    /Users/killercookie/neuro_venv/bin/python make_schematics.py circuit_dc # one

Output: Presentation/assets/<name>.svg and <name>.png (canvas = 240 px per inch of slide:
half 1488 x 1104, wide 2832 x 1176, third 960 x 864).
Checked against the lab manual (Figs. I.3.1, I.3.3, II.6.1, III.1.2, III.4.1) and the report (main.tex).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (AMBER, COLD, GREEN, HOT, INK, LINE, MIST, PAPER, SKY, SLATE, Canvas, width)  # noqa: E402

ASSETS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets"))
HALF, WIDE, THIRD = (1488, 1104), (2832, 1176), (960, 864)


# =====================================================================================================
# 1a. device_nanogap : top view and cross-section of the nanogap device
# =====================================================================================================
def device_nanogap():
    # [round 2] canvas 1488 x 900 instead of the half canvas: the legend box under the drawing ("Volatile: metallic
    # only while heated by the current") moved into the text column of slide 6, so the drawing fills its slot
    # (6.8 x 4.1 in) and the 44 px labels are shown at 13 pt instead of 11.6 pt
    c = Canvas(1488, 900, "device_nanogap")

    # ---------------- top view (300 px = 1 um, as in the SEM image of the manual, Fig. I.3.1b)
    c.text(48, 78, "Top view", 46, weight=600)
    px, py, pw, ph = 48, 112, 652, 740
    clip = c.clip_rect(px, py, pw, ph, 8)
    c.rect(px, py, pw, ph, SKY, None, 0, 8)                                   # VO2 film
    yc, gx0, gx1 = 482, 356, 372                                             # centre line, flat face, apex
    c.group_open(clip)
    c.circle((gx0 + gx1) / 2, yc, 58, HOT)                                    # active volume, under the electrodes
    xl, xr = px + 80, px + pw - 80                                            # where the electrodes widen (as in the SEM)
    c.poly([(px - 20, py - 20), (xl, py - 20), (xl, yc - 150), (gx0, yc - 150), (gx0, yc + 150), (xl, yc + 150),
            (xl, py + ph + 20), (px - 20, py + ph + 20)], INK, 4, AMBER, close=True, join="miter")
    c.poly([(px + pw + 20, py - 20), (xr, py - 20), (xr, yc - 150), (gx1 + 150, yc - 150), (gx1, yc), (gx1 + 150, yc + 150),
            (xr, yc + 150), (xr, py + ph + 20), (px + pw + 20, py + ph + 20)], INK, 4, AMBER, close=True, join="miter")
    c.group_close()
    c.rect(px, py, pw, ph, "none", INK, 4, 8)
    c.text(236, yc + 17, "Pt", 46, "middle", 600)
    c.text(596, yc + 17, "Pt", 46, "middle", 600)
    c.text(374, 196, "active volume", 46, "middle", 600)
    c.text(374, 254, "gap ≈ 30 nm", 44, "middle")
    c.line(388, 274, 370, 432, INK, 3)
    c.text(xl + 24, 806, "VO_{2} film", 46, weight=600)
    # [round 1] no scale bar: the drawing is a schematic (the active volume is drawn far too large)

    # ---------------- cross-section through the gap (2.6 px = 1 nm for Pt, Ti, VO2 and the gap)
    c.text(760, 78, "Cross-section", 46, weight=600)
    s = 2.6
    x0, x1 = 760, 1236
    xg0, xg1 = 959, 1037                                                     # gap of 30 nm
    y_pt, y_ti, y_vo, y_ox, y_si, y_end = 250, 250 + 60 * s, 250 + 65 * s, 250 + 115 * s, 250 + 115 * s + 110, 852
    # Si substrate with a broken (wavy) lower edge
    wav = f"M{x0},{y_si} L{x1},{y_si} L{x1},{y_end - 14} "
    n = 8
    for k in range(n):
        xa = x1 - (x1 - x0) * (k + 0.5) / n
        xb = x1 - (x1 - x0) * (k + 1) / n
        wav += f"Q{xa:.1f},{y_end - 14 + (16 if k % 2 == 0 else -16)} {xb:.1f},{y_end - 14} "
    wav += "Z"
    c.path(wav, INK, 4, LINE)
    c.rect(x0, y_ox, x1 - x0, y_si - y_ox, MIST, INK, 4, 0)                   # SiO2
    c.rect(x0, y_vo, x1 - x0, y_ox - y_vo, SKY, INK, 4, 0)                    # VO2
    clipv = c.clip_rect(x0 + 2, y_vo + 2, x1 - x0 - 4, y_ox - y_vo - 4)
    c.add(f'<ellipse cx="{(xg0 + xg1) / 2}" cy="{y_vo + 30}" rx="92" ry="96" fill="{HOT}" {clipv}/>')
    for xa, xb in ((x0, xg0), (xg1, x1)):
        c.rect(xa, y_ti, xb - xa, y_vo - y_ti, SLATE, INK, 4, 0)              # Ti
        c.rect(xa, y_pt, xb - xa, y_ti - y_pt, AMBER, INK, 4, 0)              # Pt
    c.text((x0 + xg0) / 2, (y_pt + y_ti) / 2 + 17, "Pt", 46, "middle", 600)
    c.text((xg1 + x1) / 2, (y_pt + y_ti) / 2 + 17, "Pt", 46, "middle", 600)
    c.text(x0 + 90, (y_vo + y_ox) / 2 + 17, "VO_{2}", 46, "middle", 600)
    c.text((x0 + x1) / 2, (y_ox + y_si) / 2 + 16, "SiO_{2}", 44, "middle")
    # the manual's Fig. I.3.1b ends at the SiO2: the layer below is drawn but not named
    # [round 2] one label at full size; the footnote "† not shown in the manual" is in the source line of the slide
    c.text((x0 + x1) / 2, (y_si + y_end - 14) / 2 + 16, "substrate †", 44, "middle")
    # gap dimension: arrows from outside
    xm = (xg0 + xg1) / 2
    c.text(xm, 172, "gap ≈ 30 nm", 44, "middle")
    c.line(xg0, 196, xg0, y_pt - 6, INK, 3)
    c.line(xg1, 196, xg1, y_pt - 6, INK, 3)
    c.arrow(xg0 - 78, 214, xg0, 214, INK, 3, 24, 18)
    c.arrow(xg1 + 78, 214, xg1, 214, INK, 3, 24, 18)
    # thicknesses on the right
    xl = x1 + 40
    for ym, lab, dy in (((y_pt + y_ti) / 2, "60 nm", 0), ((y_ti + y_vo) / 2, "Ti 5 nm", 0), ((y_vo + y_ox) / 2, "50 nm", 0)):
        c.line(x1 + 6, ym, xl - 10, ym + dy, INK, 3)
        c.text(xl, ym + dy + 16, lab, 44)
    return c


# =====================================================================================================
# 1b. device_array : the 5 x 5 array on the chip
# =====================================================================================================
def device_array():
    c = Canvas(*THIRD, "device_array")
    cx0, cy0, cw, ch = 122, 100, 800, 666
    c.rect(cx0, cy0, cw, ch, SKY, INK, 4, 8)                                 # chip surface (VO2 film)
    pitch_x, pitch_y = (cw - 30) / 5, (ch - 26) / 5
    P, NK = 40, 11                                                           # pad size, half length of the neck
    for r in range(5):
        yc = cy0 + 13 + pitch_y * (r + 0.5)
        c.text(cx0 - 20, yc + 16, f"R{r + 1}", 44, "end", 500)
        for k in range(5):
            xc = cx0 + 15 + pitch_x * (k + 0.5)
            if r == 0:
                c.text(xc, cy0 - 26, f"C{k + 1}", 44, "middle", 500)
            if r == 4 and k == 4:
                c.rect(xc - pitch_x / 2 + 8, yc - pitch_y / 2 + 3, pitch_x - 16, pitch_y - 6, PAPER, HOT, 7, 8)
            for sgn in (-1, 1):                                              # upper and lower pad with its taper
                ya, yb = yc + sgn * (NK + P), yc + sgn * NK
                c.poly([(xc - P / 2, ya), (xc + P / 2, ya), (xc + P / 2, yb), (xc + 13, yb), (xc + 4, yc + sgn * 2),
                        (xc - 4, yc + sgn * 2), (xc - 13, yb), (xc - P / 2, yb)], INK, 2.5, AMBER, close=True, join="miter")
    xr = cx0 + 15 + pitch_x * 4.5
    c.text(xr, cy0 + ch + 62, "R5C5", 46, "middle", 700, HOT)
    c.text(cx0, cy0 + ch + 62, "pads 150 µm × 150 µm", 44)
    return c


# =====================================================================================================
# 2. circuit_dc : the DC circuit of the I(V) and R(T) measurements (manual Fig. III.1.2)
# =====================================================================================================
def circuit_dc():
    c = Canvas(*HALF, "circuit_dc")
    bx0, bx1, by0, by1 = 40, 330, 60, 1044
    yAO, yA0, yA1, yG = 215, 325, 650, 950
    xb = 590                                                                 # the series branch
    yD, yR = 483, 803                                                        # centres of the device and of R_S

    # myDAQ
    c.rect(bx0, by0, bx1 - bx0, by1 - by0, MIST, INK, 4, 8)
    c.text((bx0 + bx1) / 2, 132, "NI myDAQ", 46, "middle", 600)
    for y, lab in ((yAO, "AO0"), (yA0, "AI0+"), (yA1, "AI1+"), (yG, "GND")):
        c.text(bx1 - 30, y + 16, lab, 44, "end", 500)
    c.text(bx1 - 30, yG + 66, "AI0−, AI1−", 44, "end", fill=SLATE)
    c.text((bx0 + bx1) / 2, 474, "*I* ≤ 2 mA", 44, "middle", fill=SLATE)          # limit of the output AO0
    c.text((bx0 + bx1) / 2, 530, "16 bit", 44, "middle", fill=SLATE)

    # wires and elements
    c.wire([(bx1, yAO), (xb, yAO), (xb, yD - 88)])
    c.wire([(bx1, yA0), (xb, yA0)])
    c.wire([(xb, yD + 88), (xb, yR - 88)])
    c.wire([(bx1, yA1), (xb, yA1)])
    c.wire([(xb, yR + 88), (xb, yG)])
    c.wire([(bx1, yG), (xb, yG)])
    c.device(xb, yD, vertical=True)
    c.resistor(xb, yR, vertical=True)
    c.ground(xb, yG)
    for y in (yA0, yA1, yG):
        c.dot(xb, y)
    for y in (yAO, yA0, yA1, yG):
        c.terminal(bx1, y)
    c.head(486, yAO, 0, 30, 24)                                              # current
    c.text(462, yAO - 26, "*I*", 46, "middle")

    # labels
    c.text(xb + 34, yA0 + 16, "*V*_{AI0} = *V*_{drive}", 46)
    c.text(xb + 34, yA1 + 16, "*V*_{AI1}", 46)
    c.text(xb + 64, yD + 16, "VO_{2} device", 46, weight=600)
    c.text(xb + 64, yR + 16, "*R*_{S} = 2.17 kΩ", 46)
    xk = xb - 84                                                             # bracket of V_bias
    c.poly([(xk + 16, yD - 88), (xk, yD - 88), (xk, yD + 88), (xk + 16, yD + 88)], SLATE, 3, join="miter", cap="butt")
    c.text(xk - 16, yD + 16, "*V*_{bias}", 46, "end")

    # card 1: the reference resistor of the Task 1 test (the Peltier stage moved to stage_peltier, Task 3)
    kx0, kx1 = 950, 1456
    c.rect(kx0, 60, kx1 - kx0, 536, MIST, None, 0, 8)
    c.text(kx0 + 30, 132, "Test: SMD resistor", 46, weight=600)
    xm = (kx0 + kx1) / 2
    pw = 430; ph = round(pw * 668 / 892)
    c.add(f'<image href="photo_smd_plain.png" x="{xm - pw / 2}" y="164" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/>')
    c.rect(xm - pw / 2, 164, pw, ph, "none", INK, 3, 0)
    c.text(xm, 164 + ph + 50, "marking 4701:", 42, "middle", fill=SLATE)
    c.text(xm, 164 + ph + 100, "4.70 kΩ nominal", 42, "middle", fill=SLATE)

    # card 2: the two defining formulas
    c.rect(kx0, 632, kx1 - kx0, 412, MIST, None, 0, 8)
    c.text(kx0 + 30, 702, "Bias on the device", 44, fill=SLATE)
    c.text(kx0 + 30, 770, "*V*_{bias} = *V*_{AI0} − *V*_{AI1}", 48)
    c.text(kx0 + 30, 866, "Current", 44, fill=SLATE)
    c.formula(kx0 + 30, 956, ["*I* =", ("frac", "*V*_{AI1}", "*R*_{S}")], 48)
    return c


# =====================================================================================================
# 3. circuit_pulsed : the pulsed transmission set-up (manual Fig. III.4.1a and the connections of Task 4)
# =====================================================================================================
def circuit_pulsed():
    c = Canvas(*WIDE, "circuit_pulsed")
    y1, y2 = 280, 640
    gx0, gx1 = 60, 580                                                       # generator block
    ox0, ox1 = 2372, 2772                                                    # oscilloscope block
    xs = 2298                                                                # T-pieces with the 50 ohm shunts
    xd = 1416                                                                # device
    yw = y1 + 218                                                            # wire that joins the shields

    c.rect(gx0, 80, gx1 - gx0, 760, MIST, INK, 4, 8)
    c.text((gx0 + gx1) / 2, 150, "Waveform generator", 46, "middle", 600)
    c.text((gx0 + gx1) / 2, (y1 + y2) / 2 + 22, "time step 33 ns", 44, "middle", fill=SLATE)
    for y, lab in ((y1, "CH1"), (y2, "CH2")):
        c.text(gx0 + 34, y + 16, lab, 44, weight=500)
        c.wire([(gx0 + 160, y), (gx1, y)])
        c.resistor(gx0 + 318, y, L=140, T=60)
        c.text(gx0 + 318, y - 48, "50 Ω", 44, "middle")
    c.rect(ox0, 80, ox1 - ox0, 760, MIST, INK, 4, 8)
    c.text((ox0 + ox1) / 2, 150, "Oscilloscope", 46, "middle", 600)
    c.text((ox0 + ox1) / 2, (y1 + y2) / 2 + 22, "1 point = 10 ns", 44, "middle", fill=SLATE)
    w = c.text(ox0 + 40, y1 + 16, "CH1:", 44, weight=500)                     # what each input measures
    c.text(ox0 + 40 + w + 14, y1 + 16, "*V*_{trans}", 46, weight=600)
    w = c.text(ox0 + 40, y2 + 16, "CH2:", 44, weight=500)
    c.text(ox0 + 40 + w + 14, y2 + 16, "*V*_{in}", 46, weight=600, fill=GREEN)

    # shield connection (drawn first, under the lines)
    c.poly([(1096, y1 + 26), (1096, yw), (1736, yw), (1736, y1 + 26)], SLATE, 3, join="round")

    # CH1: generator -> coax -> needle -> device -> needle -> coax -> oscilloscope
    c.wire([(gx1, y1), (660, y1)])
    c.coax(660, 1130, y1)
    c.wire([(1130, y1), (1196, y1)])
    c.wire([(1636, y1), (1702, y1)])
    c.coax(1702, xs - 74, y1)
    c.wire([(xs - 74, y1), (ox0, y1)])
    c.poly([(1196, y1 - 12), (1300, y1), (1196, y1 + 12)], INK, 3, SLATE, close=True, join="miter")     # needles
    c.poly([(1636, y1 - 12), (1532, y1), (1636, y1 + 12)], INK, 3, SLATE, close=True, join="miter")
    c.rect(1300, y1 - 34, 54, 68, AMBER, INK, 4, 4)                           # contact pads
    c.rect(1478, y1 - 34, 54, 68, AMBER, INK, 4, 4)
    c.device(xd, y1, L=128, T=68)
    # CH2: reference
    c.wire([(gx1, y2), (660, y2)])
    c.coax(660, xs - 74, y2)
    c.wire([(xs - 74, y2), (ox0, y2)])
    # 50 ohm shunts on T-pieces at the oscilloscope inputs
    for y in (y1, y2):
        c.wire([(xs, y), (xs, y + 64)])
        c.resistor(xs, y + 129, vertical=True, L=130, T=66)
        c.ground(xs, y + 194, 22)
        c.dot(xs, y)
        c.text(xs - 50, y + 145, "50 Ω", 44, "end")
        c.terminal(gx1, y)
        c.terminal(ox0, y)

    # labels of the CH1 path
    c.text(895, y1 - 68, "coaxial line, *Z*_{0} = 50 Ω", 44, "middle")
    c.text(xd, y1 - 68, "VO_{2} device, *R*(*t*)", 46, "middle", 600)
    c.text((1702 + xs - 74) / 2, y1 - 68, "coaxial line", 44, "middle")
    c.text(xd, y1 + 116, "needle probes", 44, "middle")
    c.line(1250, y1 + 22, 1286, y1 + 68, INK, 3)
    c.line(1582, y1 + 22, 1546, y1 + 68, INK, 3)
    c.text(xd, y1 + 184, "shields joined by a wire", 44, "middle", fill=SLATE)
    # incoming and transmitted pulse
    yg = y1 + 116
    xg = 715                                                                 # clear of the shield wire at 1096
    c.pulse_glyph(xg, yg, 140, 12, 58, 8, GREEN, 5)
    w = c.text(xg + 161, yg, "*V*_{in}", 46, weight=600, fill=GREEN)
    c.arrow(xg + 161 + w + 20, yg - 18, xg + 161 + w + 84, yg - 18, GREEN, 5, 30, 24)
    xg = 1768                                                                # clear of the 50 ohm label of the shunt
    c.pulse_glyph(xg, yg, 116, 5, 24, 4, INK, 5)
    w = c.text(xg + 132, yg, "*V*_{trans}", 46, weight=600)
    c.arrow(xg + 132 + w + 13, yg - 18, xg + 132 + w + 77, yg - 18, INK, 5, 30, 24)
    # label of the reference path
    c.text(xd, y2 - 48, "reference *V*_{in}: the same pulse, sent directly", 44, "middle", 600, GREEN)

    # formulas
    c.rect(60, 936, 2712, 200, MIST, None, 0, 8)
    yb, fs = 1036, 52
    # [round 2] with the throughput eta on the left as well: R(t) on the right follows from it
    it1 = [("frac", "*V*_{trans}", "*V*_{in}"), ("sp", 6), "=", ("sp", 6), "*η*", ("sp", 6), ("frac", "2*Z*_{0}", "2*Z*_{0} + *R*")]
    it2 = ["*R*(*t*) = 2*Z*_{0}", ("(", 160), "*η*", ("frac", "*V*_{in}", "*V*_{trans}"), ("sp", 2), "− 1", (")", 160)]
    w1 = c.formula(140, yb, it1, fs)
    xa = 140 + w1 + 70
    c.arrow(xa, yb, xa + 110, yb, INK, 5, 32, 26)
    w2 = c.formula(xa + 180, yb, it2, fs)
    xt = xa + 180 + w2 + 150
    c.text(xt, yb - 20, "*Z*_{0} = 50 Ω: wave impedance of the lines", 44)
    c.text(xt, yb + 46, "*η* = 0.98 ± 0.01: throughput of the probes", 44)
    return c


# =====================================================================================================
# 4. pulse_sequence : the drive sequence and what the resistance of a switching device does
# =====================================================================================================
def pulse_sequence():
    c = Canvas(*HALF, "pulse_sequence")
    xa, xe = 150, 1440                                                       # axis start and end
    t0, t1, t2, t3 = 200, 524, 920, 1390                                     # pre-pulse | programming | after-pulse
    # ---------------- drive
    y0, yp = 480, 120                                                        # amplitudes to scale: 80 px per volt
    ypr, yaf = y0 - 0.4 * 80, y0 - 0.25 * 80
    w = c.text(40, 66, "Drive: entered amplitude", 46, weight=600)
    c.text(40 + w + 14, 66, "(values of our shot on R5C5)", 44, fill=SLATE)
    for x in (t1, t2):
        c.line(x, 96, x, 480, LINE, 3, "10 9", cap="butt")
        c.line(x, 604, x, 1000, LINE, 3, "10 9", cap="butt")
    pts = [(xa, y0), (t0, y0), (t0, ypr), (t1, ypr), (t1, yp), (t2, yp), (t2, yaf), (t3, yaf), (t3, y0), (xe, y0)]
    c.poly(pts, None, 0, MIST, close=True)
    c.line(xa, y0, xe, y0, INK, 3, cap="butt")
    c.arrow(xa, y0, xa, 92, INK, 3, 24, 18)
    c.poly(pts, INK, 7, join="miter", cap="butt")
    c.text(xa - 20, y0 + 16, "0", 44, "end", fill=SLATE)
    xm = (t0 + t1) / 2
    c.text(xm, 290, "pre-pulse", 46, "middle", 600)
    c.text(xm, 344, "(readout)", 44, "middle", fill=SLATE)
    c.text(xm, 400, "0.4 V, 133 ns", 44, "middle")
    xm = (t1 + t2) / 2
    c.text(xm, 236, "programming", 46, "middle", 600)
    c.text(xm, 290, "pulse", 46, "middle", 600)
    c.text(xm, 352, "4.5 V, 333 ns", 44, "middle")
    xr = t2 + 30
    c.text(xr, 172, "a device with *R* ≫ 100 Ω", 44, fill=SLATE)
    c.text(xr, 226, "sees about twice this", 44, fill=SLATE)
    w = c.text(xr, 362, "after-pulse", 46, weight=600)
    c.text(xr + w + 12, 362, "(readout)", 44, fill=SLATE)
    c.text(xr, 418, "0.25 V, 2 µs", 44)

    # ---------------- resistance
    yh, yl, ym, yx = 670, 930, 800, 1000
    c.text(40, 566, "Resistance of a device that switches", 46, weight=600)
    c.text(40 + width("Resistance of a device that switches", 46, 600) + 14, 566, "(sketch)", 44, fill=SLATE)
    c.line(xa, yl, xe, yl, LINE, 3, "10 9", cap="butt")
    c.line(xa, yx, xe - 6, yx, INK, 3, cap="butt")
    c.head(xe + 6, yx, 0, 24, 18)
    c.arrow(xa, yx, xa, 596, INK, 3, 24, 18)
    c.text(xa - 20, yh + 16, "HRS", 44, "end", 600, COLD)
    c.text(xa - 20, yl + 16, "LRS", 44, "end", 600, HOT)
    xs = 686                                                                 # middle of the set transition
    c.path(f"M{xa},{yh} L{t1},{yh} C{t1 + 50},676 {xs - 50},686 {xs - 16},692 C{xs - 8},700 {xs - 4},740 {xs},{ym}", COLD, 7, cap="butt")
    c.path(f"M{xs},{ym} C{xs + 6},845 {xs + 12},872 {xs + 28},888 C{xs + 54},910 {t2 - 90},921 {t2},925 "
           f"C{t2 + 55},922 {t2 + 105},905 {t2 + 138},875 C{t2 + 160},853 {t2 + 176},830 {t2 + 190},{ym}", HOT, 7, cap="butt")
    c.path(f"M{t2 + 190},{ym} C{t2 + 205},768 {t2 + 218},700 {t2 + 250},678 C{t2 + 265},671 {t2 + 280},{yh} {t2 + 300},{yh} L{xe},{yh}",
           COLD, 7, cap="butt")
    # delay
    c.arrow(t1 + 5, 750, xs - 8, 750, INK, 3, 22, 18, both=True)
    c.text((t1 + xs - 8) / 2, 806, "delay", 44, "middle")
    # set time
    c.text(xs + 46, 760, "set time", 44)
    c.line(xs + 38, 752, xs + 12, 784, INK, 3)
    # relaxation time
    c.arrow(t2 + 5, ym, t2 + 178, ym, INK, 3, 22, 18, both=True)
    c.text(t2 + 92, ym - 20, "*t*_{50}", 46, "middle")
    c.circle(t2 + 190, ym, 11, PAPER, INK, 4)
    c.text(t2 + 280, 790, "relaxation", 44)
    c.text(t2 + 280, 844, "time", 44)
    c.text(xe, 1062, "time (not to scale; 1 generator sample = 33 ns)", 44, "end", fill=SLATE)
    return c


# =====================================================================================================
# 5. circuit_oscillator : the relaxation oscillator (manual Fig. I.3.3c, d)
# =====================================================================================================
def circuit_oscillator():
    c = Canvas(*HALF, "circuit_oscillator")
    yt, yb = 190, 650                                                        # top and bottom rail
    xs, xr, xc, xd = 120, 310, 520, 720                                      # source, R_S, capacitor, device
    ymid = (yt + yb) / 2
    c.wire([(xs, ymid - 58), (xs, yt), (xr - 88, yt)])
    c.wire([(xr + 88, yt), (xd, yt), (xd, ymid - 88)])
    c.wire([(xc, yt), (xc, ymid - 13)])
    c.wire([(xc, ymid + 13), (xc, yb)])
    c.wire([(xd, ymid + 88), (xd, yb), (xs, yb), (xs, ymid + 58)])
    c.circle(xs, ymid, 58, PAPER, INK, 4)                                    # voltage source
    c.line(xs - 15, ymid - 24, xs + 15, ymid - 24, INK, 4)
    c.line(xs, ymid - 39, xs, ymid - 9, INK, 4)
    c.line(xs - 15, ymid + 26, xs + 15, ymid + 26, INK, 4)
    c.resistor(xr, yt)
    c.capacitor(xc, ymid)
    c.device(xd, ymid, vertical=True)
    c.dot(xc, yt)
    c.dot(xc, yb)
    c.ground(xc, yb)
    c.text(xs + 76, ymid + 16, "*V*_{0}", 46)
    c.text(xr, yt - 62, "*R*_{S}", 46, "middle")
    c.text(xc + 100, yt - 62, "*V*_{bias}", 46, "middle")
    c.text(xc - 66, ymid + 16, "*C*", 46, "end")
    c.text(xd + 60, ymid + 16, "VO_{2}", 46, weight=600)

    # ---------------- waveform of V_bias
    ax, ay, ax1 = 1095, 600, 1446
    y0, ys, yr = 150, 270, 480                                               # V_0, V_set, V_reset
    c.line(ax, y0, ax1 - 10, y0, SLATE, 3, "12 10", cap="butt")
    c.line(ax, ys, ax1 - 10, ys, HOT, 3, "12 10", cap="butt")
    c.line(ax, yr, ax1 - 10, yr, COLD, 3, "12 10", cap="butt")
    c.text(ax - 20, y0 + 16, "*V*_{0}", 46, "end", fill=SLATE)
    c.text(ax - 20, ys + 16, "*V*_{set}", 46, "end", fill=HOT)
    c.text(ax - 20, yr + 16, "*V*_{reset}", 46, "end", fill=COLD)
    T, drop = 150, 8
    tau = (T - drop) / math.log((yr - y0) / (ys - y0))
    x = ax + 6
    drops = []
    while x < ax1 - 14:
        pts = []
        for k in range(0, T - drop + 1, 2):
            if x + k > ax1 - 14:
                break
            pts.append((x + k, y0 + (yr - y0) * math.exp(-k / tau)))
        c.poly(pts, COLD, 7, cap="butt")
        if x + T <= ax1 - 14:
            c.poly([(x + T - drop, ys), (x + T, yr)], HOT, 7, cap="round")
            drops.append(x + T - drop / 2)
        x += T
    c.line(ax, ay, ax1 - 20, ay, INK, 3, cap="butt")
    c.head(ax1, ay, 0, 24, 18)
    c.arrow(ax, ay, ax, 92, INK, 3, 24, 18)
    c.text(ax + 26, 110, "*V*_{bias}", 46)
    c.text(ax1, ay + 54, "time", 44, "end", fill=SLATE)
    c.arrow(drops[0], 226, drops[1], 226, INK, 3, 22, 18, both=True)
    c.text((drops[0] + drops[1]) / 2, 208, "*T*", 46, "middle")

    # ---------------- period
    c.rect(40, 790, 1408, 268, MIST, None, 0, 8)
    w = c.formula(84, 924, ["*T* ≈ *R*_{S}*C* ln", ("frac", "*V*_{0} − *V*_{reset}", "*V*_{0} − *V*_{set}")], 52)
    xl = 880
    c.line(xl, 882, xl + 56, 882, COLD, 7)
    c.text(xl + 76, 898, "slow charging to *V*_{set}", 44)
    c.line(xl, 952, xl + 56, 952, HOT, 7)
    c.text(xl + 76, 968, "fast discharge to *V*_{reset}", 44)
    return c


# =====================================================================================================
# 6. transmission_idea : a series resistor in a transmission line as a half-transparent mirror
# =====================================================================================================
def transmission_idea():
    c = Canvas(*THIRD, "transmission_idea")
    yl = 290
    c.wire([(370, yl), (410, yl)])
    c.wire([(550, yl), (590, yl)])
    for xa, xb in ((40, 370), (590, 920)):
        c.rect(xa, yl - 35, xb - xa, 70, MIST, INK, 4, 35)
        c.text((xa + xb) / 2, yl + 16, "*Z*_{0}", 46, "middle")
    c.resistor(480, yl, L=140, T=70)
    c.text(480, yl - 58, "*R*", 46, "middle")
    # incoming, reflected, transmitted
    c.text(60, 92, "*V*_{in}", 46, weight=600, fill=GREEN)
    c.poly([(60, 196), (84, 196), (84, 136), (144, 136), (144, 196), (168, 196)], GREEN, 6, join="miter", cap="butt")
    c.arrow(190, 180, 340, 180, GREEN, 6, 34, 28)
    c.text(620, 92, "*V*_{trans}", 46, weight=600)
    c.poly([(620, 196), (644, 196), (644, 172), (704, 172), (704, 196), (728, 196)], INK, 6, join="miter", cap="butt")
    c.arrow(750, 180, 900, 180, INK, 6, 34, 28)
    c.arrow(210, 400, 60, 400, SLATE, 6, 34, 28)
    c.poly([(232, 416), (256, 416), (256, 380), (316, 380), (316, 416), (340, 416)], SLATE, 6, join="miter", cap="butt")
    c.text(60, 472, "*V*_{refl}", 46, weight=600, fill=SLATE)
    c.text(600, 398, "partly reflects,", 44, fill=SLATE)
    c.text(600, 452, "partly transmits", 44, fill=SLATE)
    # amplitudes
    c.rect(40, 512, 880, 320, MIST, None, 0, 8)
    fs = 48
    wl = width("*V*_{trans}", fs)
    wr = width("= *V*_{in}", fs) + 0.18 * fs + width("2*Z*_{0} + *R*", fs) + 0.5 * fs
    xeq = 480 - (wl + 14 + wr) / 2 + wl + 14                                  # the two equals signs are aligned
    for yb, lhs, num in ((596, "*V*_{trans}", "2*Z*_{0}"), (748, "*V*_{refl}", "*R*")):
        c.text(xeq - 14, yb + 0.36 * fs, lhs, fs, "end")
        c.formula(xeq, yb, ["= *V*_{in}", ("frac", num, "2*Z*_{0} + *R*")], fs)
    return c

# =====================================================================================================
# the Peltier stage of the R(T) run (Task 3): a wide strip for the text column of the R(T) slide
# =====================================================================================================
def stage_peltier():
    c = Canvas(1248, 330, "stage_peltier")
    c.rect(0, 0, 1248, 330, MIST, None, 0, 8)
    dx, dy = -938, -150
    c.text(1088 + dx, 236 + dy, "VO_{2} chip", 44, "middle")
    c.text(1322 + dx, 236 + dy, "PT-1000", 44, "middle")
    c.line(1088 + dx, 256 + dy, 1088 + dx, 296 + dy, INK, 3)
    c.line(1322 + dx, 256 + dy, 1322 + dx, 306 + dy, INK, 3)
    c.rect(1003 + dx, 304 + dy, 170, 44, SKY, INK, 4, 4)                     # chip
    c.rect(1272 + dx, 314 + dy, 100, 34, PAPER, INK, 4, 4)                   # sensor
    c.rect(978 + dx, 348 + dy, 450, 38, LINE, INK, 4, 4)                     # plate of the sample holder
    c.rect(1028 + dx, 386 + dy, 350, 84, HOT, INK, 4, 4)                     # Peltier module
    c.text(1203 + dx, 444 + dy, "Peltier", 46, "middle", 600, PAPER)
    c.text(560, 96, "For the *R*(*T*) run", 46, weight=600)
    c.text(560, 168, "a Peltier stage heats the chip", 42, fill=SLATE)
    c.text(560, 226, "PT-1000 sensor beside the chip", 42, fill=SLATE)
    c.text(560, 284, "one run, about 5 K/min", 42, fill=SLATE)
    return c


FIGS = {f.__name__: f for f in (device_nanogap, device_array, circuit_dc, circuit_pulsed, pulse_sequence,
                                circuit_oscillator, transmission_idea, stage_peltier)}

if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGS)
    for nme in names:
        FIGS[nme]().save(ASSETS)
