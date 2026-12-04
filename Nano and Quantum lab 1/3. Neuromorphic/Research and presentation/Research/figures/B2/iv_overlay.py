"""B2: overlay of the Task 2 I(V) sweeps of the five devices (raw lab data, read only).
Run: /Users/killercookie/neuro_venv/bin/python iv_overlay.py  -> own_task2_iv_overlay.png beside this file."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = "/Users/killercookie/neuro_lab/neuromorph_phi/task_2_measurement"
HERE = os.path.dirname(os.path.abspath(__file__))
I0 = -0.33e-6  # current offset of the set-up (zero offset of AI1), as in the report's make_figures.py
devs = (("r1c1", "R1C1", "#7b5ea7", ":"), ("r1c2", "R1C2", "#c9a227", "-."),
        ("r1c3", "R1C3", "#2a9d8f", "--"), ("r3c2", "R3C2", "#2f6db5", "-"),
        ("r5c5", "R5C5 (switches)", "#c0392b", "-"))

plt.rcParams.update({"font.size": 9, "font.family": "serif", "mathtext.fontset": "cm",
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#dddddd", "grid.linewidth": 0.5,
                     "legend.frameon": False, "savefig.bbox": "tight"})
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.6))
print("device | R (V_set<=1 V or 0.5 V for R5C5) | V_bias, I, P at V_set=4 V (up sweep) | max P on the HRS")
for key, lab, col, ls in devs:
    d = np.loadtxt(os.path.join(DATA, f"task_2_switch_sweep_{key}.txt"), comments="#", skiprows=3)
    V, I = d[:, 4], d[:, 5] - I0
    up = np.arange(len(d)) <= np.argmax(d[:, 1])
    m = up & (d[:, 1] <= (0.5 if key == "r5c5" else 1.0))
    g = np.polyfit(V[m], I[m], 1)[0]
    im = np.argmax(d[:, 1])
    hrs = I < 2e-4  # below 0.2 mA: HRS (R5C5's LRS carries > 0.6 mA)
    if key == "r5c5":
        iset = np.argmax(np.abs(np.diff(I)) > 2e-4)
        hrs = np.arange(len(d)) <= iset
    P = V * I
    print(f"{lab:16s} | {1/g/1e3:5.1f} kOhm | {V[im]:.3f} V, {I[im]*1e6:6.1f} uA, {P[im]*1e3:.3f} mW | {P[hrs].max()*1e3:.3f} mW")
    # break the line at the jumps so set/reset show as dotted verticals
    j = np.where(np.abs(np.diff(I)) > 2e-4)[0]
    Vn, In = np.insert(V, j + 1, np.nan), np.insert(I, j + 1, np.nan)
    for ax in axs:
        ax.plot(Vn, np.abs(In) * 1e3, ls, color=col, lw=1.1, label=lab)
        for k in j:
            ax.plot(V[k:k + 2], np.abs(I[k:k + 2]) * 1e3, ":", color=col, lw=0.6)
axs[0].set_xlabel(r"$V_\mathrm{bias}$ (V)"); axs[0].set_ylabel(r"$I$ (mA)")
axs[0].set_xlim(0, 4.05); axs[0].set_ylim(-0.03, 2.1); axs[0].legend(loc="upper right", fontsize=7)
axs[0].set_title("a) linear scale", loc="left", fontsize=9)
axs[1].set_yscale("log"); axs[1].set_ylim(1e-3, 3)
axs[1].set_xlabel(r"$V_\mathrm{bias}$ (V)"); axs[1].set_ylabel(r"$|I|$ (mA)"); axs[1].set_xlim(0, 4.05)
axs[1].set_title("b) log scale", loc="left", fontsize=9)
fig.savefig(os.path.join(HERE, "own_task2_iv_overlay.png"), dpi=200)
print("saved own_task2_iv_overlay.png")
