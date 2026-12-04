"""thumbs.py : four simplified pictures for the summary slide (review round 1).

The summary slide showed the full result plots shrunk to a quarter: nothing could be read. These are the same
data with ONE feature each, on the same canvas (so the four tiles line up), with type that survives the size.
Every number printed is computed from the data by the functions of the full figures.

    /Users/killercookie/neuro_venv/bin/python thumbs.py
"""
import os

import numpy as np
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

import data as D
import figs
import figs_requested_g2a as G
from style import INK, SLATE, HOT, COLD, GREEN, ASSETS, plt, update_assets

SIZE = (4.0, 3.4)          # inches; shown about 2.5 in wide on the slide
FS, FS_T = 17, 15          # labels, ticks


def _fig():
    f, ax = plt.subplots(figsize=SIZE)
    f.subplots_adjust(left=0.215, right=0.965, bottom=0.215, top=0.955)
    ax.tick_params(labelsize=FS_T)
    return f, ax


def _save(f, name):
    with plt.rc_context({"savefig.bbox": "standard"}):                          # fixed canvas: equal tiles
        f.savefig(os.path.join(ASSETS, name + ".png"), dpi=300)
    plt.close(f)
    print("  saved", name)


def thumb_loop():
    l = D.loops()[0]; st = D.loop_stats()
    V, I = l["V"], l["I"] * 1e3
    s, r = l["i_set"], l["i_res"]
    f, ax = _fig()
    figs._loop(ax, l, lw=2.8, jumps=False)        # the jump lines would run through the two labels
    ax.plot(V[s], I[s], "o", ms=11, color=HOT, mec="white", mew=1.5, zorder=5)
    ax.plot(V[r], I[r], "o", ms=11, color=COLD, mec="white", mew=1.5, zorder=5)
    ax.text(V[s] + 0.25, I[s] + 0.2, f"on: {st['Vset']:.1f} V", color=HOT, fontsize=FS, fontweight="semibold", ha="right")
    ax.text(V[r] + 0.22, I[r] - 0.02, f"off: {st['Vreset']:.1f} V", color=COLD, fontsize=FS, fontweight="semibold",
            ha="left", va="center")
    ax.set_xlim(-0.1, 3.3); ax.set_ylim(-0.08, 2.0)
    ax.set_xlabel(r"Bias, $V_\mathrm{bias}$ (V)", fontsize=FS); ax.set_ylabel(r"Current, $I$ (mA)", fontsize=FS)
    _save(f, "thumb_loop")
    return {"V_set": f"{st['Vset']:.2f} V", "V_reset": f"{st['Vreset']:.2f} V"}


def thumb_rt():
    r = D.rt()
    T, R = r["T"], r["R"]
    th, tc = r["heating"]["Tmid"], r["cooling"]["Tmid"]
    f, ax = _fig()
    for m, col, mk in ((r["heat"], HOT, "o"), (r["cool"], COLD, "s")):
        ax.plot(T[m], R[m], mk, color=col, ms=4.5, mfc="none", mew=1.1, alpha=0.85)
    ax.set_yscale("log")
    ax.plot([th], [1e3], "o", color=HOT, ms=11, mec="white", mew=1.5, zorder=6)
    ax.text(th + 1.2, 4.5e3, f"{th:.0f} °C", color=HOT, fontsize=FS, fontweight="semibold", ha="left", va="center")
    ax.text(27, 2.2e2, "÷ 1000", color=INK, fontsize=FS, fontweight="semibold", ha="left", va="center")
    ax.set_xlim(22, 72); ax.set_ylim(30, 2.5e5)
    ax.yaxis.set_major_locator(LogLocator(10))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: {1e2: "100 Ω", 1e3: "1 kΩ", 1e4: "10 kΩ",
                                                              1e5: "100 kΩ"}.get(v, "")))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlabel(r"Temperature, $T$ (°C)", fontsize=FS); ax.set_ylabel(r"Resistance, $R$", fontsize=FS)
    f.subplots_adjust(left=0.27)
    _save(f, "thumb_rt")
    return {"T_IMT heating": f"{th:.0f} C", "T_IMT cooling": f"{tc:.0f} C"}


def thumb_thermometer():
    o = G.compute()
    f, ax = _fig()
    for L in o["loops"]:
        ax.plot(L["P"][L["ok"]] * 1e6, L["Te"][L["ok"]], "o", color=COLD, ms=4.2, mfc="none", mew=1.0, alpha=0.8, zorder=3)
    pp = np.linspace(0, 300, 10)
    ax.plot(pp, o["T_amb"] + o["Rth"] * pp * 1e-6, "-", color=GREEN, lw=2.6, zorder=4)
    ax.axhline(o["T_heat"], color=HOT, ls=":", lw=2.4, zorder=2)
    ax.text(8, o["T_heat"] - 1.2, "transition", color=HOT, fontsize=FS, fontweight="semibold", va="top", ha="left")
    ax.plot([o["Pset"] * 1e6], [o["Teff_set"]], "o", color=INK, ms=11, mec="white", mew=1.5, zorder=6)
    ax.text(o["Pset"] * 1e6 + 6, o["Teff_set"] + 2.2, f"set: {o['Teff_set']:.0f} °C", color=INK, fontsize=FS,
            fontweight="semibold", ha="right", va="bottom")
    ax.set_xlim(0, 300); ax.set_ylim(24, 64)
    ax.set_xticks([0, 100, 200])                       # a tick label at 300 would be cut by the fixed canvas
    ax.set_xlabel(r"Power, $P$ (µW)", fontsize=FS); ax.set_ylabel(r"$T_\mathrm{eff}$ (°C)", fontsize=FS)
    _save(f, "thumb_thermometer")
    return {"T_eff at the set": f"{o['Teff_set']:.0f} C", "T_IMT heating": f"{o['T_heat']:.0f} C"}


def thumb_recovery():
    sr = D.sup_relax()
    f, ax = _fig()
    lab = {}
    for ro, col in ((0.6, COLD), (2.0, HOT)):
        c = sr["curves"][ro]
        ax.plot(c["t"] / 1e3, c["R"] / 1e3, "-", color=col, lw=2.6)
        ax.plot([c["t50"] / 1e3], [c["R50"] / 1e3], "o", ms=11, color=col, mec="white", mew=1.5, zorder=6)
        lab[ro] = c["t50"] / 1e3
    c6, c20 = sr["curves"][0.6], sr["curves"][2.0]
    ax.text(c6["t50"] / 1e3 + 0.10, c6["R50"] / 1e3 * 0.98, f"{lab[0.6]:.2f} µs", color=COLD, fontsize=FS,
            fontweight="semibold", ha="left", va="center")
    ax.text(c20["t50"] / 1e3 - 0.02, c20["R50"] / 1e3 * 0.72, f"{lab[2.0]:.2f} µs", color=HOT, fontsize=FS,
            fontweight="semibold", ha="center", va="top")
    ax.set_yscale("log"); ax.set_ylim(5, 60)
    ax.set_yticks([5, 10, 20, 50]); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:g}"))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlim(-0.1, 1.9)
    ax.set_xlabel(r"Time after the pulse, $t$ (µs)", fontsize=FS); ax.set_ylabel(r"$R$ of 2p2 (kΩ)", fontsize=FS)
    _save(f, "thumb_recovery")
    return {"t50 at 0.6 V entered readout": f"{lab[0.6]:.2f} us", "t50 at 2.0 V": f"{lab[2.0]:.2f} us"}


ALL = (("thumb_loop", thumb_loop, "The first switching loop of R5C5 with the set and reset points (summary tile).",
        "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt"),
       ("thumb_rt", thumb_rt, "R(T) of R5C5 with the transition on heating marked (summary tile).",
        "own data: task_3_measurement/task_3_r5c5_RT.txt"),
       ("thumb_thermometer", thumb_thermometer, "Effective temperature of R5C5 against power with the mean-heating line, "
        "the transition temperature and the set point (summary tile).",
        "own data: task_2 loops read with the task_3 R(T) heating curve (as thermometer_teff_power.png)"),
       ("thumb_recovery", thumb_recovery, "Recovery of device 2p2 at the lowest and the highest readout level with the "
        "two half-way points (summary tile).",
        "supervisor's data (device 2p2, 22 Oct 2026): teacher data/lab2/chip4_2p2_switching*.txt"))

if __name__ == "__main__":
    entries = []
    for name, fn, shows, src in ALL:
        nums = fn()
        entries.append({"file": name + ".png", "kind": "data", "size": "third", "shows": shows,
                        "quantities": ["simplified version of the full figure: see its entry for the quantities"],
                        "numbers": nums, "source": src, "script": "Presentation/build/figures/thumbs.py"})
    update_assets(entries)
