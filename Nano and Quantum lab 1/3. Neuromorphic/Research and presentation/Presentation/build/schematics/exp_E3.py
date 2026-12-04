"""exp_E3.py : outlook schematic "from this lab to quantum neural networks" (expansion slide E3).

    /Users/killercookie/neuro_venv/bin/python exp_E3.py

Output: Presentation/assets/exp_E3_ising_bridge.svg / .png, canvas 2832 x 960 px (11.8 x 4.0 in at 240 px per inch:
the slot of a wide_figure above a takeaway card, so 44 px labels show at 13 pt).
Content from chapters S5 (Table S5:tab:carry, Section S5:sec:meet), F3 (Ising energy, annealers, QAOA), F2 (memristors
at 4.2 K), F6 (parametron and Kerr cat qubit); every statement and number is listed in build/fragments/E3_sources.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import AMBER, INK, MIST, PAPER, PURPLE, SKY, SLATE, Canvas  # noqa: E402

ASSETS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets"))
W, H = 2832, 960
PX = [(16, 880), (956, 920), (1936, 880)]          # (x, width) of the three panels
PY, PH = 16, 928


def spin(c, x, y, up, r=46):
    """a node of the graph: amber = spin up (phase 0), sky = spin down (phase pi), white arrow inside"""
    c.circle(x, y, r, AMBER if up else SKY, INK, 4)
    if up:
        c.arrow(x, y + 28, x, y - 30, PAPER, 6, L=22, W=22)
    else:
        c.arrow(x, y - 28, x, y + 30, PAPER, 6, L=22, W=22)


def card(c, x, y, w, h, head, lines, accent):
    c.rect(x, y, w, h, PAPER, INK, 4, 8)
    c.rect(x, y, 18, h, accent, None, 0, 4)
    c.text(x + 46, y + 66, head, 46, weight=600)
    for k, s in enumerate(lines):
        c.text(x + 46, y + 132 + 60 * k, s, 44, fill=SLATE if k == len(lines) - 1 and s.endswith("]") else INK)


def build():
    c = Canvas(W, H, "exp_E3_ising_bridge")
    for x, w in PX:
        c.rect(x, PY, w, PH, MIST, None, 0, 8)
    for x0 in (896, 1876):                                         # arrows between the panels
        c.arrow(x0 + 8, 480, x0 + 52, 480, INK, 8, L=26, W=30)

    # ---------------- panel A: the shared energy function
    xa, wa = PX[0]
    cx = xa + wa / 2
    c.text(cx, 92, "Shared: one energy", 48, "middle", 700)
    nodes = [(cx - 170, 200, True), (cx + 170, 200, False), (cx + 170, 400, True), (cx - 170, 400, False)]
    for i in range(4):                                             # a 4-node ring: the best cut alternates the spins
        (x1, y1, _), (x2, y2, _) = nodes[i], nodes[(i + 1) % 4]
        c.line(x1, y1, x2, y2, INK, 4)
    for x, y, up in nodes:
        spin(c, x, y, up)
    c.text(cx, 176, "*J*_{ij}", 44, "middle")
    c.text(cx - 270, 316, "*s*_{i}", 44, "middle")
    c.formula(cx, 520, ["*H* = −", "Σ_{i<j}", "*J*_{ij}*s*_{i}*s*_{j}"], 54, anchor="middle", gap=0.15)
    c.text(xa + 60, 650, "*s*_{i} = ±1: spin up or down,", 44)
    c.text(xa + 60, 712, "or oscillator phase 0 or π", 44)
    c.text(xa + 60, 774, "*J*_{ij}: coupling of nodes *i* and *j*", 44)
    c.text(cx, 884, "Max-Cut, Hopfield networks", 44, "middle", fill=SLATE)

    # ---------------- panel B: different physics, the same minimum
    xb, wb = PX[1]
    c.text(xb + wb / 2, 92, "Different: the physics", 48, "middle", 700)
    card(c, xb + 40, 140, wb - 80, 330, "VO₂ oscillator network",
         ["classical phases, plus noise", "no superposition, no entanglement", "9 oscillators, Max-Cut, 220 K [5]"], AMBER)
    card(c, xb + 40, 510, wb - 80, 330, "Quantum annealer, QAOA",
         ["qubits in superposition", "annealer: tunnelling, 5374 spins", "QAOA: the same *H* on gates"], PURPLE)
    c.text(xb + wb / 2, 902, "neither has an accepted speed-up", 44, "middle", fill=SLATE)

    # ---------------- panel C: where the hardware meets today
    xc, wc = PX[2]
    c.text(xc + wc / 2, 92, "Where the hardware meets", 48, "middle", 700)
    rows = [("Annealer as a neural network", "88.8 % on a 100-image MNIST test"),
            ("Parametron → Kerr cat qubit", "phases 0 and π in superposition"),
            ("Quantum reservoir", "fixed dynamics, trained readout"),
            ("Memristors next to qubits", "TiO₂ programmed at 4.2 K")]
    for k, (head, sub) in enumerate(rows):
        y = 128 + 188 * k
        c.rect(xc + 40, y, wc - 80, 168, PAPER, INK, 4, 8)
        c.rect(xc + 40, y, 18, 168, SKY, None, 0, 4)
        c.text(xc + 86, y + 66, head, 46, weight=600)
        c.text(xc + 86, y + 130, sub, 44)
    c.text(xc + wc / 2, 918, "no quantum advantage shown yet", 44, "middle", fill=SLATE)
    return c


if __name__ == "__main__":
    build().save(ASSETS)
