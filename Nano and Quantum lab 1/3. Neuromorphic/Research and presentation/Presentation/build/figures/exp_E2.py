"""Expansion slide E2 (Outlook): what a spiking VO2 neuron built from our device could do.
SIMULATION with the measured thresholds of R5C5, not measured.

Panel a: f-I curve of the one-switch leaky integrate-and-fire neuron (C = 1 nF parallel to the device, current-source
         input), computed here with the device model of chapter G3c (Research/simulations/G3c/vo2dev.py: measured HRS
         branch of Task 2 as the leak, V_set = 2.79 V, V_reset = 0.29 V, I_hold = 0.67 mA).
Panel b: test accuracy of the 40-neuron rate-coded "two moons" classifier, read from the output of
         Research/simulations/G3c/g3c_5_classifier.py (g3c_5_classifier.out: mean +- SD over 10 seeds).

    cd Presentation/build/figures && /Users/killercookie/neuro_venv/bin/python exp_E2.py
Writes ../../assets/exp_E2_neuron_sim.png (240 px per inch) and .pdf.
"""
import importlib.util
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G3C = os.path.normpath(os.path.join(HERE, "..", "..", "..", "Research", "simulations", "G3c"))

# the G3c device model (it sets its own rcParams, so it is loaded BEFORE the slide style)
_spec = importlib.util.spec_from_file_location("vo2dev", os.path.join(G3C, "vo2dev.py"))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

from style import INK, SLATE, LINE, HOT, COLD, GREEN, AMBER, ASSETS, plt, update_assets  # noqa: E402

NAME = "exp_E2_neuron_sim"
C = 1e-9

# ------------------------------------------------------------------ panel a: f-I curve (model)
I = np.linspace(0.0, 0.80e-3, 1601)
f = np.array([1 / m.isi(i, C) if i > 0 else 0.0 for i in I])     # 0 where the node never reaches V_set
f[~np.isfinite(f)] = 0.0
I_rh = float(m.ISET_LOOPS.mean())          # measured set current, 92 +- 4 uA (mean, SD of 4 loops)
I_rh_sd = float(m.ISET_LOOPS.std(ddof=1))
k = int(np.argmax(f))
f_max, I_fmax = f[k], I[k]
f_02 = 1 / m.isi(0.20e-3, C)
print("rheobase (measured set current): %.0f +- %.0f uA" % (I_rh * 1e6, I_rh_sd * 1e6))
print("max rate %.0f kHz at %.2f mA; f(0.20 mA) = %.1f kHz; latch-up above %.2f mA" % (f_max / 1e3, I_fmax * 1e3, f_02 / 1e3, m.I_HOLD * 1e3))
E_C = 0.5 * C * (m.VSET ** 2 - m.VRESET ** 2)
print("capacitor energy per spike at 1 nF: %.2f nJ" % (E_C * 1e9))

# ------------------------------------------------------------------ panel b: classifier accuracy (from the .out file)
out = open(os.path.join(G3C, "g3c_5_classifier.out"), encoding="utf-8").read()
acc = {k: (float(a), float(s)) for k, a, s in re.findall(r"accuracy (\w+ ?%?)\s*:\s*([\d.]+) \+- ([\d.]+)", out)}
acc = {k.strip(): v for k, v in acc.items()}
print("accuracies:", acc)

# ------------------------------------------------------------------ figure
fig = plt.figure(figsize=(11.8, 3.85))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.62)
ax = fig.add_subplot(gs[0, 0])
bx = fig.add_subplot(gs[0, 1])

# a: bands, curve, annotations
ax.axvspan(0, I_rh * 1e3, color=COLD, alpha=0.12, lw=0)
ax.axvspan(m.I_HOLD * 1e3, 0.8, color=HOT, alpha=0.14, lw=0)
ax.plot(I * 1e3, f / 1e3, color=GREEN, lw=2.6, zorder=3)
ax.text(I_rh * 1e3 / 2, 118, "silent below 92 µA", color=COLD, ha="center", va="center", rotation=90,
        fontsize=13, fontweight="bold")
ax.text((m.I_HOLD * 1e3 + 0.8) / 2, 118, "latched above 0.67 mA", color=HOT, ha="center", va="center", rotation=90,
        fontsize=13, fontweight="bold")
ax.plot([I_fmax * 1e3], [f_max / 1e3], "o", ms=7, color=GREEN, mec="white", mew=1.2, zorder=4)
ax.annotate("%.0f kHz max" % (f_max / 1e3), xy=(I_fmax * 1e3, f_max / 1e3), xytext=(0.50, 205),
            fontsize=13, color=INK, ha="right", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=1.0, shrinkA=2, shrinkB=5))
ax.text(0.40, 95, "rate grows\nwith input", color=GREEN, fontsize=13, ha="left", va="top")
ax.set_xlim(0, 0.8)
ax.set_ylim(0, 235)
ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
ax.set_xlabel("Input current, $I_{\\mathrm{in}}$ (mA)")
ax.set_ylabel("Firing rate, $f$ (kHz)")
ax.grid(True, axis="y", color=LINE, lw=0.8, zorder=0)
ax.set_axisbelow(True)

# b: dot plot with SD bars (a dot plot, so the axis need not start at zero)
rows = [("linear", "No neurons\n(linear read‑out)", SLATE),
        ("ideal", "40 VO₂ neurons,\nideal rates", GREEN),
        ("count", "Spike counts\nin 200 µs", GREEN),
        ("3 %", "+ 3 % threshold\nspread", GREEN),
        ("10 %", "+ 10 % threshold\nspread", AMBER)]
y = np.arange(len(rows))[::-1]
for yi, (key, lab, col) in zip(y, rows):
    a, s = acc[key]
    lo, hi = s, min(s, 1.0 - a)                 # an accuracy cannot pass 100 %: the SD bar is cut there
    bx.errorbar(a * 100, yi, xerr=[[lo * 100], [hi * 100]], fmt="o", ms=8, color=col, ecolor=col, elinewidth=2.0,
                capsize=4, zorder=3)
    txt = ("%.1f ± %.1f %%" if s < 0.015 else "%.0f ± %.0f %%") % (a * 100, s * 100)
    bx.text(101.2, yi, txt, va="center", ha="left", fontsize=13, color=INK if col == AMBER else col)
bx.set_yticks(y)
bx.set_yticklabels([r[1] for r in rows], fontsize=13, color=INK)
bx.tick_params(axis="y", length=0)
bx.spines["left"].set_visible(False)
bx.set_xlim(78, 100)
bx.spines["right"].set_visible(False)
bx.set_xticks([80, 85, 90, 95, 100])
bx.set_ylim(-0.6, len(rows) - 0.4)
bx.set_xlabel("Test accuracy, two‑moons task (%)")
bx.grid(True, axis="x", color=LINE, lw=0.8, zorder=0)
bx.set_axisbelow(True)

png = os.path.join(ASSETS, NAME + ".png")
fig.savefig(png, dpi=240)
fig.savefig(os.path.join(ASSETS, NAME + ".pdf"))
plt.close(fig)
print("  saved", png)

update_assets([{
    "file": NAME + ".png", "kind": "data", "size": "wide",
    "shows": "Simulation (not measured) of a spiking neuron made of R5C5 and 1 nF: (a) firing rate against input current, "
             "silent below the set current and latched above the holding current; (b) accuracy of a 40-neuron rate-coded classifier.",
    "quantities": ["I_in: input current into the node (mA)", "f: firing rate of the neuron (kHz)",
                   "test accuracy on the two-moons task (%), mean +- SD of 10 seeds"],
    "numbers": {"I_rheobase": "%.0f +- %.0f uA (measured set current)" % (I_rh * 1e6, I_rh_sd * 1e6),
                "I_hold": "0.67 mA", "f_max": "%.0f kHz at 1 nF" % (f_max / 1e3),
                **{"acc_" + k.replace(" ", ""): "%.3f +- %.3f" % v for k, v in acc.items()}},
    "source": "own simulation, chapter G3c: Research/simulations/G3c/vo2dev.py, g3c_1_lif.py, g3c_5_classifier.out",
    "script": "Presentation/build/figures/exp_E2.py",
}])
