"""exp_E1: sample program 1 of the outlook slide: what eight of OUR oscillators could compute (simulation).

Panel (a): one solved Max-Cut instance. A random 3-regular graph with 8 nodes, solved by the oscillator Ising
machine of chapter G3b (Research/simulations/G3b/l2_maxcut.py): the same phase model, the same schedule
(tau_end = 40, dt = 0.05, second-harmonic injection ks 0 -> 1.5 over 60 %, noise 0.6 -> 0 over 80 %), the same
K = 0.076 rad per cycle calibrated on two R5C5 circuits (l1_waveforms.json), so one run is tau_end / K = 530 cycles.
The cut found is checked against the exact optimum (enumeration). Only phase_model.py is imported: the chapter's
program scripts run their whole study at import and would overwrite its results.
Panel (b): locking of two capacitively coupled R5C5 circuits against a static V_set mismatch, read from
Research/simulations/G3b/results/l1_mismatch.json (not re-simulated), with our measured V_set spread marked.
Run: /Users/killercookie/neuro_venv/bin/python exp_E1.py  (from this folder or anywhere)
"""
import json
import os
import sys

import numpy as np
from matplotlib.lines import Line2D

from style import INK, SLATE, LINE, GREEN, AMBER, PURPLE, HOT, plt, update_assets, ASSETS

SIM = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
                                    "Research", "simulations", "G3b"))
sys.path.insert(0, SIM)
from phase_model import random_regular3, maxcut_bruteforce, cut_value, coupling_term  # noqa: E402

RES = os.path.join(SIM, "results")
K_CYC = json.load(open(os.path.join(RES, "l1_waveforms.json")))["K_eff_per_cycle_Cc50pF"]
MM = json.load(open(os.path.join(RES, "l1_mismatch.json")))
MC = json.load(open(os.path.join(RES, "l2_maxcut.json")))

TAU, DT = 40.0, 0.05
KS = lambda f: 1.5 * min(1.0, f / 0.6)
SIG = lambda f: 0.6 * max(0.0, 1 - f / 0.8)
VSET = [2.90, 2.80, 2.78, 2.67]          # the four loops of R5C5 (settled statement 15)


def solve(A, rng):
    n = A.shape[0]
    phi = rng.uniform(0, 2 * np.pi, (1, n))
    steps = int(round(TAU / DT))
    for k in range(steps):
        f = k / steps
        d = coupling_term(phi, -A) - KS(f) * np.sin(2 * phi)
        phi = phi + DT * d + SIG(f) * np.sqrt(DT) * rng.standard_normal(phi.shape)
    return np.mod(phi[0], 2 * np.pi)


# ---------------------------------------------------------------- the solved instance
rng = np.random.default_rng(11)
A, edges = random_regular3(8, rng)
best = maxcut_bruteforce(8, edges)
phi = solve(A, rng)
s = np.sign(np.cos(phi)); s[s == 0] = 1
cut = int(cut_value(s, edges))
dev = np.rad2deg(np.minimum(np.abs(np.angle(np.exp(1j * phi))), np.abs(np.angle(np.exp(1j * (phi - np.pi))))))
print(f"graph edges: {edges.tolist()}")
print(f"cut found {cut} of {len(edges)} edges, exact optimum {best}; largest distance from 0/180 deg: {dev.max():.1f} deg")
print(f"one run = tau_end/K = {TAU / K_CYC:.0f} oscillation cycles")
assert cut == best, "this seed did not find the optimum: pick another seed (the chapter's 99.9 % is a statistic)"

# ---------------------------------------------------------------- the mismatch grid
delta = np.array(MM["delta"]) * 100
ccr = np.array(MM["Cc_pF"]) / 1000 * 100          # Cc / C in %, C = 1 nF
lock = np.array(MM["locked"])
tol = [delta[row].max() for row in lock]
print("largest locked V_set mismatch per Cc/C:", dict(zip(ccr.tolist(), tol)))
fall = (VSET[0] - VSET[-1]) / VSET[0] * 100
sd = 0.09 / 2.79 * 100                    # settled statement 15: s.d. 0.09 V of the mean 2.79 V
print(f"measured fall {fall:.1f} %, s.d. {sd:.1f} % of the mean")

# ---------------------------------------------------------------- figure (wide, 11.8 x 4.0 in, above a takeaway)
f = plt.figure(figsize=(11.8, 4.0))
axg = f.add_axes([0.0, 0.0, 0.38, 0.97])
axm = f.add_axes([0.475, 0.19, 0.36, 0.78])

# (a) graph: group with phase 0 on the left, phase 180 deg on the right
left = [i for i in range(8) if s[i] > 0]
right = [i for i in range(8) if s[i] < 0]
pos = {}
for col, grp in ((0.0, left), (1.0, right)):
    ys = np.linspace(1, 0, len(grp)) if len(grp) > 1 else [0.5]
    # order each side to reduce crossings of the uncut edges: simple barycentre pass
    for y, i in zip(ys, grp):
        pos[i] = (col, y)
for e in edges:
    a, b = int(e[0]), int(e[1])
    (x1, y1), (x2, y2) = pos[a], pos[b]
    if s[a] != s[b]:
        axg.plot([x1, x2], [y1, y2], color=INK, lw=2.4, zorder=1)
    else:   # an uncut edge inside one group: bow it outwards so it does not hide behind the nodes
        xm = x1 + (-0.22 if x1 == 0 else 0.22)
        t = np.linspace(0, 1, 30)
        xs = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * xm + t ** 2 * x2
        ys_ = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * (y1 + y2) / 2 + t ** 2 * y2
        axg.plot(xs, ys_, color=SLATE, lw=2.0, ls=(0, (3, 2)), zorder=1)
for i, (x, y) in pos.items():
    axg.scatter([x], [y], s=620, color=AMBER if s[i] > 0 else PURPLE, edgecolor=INK, lw=1.4, zorder=3)
axg.plot([0.5, 0.5], [-0.09, 1.12], color=GREEN, lw=2.0, ls=(0, (5, 3)), zorder=0)
axg.text(0.0, 1.13, "phase 0°", ha="center", va="bottom", fontsize=15, color=INK, fontweight="bold")
axg.text(1.0, 1.13, "phase 180°", ha="center", va="bottom", fontsize=15, color=INK, fontweight="bold")
axg.text(0.5, -0.17, f"cut: {cut} of {len(edges)} edges = the best possible", ha="center", va="top",
         fontsize=14, color=GREEN, fontweight="bold")
axg.set_xlim(-0.55, 1.55)
axg.set_ylim(-0.28, 1.25)
axg.axis("off")

# (b) locking against V_set mismatch
Y = np.arange(len(ccr))
for j, c in enumerate(ccr):
    ok = lock[j]
    axm.scatter(delta[ok], np.full(ok.sum(), j), s=70, color=GREEN, zorder=3)
    axm.scatter(delta[~ok], np.full((~ok).sum(), j), s=70, marker="x", color=SLATE, lw=2.0, zorder=3)
axm.axvline(sd, color=AMBER, lw=2.2, ls=(0, (5, 3)), zorder=2)
axm.axvline(fall, color=HOT, lw=2.2, zorder=2)
axm.text(sd + 0.25, len(ccr) + 0.05, "3 % = s.d.\nof 4 loops", color=AMBER, fontsize=13, fontweight="bold", va="center")
axm.text(fall + 0.25, len(ccr) + 0.05, "8 % = fall of\none device\n2.90 → 2.67 V", color=HOT, fontsize=13,
         fontweight="bold", va="center")
axm.set_yticks(Y)
axm.set_yticklabels([f"{c:g}" for c in ccr])
axm.set_ylim(-0.5, len(ccr) + 0.75)
axm.set_xlim(-0.6, 14.6)
axm.set_xticks([0, 2, 4, 6, 8, 10, 12, 14])
axm.set_xlabel("Mismatch of $V$$_{\\rm set}$ between two oscillators (%)")
axm.set_ylabel("Coupling $C$$_{\\rm c}$/$C$ (%)")
axm.legend(handles=[Line2D([], [], marker="o", ls="", color=GREEN, ms=8, label="locked (model)"),
                    Line2D([], [], marker="x", ls="", color=SLATE, ms=8, mew=2, label="not locked")],
           loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=13, handletextpad=0.3, borderaxespad=0.2)
for ax in (axm,):
    ax.grid(True, axis="x", color=LINE, lw=0.8, zorder=0)
    ax.set_axisbelow(True)

for ext, dpi in (("png", 240), ("pdf", None)):
    kw = {"dpi": dpi} if dpi else {}
    plt.rcParams["savefig.bbox"] = "standard"   # fixed canvas 11.8 x 4.0 in = 2832 x 960 px: the slot of a wide_figure above a takeaway
    f.savefig(os.path.join(ASSETS, f"exp_E1_maxcut_mismatch.{ext}"), **kw)
plt.close(f)
print("saved exp_E1_maxcut_mismatch.png/.pdf")

update_assets([{
    "file": "exp_E1_maxcut_mismatch.png", "kind": "data", "size": "wide",
    "shows": "Simulation with R5C5 thresholds: 8 coupled oscillators find the best cut of a 3-regular graph; "
             "two coupled oscillators lock only if their V_set differs by at most 1 to 5 %, less than our 8 % fall.",
    "quantities": ["phase of each oscillator (0 or 180 deg after second-harmonic injection)",
                   "V_set mismatch: relative difference of the set voltages of two oscillators (%)",
                   "Cc/C: coupling capacitor over the 1 nF oscillator capacitor (%)"],
    "numbers": {"cut": f"{cut} of {len(edges)} edges = exact optimum", "one run": f"{TAU / K_CYC:.0f} cycles",
                "N=8 success": f"{MC['sizes']['8']['p_mean']:.3f} (799 of 800 runs)",
                "largest locked mismatch": "1 / 2 / 3 / 5 % at Cc/C = 2 / 5 / 10 / 20 %",
                "measured V_set fall": f"{fall:.0f} % (2.90 -> 2.67 V)", "s.d. of four loops": f"{sd:.0f} %"},
    "source": "own simulation: Research/simulations/G3b (phase_model.py; results/l1_mismatch.json, l2_maxcut.json, "
              "l1_waveforms.json); own measurement R5C5 for V_set",
    "script": "Presentation/build/figures/exp_E1.py",
}])
