"""One function per slide data figure. Run make_all.py to build every figure."""
import numpy as np
from matplotlib.ticker import LogLocator, NullFormatter, FuncFormatter, MultipleLocator
from matplotlib.lines import Line2D

import data as D
from style import (INK, SLATE, LINE, MIST, HOT, COLD, GREEN, AMBER, SKY, PURPLE,
                   subplots, save, arrow, grid, plt)

SCRIPT = "Presentation/build/figures/figs.py"
VB = r"Bias voltage on the device, $V_\mathrm{bias}$ (V)"
CUR = r"Current, $I$ (mA)"
ENTRIES = []


def entry(file, size, shows, quantities, numbers, source):
    ENTRIES.append(dict(file=file, kind="data", size=size, shows=shows, quantities=quantities,
                        numbers=numbers, source=source, script=SCRIPT))


def fmt(x, dx, nd):
    return f"{x:.{nd}f} ± {dx:.{nd}f}"


def ktick(ax, axis="y"):
    f = FuncFormatter(lambda v, p: f"{v:g}")
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(f)


# ===================================================================== 1. I(V) loop of R5C5
def _loop(ax, l, hrs_col=COLD, lrs_col=HOT, jumps=True, lw=2.2, x="V", alpha=1.0, label_jumps=True):
    V = l[x] if x == "V" else l["Vd"]
    I = l["I"] * 1e3
    s, r = l["i_set"], l["i_res"]
    n = len(V)
    up = slice(0, s + 1); lrs = slice(s + 1, r + 1); down = slice(r + 1, n)
    ax.plot(V[up], I[up], "-", color=hrs_col, lw=lw, alpha=alpha, solid_capstyle="round")
    ax.plot(V[down], I[down], "-", color=hrs_col, lw=lw, alpha=alpha, solid_capstyle="round")
    ax.plot(V[lrs], I[lrs], "-", color=lrs_col, lw=lw, alpha=alpha, solid_capstyle="round")
    if jumps:
        ax.plot(V[s:s + 2], I[s:s + 2], "--", color=lrs_col, lw=1.4, alpha=alpha)
        ax.plot(V[r:r + 2], I[r:r + 2], "--", color=hrs_col, lw=1.4, alpha=alpha)


def fig_iv_loop():
    L = D.loops(); l = L[0]; st = D.loop_stats()
    V, I = l["V"], l["I"] * 1e3
    s, r = l["i_set"], l["i_res"]
    f, ax = subplots("half")
    # load line of RS through the set jump (drive voltage of the point after the jump)
    for k in (s, r):
        Vd = 0.5 * (l["Vd"][k] + l["Vd"][k + 1])
        xx = np.linspace(-0.1, 3.4, 10)
        ax.plot(xx, (Vd - xx) / D.RS * 1e3, ":", color=LINE, lw=1.6, zorder=0)
    _loop(ax, l)
    # sweep-direction arrows on the HRS branch
    for xa in (1.2, 2.2):
        ia = np.argmin(np.abs(V[:s] - xa))
        arrow(ax, (V[ia] - 0.12, I[ia] - 0.002), (V[ia] + 0.05, I[ia] + 0.002), color=COLD, ms=20, lw=0.1)
    # set jump arrow (along load line), reset jump arrow
    mid = lambda k, a: (V[k] + a * (V[k + 1] - V[k]), I[k] + a * (I[k + 1] - I[k]))
    arrow(ax, mid(s, 0.40), mid(s, 0.58), color=HOT, ms=18)
    arrow(ax, mid(r, 0.45), mid(r, 0.62), color=COLD, ms=18)
    # LRS up and down (the current changes at nearly constant bias); both clear of the dashed jump line
    arrow(ax, (0.12, 1.46), (0.12, 1.68), color=HOT)
    arrow(ax, (0.41, 1.14), (0.41, 0.92), color=HOT)
    # labelled set / reset points
    ax.plot(V[s], I[s], "o", ms=10, color=HOT, mec="white", mew=1.5, zorder=5)
    ax.plot(V[r], I[r], "o", ms=10, color=COLD, mec="white", mew=1.5, zorder=5)
    ax.annotate(r"set, $V_\mathrm{set}$", (V[s], I[s]), xytext=(V[s] - 0.05, I[s] + 0.42), ha="center",
                color=HOT, fontsize=13, arrowprops=dict(arrowstyle="-", color=HOT, lw=1.0))
    # [round 2] the reset label sits beside its dot, so the corner under it is free for the HRS label
    ax.text(V[r] + 0.13, I[r] + 0.045, r"reset, $V_\mathrm{reset}$", ha="left", va="bottom", color=COLD, fontsize=13)
    ax.text(0.55, 1.75, "low resistance state", color=HOT, fontsize=13)
    # [round 2] the value box is gone (the two cards of the slide and its source line carry the means);
    # the HRS label is one line directly above its branch; "loop 1 of 4" is named in the freed corner
    ax.text(0.02, 0.058, "high resistance state", color=COLD, fontsize=13, ha="left", va="bottom")
    # the dot is the set point of THIS loop (2.90 V); the cards give the four-loop mean (2.79 V)
    ax.text(3.36, 1.95, f"loop 1 of 4:\nset at {V[s]:.2f} V", ha="right", va="top", fontsize=13, color=SLATE, linespacing=1.3)
    xl = 1.88; Vdl = 0.5 * (l["Vd"][s] + l["Vd"][s + 1])
    ax.text(xl, (Vdl - xl) / D.RS * 1e3 + 0.07, rf"load line, $R_\mathrm{{S}}$ = {D.RS/1e3:.2f} kΩ", color=SLATE,
            fontsize=13, rotation=np.degrees(np.arctan2(-1 / D.RS * 1e3, 1)), rotation_mode="anchor",
            transform_rotates_text=True, ha="center", va="bottom")
    ax.set_xlim(-0.05, 3.4); ax.set_ylim(-0.05, 2.0)
    ax.yaxis.set_major_locator(MultipleLocator(0.5)); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}"))
    ax.set_xlabel(VB); ax.set_ylabel(CUR)
    save(f, "iv_loop_r5c5")

    # ---- wide: drive vs bias | four loops
    f, (a1, a2) = subplots("wide", 1, 2, gridspec_kw=dict(wspace=0.28))
    _loop(a1, l, hrs_col=LINE, lrs_col=LINE, x="Vd", lw=2.4)
    _loop(a1, l)
    # the bias label carries the relation, so nothing floats over the dashed jump lines
    a1.text(0.45, 1.36, "against the bias\non the device,\n" + r"$V_\mathrm{bias} = V_\mathrm{drive} - I R_\mathrm{S}$",
            color=HOT, fontsize=13, ha="left", va="bottom", linespacing=1.3)
    # the drive label sits in the empty corner under the grey line, inside the axes
    a1.text(3.27, 0.42, "against the\ndrive voltage,\n" + r"$V_\mathrm{drive}$", color=SLATE, fontsize=13, ha="left",
            va="bottom", linespacing=1.3)
    Vq = 3.72; Iq = np.interp(Vq, l["Vd"][s + 1:np.argmax(l["Vd"]) + 1], I[s + 1:np.argmax(l["Vd"]) + 1])
    arrow(a1, (Vq, 0.92), (Vq, Iq - 0.06), color=SLATE, lw=1.4, ms=13)
    a1.set_xlim(-0.05, 4.62); a1.set_ylim(-0.05, 2.0)
    a1.set_xticks([0, 1, 2, 3, 4])
    a1.set_xlabel("Voltage, " + r"$V$ (V)"); a1.set_ylabel(CUR)
    cols = (INK, AMBER, SKY, PURPLE)
    for n, (lp, c) in enumerate(zip(L, cols)):
        _loop(a2, lp, hrs_col=c, lrs_col=c, lw=1.8)
        a2.plot(lp["V_set"], lp["I_set"] * 1e3, "o", color=c, ms=8, mec="white", mew=1.2, zorder=5)
        a2.plot(lp["V_reset"], lp["I_reset"] * 1e3, "s", color=c, ms=8, mec="white", mew=1.2, zorder=5)
    hs = [Line2D([], [], color=c, lw=2.2, label=f"loop {n+1}" + (" (to 4 V)" if n == 0 else " (to 3.5 V)"))
          for n, c in enumerate(cols)]
    # the markers are explained in the legend: no leaders across the dashed jump lines
    hs += [Line2D([], [], color=SLATE, lw=0, marker="o", ms=8, mec="white", mew=1.2, label=r"set point, $V_\mathrm{set}$"),
           Line2D([], [], color=SLATE, lw=0, marker="s", ms=8, mec="white", mew=1.2,
                  label=r"reset point, $V_\mathrm{reset}$")]
    a2.legend(handles=hs, loc="upper right", handlelength=1.6, borderaxespad=0.2, labelspacing=0.45)
    a2.set_xlim(-0.05, 3.6); a2.set_ylim(-0.05, 2.0)
    for a in (a1, a2):
        a.yaxis.set_major_locator(MultipleLocator(0.5)); a.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}"))
    a2.set_xlabel(VB); a2.set_ylabel(CUR)
    save(f, "iv_loop_r5c5_wide")
    src = "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt, task_2_switch_sweep_r5c5_3cyc.txt"
    q = ["V_bias: bias voltage on the device (V)", "V_drive: drive voltage of the myDAQ output AO0 (V)",
         "I: current through the device (mA)", "R_S: series resistor (kOhm)"]
    nums = {"V_set": f"{st['Vset']:.2f} +- {st['dVset']:.2f} V", "V_reset": f"{st['Vreset']:.2f} +- {st['dVreset']:.2f} V",
            "V_set loop 1": f"{l['V_set']:.2f} V", "V_reset loop 1": f"{l['V_reset']:.2f} V",
            "I before set": f"{st['Iset']*1e3:.2f} mA", "I before reset": f"{st['Ireset']*1e3:.2f} mA",
            "R_S": "2.170 +- 0.005 kOhm", "LRS bias": f"{V[s+1:r+1].min():.2f}-{V[s+1:r+1].max():.2f} V"}
    entry("iv_loop_r5c5.png", "half", "First switching loop of R5C5: HRS branch, set jump along the load line, "
          "LRS branch at almost constant bias, reset jump back to the HRS.", q, nums, src)
    entry("iv_loop_r5c5_wide.png", "wide", "Left: the first loop against drive and against bias voltage (voltage division "
          "by R_S, V_bias = V_drive - I R_S written in the label); right: all four loops overlaid with their set (circle) "
          "and reset (square) points, explained in the legend.", q, nums, src)


# ===================================================================== 2. five devices
def fig_five_devices():
    devs = D.devices()
    greys = {"R3C2": "#7B8696", "R1C3": "#8D99AA", "R1C2": "#A3ADBB", "R1C1": SLATE}
    f, ax = subplots("half")
    ends = []
    for d in devs:
        V, I = d["V"], d["I"] * 1e3
        if d["lab"] == "R5C5":
            # same colour code as the loop figure: HRS branch Cold, set jump and LRS Hot
            s = len(V) - 2
            ax.plot(V[:s + 1], np.abs(I[:s + 1]), "-", color=COLD, lw=2.6, zorder=4)
            ax.plot(V[s:s + 2], np.abs(I[s:s + 2]), "--", color=HOT, lw=1.6, zorder=4)
            ax.plot(V[s], I[s], "o", ms=10, color=HOT, mec="white", mew=1.5, zorder=5)
            ax.plot(V[s + 1], I[s + 1], "o", ms=8, color=HOT, mec="white", mew=1.2, zorder=5)
            ax.text(V[s] + 0.14, I[s] * 1.02, f"R5C5 ({d['R_low']/1e3:.1f} ± {d['dR_low']/1e3:.1f} kΩ):\nsets at {V[s]:.1f} V in loop 1", color=HOT,
                    fontsize=13, fontweight="semibold", va="bottom", ha="left", linespacing=1.25)
            ax.text(V[s + 1] + 0.15, I[s + 1] * 1.45, "low resistance state", color=HOT, fontsize=13, va="bottom")
            ax.text(0.30, 0.098, "high resistance state", color=COLD, fontsize=13, va="bottom")
        else:
            ax.plot(V, np.abs(I), "-", color=greys[d["lab"]], lw=2.0)
            ends.append(I[-1])
    others = [d for d in devs if d["lab"] != "R5C5"]
    names = ", ".join(sorted(d["lab"] for d in others))
    Rlo, Rhi = min(d["R_low"] for d in others) / 1e3, max(d["R_low"] for d in others) / 1e3
    # one readable label for the four curves that lie on top of each other
    ax.annotate(f"{names}\n({Rlo:.0f}–{Rhi:.0f} kΩ): no switching up to 4 V", (3.45, 0.0365), xytext=(4.55, 0.0019),
                fontsize=13, color=SLATE, ha="right", va="bottom", linespacing=1.4,
                arrowprops=dict(arrowstyle="-", color=SLATE, lw=1.0, relpos=(0.76, 1.0), shrinkB=3))
    ax.set_xlabel(VB); ax.set_ylabel(r"Current, $I$ (mA, log scale)")
    ax.set_yscale("log"); ax.set_ylim(1e-3, 4); ktick(ax)
    ax.set_xlim(0.0, 4.6)
    save(f, "iv_five_devices")
    src = "own data: task_2_measurement/task_2_switch_sweep_{r1c1,r1c2,r1c3,r3c2,r5c5}.txt"
    nums = {f"R {d['lab']} (low V)": f"{d['R_low']/1e3:.1f} +- {d['dR_low']/1e3:.1f} kOhm" for d in devs}
    nums.update({"V_set first loop R5C5": f"{devs[-1]['V'][-2]:.2f} V", "max drive": "4 V"})
    entry("iv_five_devices.png", "half", "Up-sweeps of the five devices on a log current axis: four (83-91 kOhm, grey, one "
          "common label) stay smooth up to 4 V; R5C5 (52 kOhm, HRS branch in Cold) jumps to the LRS (Hot) at its set.",
          ["V_bias: bias voltage on the device (V)", "I: current (mA)"], nums, src)


# ===================================================================== 3. V_set, V_reset per loop
def fig_vset_vreset():
    st = D.loop_stats()
    n = np.arange(1, 5)
    f, (a1, a2) = subplots("half", 2, 1, sharex=True, gridspec_kw=dict(hspace=0.12, height_ratios=[1, 1]))
    for ax, v, m, s, col, name, lo, hi in ((a1, st["vs"], st["Vset"], st["dVset"], HOT, r"$V_\mathrm{set}$", 2.5, 3.05),
                                           (a2, st["vr"], st["Vreset"], st["dVreset"], COLD, r"$V_\mathrm{reset}$", 0.2, 0.36)):
        ax.axhspan(m - s, m + s, color=col, alpha=0.13, lw=0)
        ax.axhline(m, color=col, lw=1.4, ls="--")
        ax.plot(n, v, "o", ms=11, color=col, mec="white", mew=1.5, zorder=5)
        ax.set_ylim(lo, hi)
        ax.text(1.8, m + s + (0.012 if ax is a1 else 0.004), f"{name} = {fmt(m, s, 2)} V  (mean ± s.d.)", color=col,
                fontsize=13, va="bottom", ha="left")
        ax.set_ylabel(("Set voltage,\n" if ax is a1 else "Reset voltage,\n") + name + " (V)", linespacing=1.15)
        grid(ax, "y")
    a1.plot(n, st["vs"], "-", color=HOT, lw=1.0, alpha=0.6)
    # [round 2] "falls", not "drifts": four values cannot separate a drift from scatter (rank test p = 2/24 = 0.08)
    a1.text(2.5, 2.53, f"falls: {st['vs'][0]:.2f} → {st['vs'][-1]:.2f} V ($p$ = 0.08)", fontsize=13, color=INK,
            ha="center", va="bottom")
    a2.set_xticks(n); a2.set_xticklabels([f"loop {k}" for k in n])
    a2.set_xlim(0.6, 4.4)
    a2.set_xlabel("Switching loop of device R5C5")
    f.align_ylabels([a1, a2])
    save(f, "vset_vreset_loops")
    # [finishing pass] wording of _settled.md row 15 ("falls", four values cannot separate drift from scatter); the
    # per-loop values with three decimals, so that the rounding of the third loop is visible (2.775 V: 2.77 or 2.78)
    entry("vset_vreset_loops.png", "half", "Set and reset voltage of the four loops of R5C5 with mean and s.d. band: "
          "V_set falls monotonically from 2.90 to 2.67 V (8 %; rank test p = 0.08: four values cannot separate a drift "
          "from scatter), V_reset is 0.30 V in three loops and 0.25 V in one.",
          ["V_set: bias voltage on the device just before the set jump (V)",
           "V_reset: bias voltage on the device just before the reset jump (V)"],
          {"V_set": f"{st['Vset']:.2f} +- {st['dVset']:.2f} V", "V_reset": f"{st['Vreset']:.2f} +- {st['dVreset']:.2f} V",
           "V_set per loop": ", ".join(f"{v:.3f}" for v in st["vs"]) + " V (_settled.md row 15 rounds them to 2.90, 2.80, 2.78, 2.67 V)",
           "V_reset per loop": ", ".join(f"{v:.2f}" for v in st["vr"]) + " V"},
          "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt, task_2_switch_sweep_r5c5_3cyc.txt")


# ===================================================================== 4. R(T)
def _rt_axes(ax, zoom=False):
    r = D.rt(); dc = D.dc_checks()
    T, R = r["T"], r["R"]
    for m, col, mk in ((r["heat"], HOT, "o"), (r["cool"], COLD, "s")):
        ax.plot(T[m], R[m], mk, color=col, ms=4.5 if not zoom else 5.5, mfc="none", mew=1.1, alpha=0.85)
    th, tc = r["heating"]["Tmid"], r["cooling"]["Tmid"]
    return r, dc, th, tc


T_BULK = 340.0 - 273.15        # bulk transition, 340 K (Pouget 2021); the lab manual rounds to 68 C


def fig_rt():
    for size in ("half", "wide"):
        if size == "half":
            # [finishing pass] drawn for its slot on slide 12 (figure_text with a takeaway card: 6.6 x 4.1 in), so that
            # the plot fills the box (the 6.2 x 4.6 in canvas left white margins beside it)
            f, ax = plt.subplots(figsize=(6.85, 4.25)); axs = [ax]
        else:
            f, axs = subplots("wide", 1, 2, gridspec_kw=dict(wspace=0.36, width_ratios=[1.35, 1]))
        ax = axs[0]
        r, dc, th, tc = _rt_axes(ax)
        ax.set_yscale("log")
        ax.axvline(T_BULK, color=GREEN, ls="--", lw=1.6)
        ax.text(T_BULK - 0.5, 1.9e5, "bulk VO$_\\mathrm{2}$\n340 K ≈ 67 °C", ha="right", va="top", fontsize=13,
                color=GREEN, linespacing=1.2)
        ax.axhline(1e3, color=SLATE, ls=":", lw=1.2)
        for Tm, col in ((th, HOT), (tc, COLD)):
            ax.plot([Tm], [1e3], "o", color=col, ms=9, mec="white", mew=1.5, zorder=6)
        ax.annotate(f"cooling: {tc:.0f} ± 1 °C", (tc, 1e3), xytext=(56.3, 2.3e3), color=COLD, fontsize=13,
                    fontweight="semibold", ha="right", va="center", arrowprops=dict(arrowstyle="-", color=COLD, lw=1.0))
        # the leader of the heating label runs through the gap of the cooling points (0.14-0.56 kOhm at 58.5 C)
        ax.annotate(f"heating: {th:.0f} ± 1 °C", (th, 1e3), xytext=(57.3, 2.65e2), color=HOT, fontsize=13,
                    fontweight="semibold", ha="right", va="center",
                    arrowprops=dict(arrowstyle="-", color=HOT, lw=1.0, relpos=(1.0, 0.5), shrinkA=3))
        # direction arrows
        arrow(ax, (36, 2.6e4), (44, 2.0e4), color=HOT)
        ax.text(40, 1.55e4, "heating", color=HOT, fontsize=13, ha="center", va="top")
        arrow(ax, (50, 6.6e4), (42, 8.2e4), color=COLD)
        ax.text(46, 9.3e4, "cooling", color=COLD, fontsize=13, ha="center", va="bottom")
        # DC checks at room temperature, before and after the thermal cycle
        ax.plot([24.4], [dc[0][0]], "D", color=INK, ms=9, zorder=6)
        ax.plot([26.0], [dc[1][0]], "D", color=INK, ms=9, mfc="white", mew=1.6, zorder=6)
        ax.annotate("DC check\nbefore", (24.4, dc[0][0]), xytext=(22.9, 2.7e4), fontsize=13, color=INK, ha="left",
                    va="top", linespacing=1.2, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, relpos=(0.2, 1.0)))
        ax.annotate("after", (26.0, dc[1][0]), xytext=(28.6, 1.5e5), fontsize=13, color=INK, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
        # three orders of magnitude: double arrow between the room-temperature value and the metallic plateau
        Rins, Rmet = r["heating"]["Rq"][25], r["heating"]["Rmet"]      # label rounded to 5 Ohm: the report quotes 60 Ohm
        xa = 33.0
        ax.annotate("", xy=(xa, Rmet), xytext=(xa, Rins),
                    arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0),
                    zorder=7)
        ax.plot([xa - 0.8, 63.5], [Rmet, Rmet], ":", color=SLATE, lw=1.0)
        ax.plot([25.2, xa + 0.8], [Rins, Rins], ":", color=SLATE, lw=1.0, zorder=7)
        ax.text(xa + 0.9, 1.12e2, f"≈ 10$^\\mathrm{{3}}$: {Rins/1e3:.0f} kΩ → {5 * round(Rmet / 5):.0f} Ω", ha="left", va="center",
                fontsize=13, color=INK)
        ax.set_xlim(22, 70.5); ax.set_ylim(30, 2.5e5)
        ax.set_xlabel(r"Temperature of the stage, $T$ (°C)")
        ax.yaxis.set_major_locator(LogLocator(10))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: {1e2: "100 Ω", 1e3: "1 kΩ", 1e4: "10 kΩ", 1e5: "100 kΩ",
                                                                  10: "10 Ω"}.get(v, "")))
        ax.set_ylabel(r"Resistance of R5C5, $R$")
        if size == "wide":
            a2 = axs[1]
            T, R = r["T"], r["R"]
            for m, col, mk in ((r["heat"], HOT, "o"), (r["cool"], COLD, "s")):
                mm = m & (T > 53) & (T < 65)
                a2.plot(T[mm], R[mm], mk, color=col, ms=6, mfc="none", mew=1.2)
            a2.set_yscale("log")
            a2.axhline(1e3, color=SLATE, ls=":", lw=1.2)
            ytop = 7e4
            for Tm, col in ((th, HOT), (tc, COLD)):
                a2.plot([Tm, Tm], [30, ytop], color=col, ls="--", lw=1.3)        # stops under the label
                a2.plot([Tm], [1e3], "o", color=col, ms=9, mec="white", mew=1.5, zorder=6)
            a2.annotate("", xy=(th, ytop), xytext=(tc, ytop),
                        arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.5, mutation_scale=13, shrinkA=0, shrinkB=0))
            a2.text((th + tc) / 2, 1.0e5, f"hysteresis {th-tc:.1f} K", ha="center", va="bottom", fontsize=13)
            a2.text(th + 0.4, 3e3, f"heating\n{th:.0f} ± 1 °C", color=HOT, fontsize=13, ha="left", fontweight="semibold")
            a2.text(55.6, 2.5e2, f"cooling\n{tc:.0f} ± 1 °C", color=COLD, fontsize=13, ha="center", fontweight="semibold")
            a2.set_xlim(53, 65); a2.set_ylim(30, 2.5e5)
            a2.yaxis.set_major_locator(LogLocator(10))
            a2.yaxis.set_major_formatter(ax.yaxis.get_major_formatter())
            a2.set_xlabel(r"Temperature of the stage, $T$ (°C)")
            a2.set_ylabel(r"$R$, zoom on the transition")
        save(f, "rt_r5c5" + ("_wide" if size == "wide" else ""))
    r = D.rt(); dc = D.dc_checks()
    nums = {"T_IMT heating (R = 1 kOhm)": f"{r['heating']['Tmid']:.0f} +- 1 C (report: 60.7 C, +-1 C)",
            "T_IMT cooling (R = 1 kOhm)": f"{r['cooling']['Tmid']:.0f} +- 1 C (report: 58.1 C, +-1 C)",
            "hysteresis": f"{r['heating']['Tmid']-r['cooling']['Tmid']:.1f} +- 0.4 K (a temperature difference: kelvin; +- from chapter X2, "
                          "common offsets cancel; 3.4 K between the steepest slopes)",
            "R(25 C) heating": f"{r['heating']['Rq'][25]/1e3:.0f} kOhm", "R metallic": f"{r['heating']['Rmet']:.0f} Ohm",
            "ratio": f"{r['heating']['Rq'][25]/r['heating']['Rmet']:.0f} (about 10^3)",
            "absolute temperature scale": "+- 2 K more than the +- 1 C reproducibility (thermometer chain, chapter X2; "
                                          "_settled.md row 12)",
            "DC check before": f"{dc[0][0]/1e3:.1f} +- {dc[0][1]/1e3:.1f} kOhm",
            "DC check after": f"{dc[1][0]/1e3:.1f} +- {dc[1][1]/1e3:.1f} kOhm", "bulk VO2": "340 K = 66.9 C (Pouget 2021, review; the lab manual rounds to 68 C)"}
    src = ("own data: task_3_measurement/task_3_r5c5_RT.txt, task3_r5c5_lowV.txt, task3_r5c5_lowV_after.txt "
           "(temperatures of the two DC checks, 24.4 and 26.0 C, as in make_figures.py)")
    q = ["T: temperature of the Peltier stage, PT-1000 beside the chip (C)", "R: resistance of device R5C5 (Ohm)"]
    entry("rt_r5c5.png", "half (custom canvas 6.85 x 4.25 in: the slot of slide 12)",
          "R(T) of R5C5: three orders of magnitude drop at 61/58 C, about 6 K below bulk VO2 (340 K), "
          "with the DC checks before and after the cycle.", q, nums, src)
    entry("rt_r5c5_wide.png", "wide", "Left: full R(T) loop; right: zoom on the transition (53-65 C) showing the 2.7 K "
          "hysteresis between the two 1 kOhm crossings.",
          q, nums, src)


# ===================================================================== 5. Arrhenius
def fig_arrhenius():
    r = D.rt(); A = D.arrhenius()
    kB = 8.617333e-5
    f, ax = subplots("half")
    T, R = r["T"], r["R"]
    for lab, m, col, mk, dy in (("heating", r["heat"], HOT, "o", -0.0), ("cooling", r["cool"], COLD, "s", 0.0)):
        a = A[lab]
        lo, hi = a["window"]
        sel = m & (T < 53)
        x = 1e3 / (T[sel] + 273.15)
        ax.plot(x, np.log(R[sel] / 1e3), mk, color=col, ms=4.5, mfc="none", mew=1.0, alpha=0.75)
        xx = np.linspace(1e3 / (hi + 273.15 + 2), 1e3 / (lo + 273.15 - 2), 20)
        ax.plot(xx, a["p"][0] * xx / 1e3 + a["p"][1] - np.log(1e3), color=GREEN, lw=2.2,
                ls="-" if lab == "heating" else "--", zorder=5)
    th, tc = A["heating"], A["cooling"]
    ax.text(3.075, 4.25, r"green lines: fits of $R \propto \exp(E_\mathrm{a} / k_\mathrm{B} T)$", color=GREEN, fontsize=13,
            ha="left", va="top")
    ax.text(3.075, 4.135, f"cooling, fit {tc['window'][0]}–{tc['window'][1]} °C:\n"
            rf"$E_\mathrm{{a}}$ = {fmt(tc['Ea'], tc['dEa'], 2)} eV", color=COLD, fontsize=13, ha="left", va="top",
            linespacing=1.4)
    ax.text(3.352, 3.10, f"heating, fit {th['window'][0]}–{th['window'][1]} °C:\n"
            rf"$E_\mathrm{{a}}$ = {fmt(th['Ea'], th['dEa'], 2)} eV", color=HOT, fontsize=13, ha="right", va="bottom",
            linespacing=1.4)
    ax.set_xlabel(r"Inverse temperature, 1/$T$ (10$^\mathrm{-3}$ K$^\mathrm{-1}$)")   # [round 2] was "1000 / T (1/K)"
    ax.set_ylabel(r"Log resistance, ln($R$ / 1 kΩ)")
    sec = ax.secondary_xaxis("top", functions=(lambda x: 1e3 / np.maximum(x, 1e-6) - 273.15,
                                               lambda t: 1e3 / (t + 273.15)))
    sec.set_xticks([25, 30, 35, 40, 45, 50])
    sec.set_xlabel(r"$T$ (°C)", fontsize=13, color=SLATE)
    sec.tick_params(labelsize=13)
    ax.set_xlim(1e3 / (53.5 + 273.15), 1e3 / (24 + 273.15)); ax.set_ylim(3.05, 4.3)
    grid(ax)
    save(f, "rt_arrhenius")
    entry("rt_arrhenius.png", "half", "Arrhenius plot of the insulating branch of R5C5 (ln R against 1000/T) with linear "
          "fits (green lines) giving activation energies of about 0.25 eV on heating and cooling.",
          ["T: stage temperature (K on the bottom axis, C on the top axis)", "R: resistance of R5C5",
           "E_a: activation energy in R = R0 exp(E_a / k_B T) (eV)"],
          {"E_a heating": f"{th['Ea']:.2f} +- {th['dEa']:.2f} eV (fit {th['window'][0]}-{th['window'][1]} C)",
           "E_a cooling": f"{tc['Ea']:.2f} +- {tc['dEa']:.2f} eV (fit {tc['window'][0]}-{tc['window'][1]} C)",
           "uncertainty": "largest change over five fit windows (fit error alone 0.001-0.003 eV)",
           "note": "NEW number, not in the lab report"},
          "own data: task_3_measurement/task_3_r5c5_RT.txt")


# ===================================================================== 6. probe test
def fig_probe():
    p = D.probe()
    t, v2, v1 = p["t"] * 1e3, p["v2"], p["v1"]
    f, ax = subplots("half")
    m = (t > -60) & (t < 560)
    ax.plot(t[m], v2[m], "-o", color=GREEN, ms=5, lw=2.2)
    ax.plot(t[m], v1[m], "--s", color=INK, ms=5, lw=1.8, mfc="white")
    ax.annotate("reference (CH2)", (163, 1.3), xytext=(240, 1.55), color=GREEN, fontsize=13, va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=1.0))
    ax.annotate("through both needles (CH1)", (178, 1.05), xytext=(240, 1.2), color=INK, fontsize=13,
                va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1.0))
    # delay on the rising edge of the short pulse
    big = t > 100
    lvl = 1.0
    t2 = D.edge_time(t[big], v2[big], lvl); t1 = D.edge_time(t[big], v1[big], lvl)
    ax.plot([t2, t1], [lvl, lvl], "-", color=INK, lw=3, solid_capstyle="butt", zorder=6)
    ax.annotate(f"CH1 arrives\n{p['delay']:.0f} ns later", ((t1 + t2) / 2, lvl), xytext=(95, 1.35), color=INK,
                fontsize=13, ha="right", va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1.0))
    ax.text(550, 0.31, "throughput of the two needles,\n" r"$\eta = V_\mathrm{CH1} / V_\mathrm{CH2}$"
            f" = {p['eta']:.2f} ± 0.01", fontsize=13, color=INK, va="bottom", ha="right", linespacing=1.35)
    ax.set_xlim(-40, 560)
    ax.set_xlabel(r"Time, $t$ (ns)"); ax.set_ylabel(r"Voltage at the scope input, $V$ (V)")
    grid(ax, "y")
    save(f, "pulse_probe_test")
    entry("pulse_probe_test.png", "half", "Probe loss test: both needles on one pad, the transmitted pulse is a 7 ns delayed "
          "copy of the reference with 0.98 throughput.",
          ["t: time (ns)", "V: voltage at the 50 Ohm scope input (V)", "eta: probe throughput V_CH1/V_CH2"],
          {"eta": f"{p['eta']:.2f} +- 0.01 (statistical +- {p['deta_stat']:.3f})", "delay": f"{p['delay']:.0f} ns",
           "loss": f"{-20*np.log10(p['eta']):.2f} dB"},
          "own data: task_4_measurement/task4_same_pad.txt")


# ===================================================================== 7. SMD resistance, pulsed
def fig_smd():
    s = D.smd_pulsed(); t1 = D.task1()
    f, ax = subplots("half")
    Rdc = t1["R_dc"] / 1e3
    for key, col, mk, ms in (("4V", "#9AA5B4", "o", 4.5), ("80mV", INK, "s", 4.5)):
        d = s[key]
        ax.plot(d["t"], d["Rp"] / 1e3, mk, color=col, ms=ms, mfc="none" if key == "4V" else col, mew=1.0,
                alpha=0.9 if key == "80mV" else 0.8, zorder=3 if key == "80mV" else 2)
    ax.axhline(Rdc, color=GREEN, lw=2.2, zorder=4)
    ax.text(2.08, Rdc + 0.25, f"DC value\n{Rdc:.2f} ± 0.01 kΩ", color=GREEN, fontsize=13, ha="left", va="bottom")
    # [round 2] the error estimate of the pulsed mean: the report's sigma_R formula gives b["dR"] (0.06 kOhm); chapter X2
    # (checked) adds the gain of scope channel 1 on two vertical ranges (1.5 % each, data sheet) and the terminators
    DR_BUDGET = 0.09                                           # kOhm, X2 Table "Budget of the pulsed SMD resistance"
    assert DR_BUDGET > s["80mV"]["dR"] / 1e3
    a, b = s["4V"], s["80mV"]
    n_out = int(((a["Rp"] / 1e3 < 0) | (a["Rp"] / 1e3 > 12)).sum())
    wb = dict(boxstyle="square,pad=0.12", fc="white", ec="none")            # the grid lines stop behind the labels
    ax.text(0.25, 11.95, f"scope range 4 V: points scatter by ±{a['halfwidth']*100:.0f} %", color=SLATE, fontsize=13,
            ha="left", va="top", fontweight="semibold", bbox=wb, zorder=6)
    ax.text(0.25, 9.88, f"scope range 80 mV: points scatter by ±{b['halfwidth']*100:.0f} %\n"
            rf"mean $R$ = {b['R']/1e3:.2f} ± {DR_BUDGET:.2f} kΩ (error estimate)", color=INK, fontsize=13, ha="left",
            va="top", fontweight="semibold", linespacing=1.3, bbox=wb, zorder=6)
    ax.text(0.25, 0.12, f"scatter: half the 16–84 % spread of single points\n({n_out} grey points off scale)",
            fontsize=13, color=SLATE, va="bottom", linespacing=1.2, bbox=wb, zorder=6)
    ax.set_xlim(0.2, 2.7); ax.set_ylim(0, 12)
    ax.set_xticks([0.5, 1.0, 1.5, 2.0])
    ax.set_xlabel(r"Time on the readout level, $t$ (µs)"); ax.set_ylabel(r"Resistance from the pulse, $R$ (kΩ)")
    grid(ax, "y")
    save(f, "pulse_smd_resistance")
    entry("pulse_smd_resistance.png", "half", "Point-by-point resistance of the 4.7 kOhm SMD reference from the pulsed "
          "method: scope range 4 V scatters by +-40 %, 80 mV by +-2 %, close to the DC value.",
          ["t: time on the readout level of the pulse sequence (us)",
           "R: resistance from R = 2 Z0 (eta V_in / V_trans - 1) (kOhm)"],
          {"R DC": f"{Rdc:.2f} +- 0.01 kOhm (fit and R_S reading; +- 0.03 with the input gain-mismatch bound of chapter X2)",
           "R pulsed (80 mV)": f"{b['R']/1e3:.2f} +- {DR_BUDGET:.2f} kOhm (full budget of chapter X2, checked: range gain of "
                               f"CH1 63 Ohm, throughput 52 Ohm, terminators 30 Ohm; the report's formula alone gives "
                               f"+- {b['dR']/1e3:.2f} kOhm)",
           "R pulsed (4 V)": f"{a['R']/1e3:.1f} +- {a['dR']/1e3:.1f} kOhm",
           "scatter 4 V range": f"+-{a['halfwidth']*100:.0f} % (16-84 %: {a['p16']/1e3:.1f}-{a['p84']/1e3:.1f} kOhm)",
           "scatter 80 mV range": f"+-{b['halfwidth']*100:.1f} % (16-84 %: {b['p16']/1e3:.2f}-{b['p84']/1e3:.2f} kOhm)",
           "points outside plot (4 V)": str(n_out)},
          "own data: task_4_measurement/task_4_opposite_pad_pulse.txt, task4_opposite_pad_proper_setup.txt, "
          "task_1_measurement/task_1_sweep*.txt")


# ===================================================================== 8. R5C5 under the pulse
def fig_r5c5_pulse():
    v = D.r5c5_pulse()
    t, v1, ex = v["t"], v["v1"] * 1e3, v["expected"] * 1e3
    f, ax = subplots("half")
    m = (t > -0.15) & (t < 2.4)
    ax.plot(t[m], v1[m], "-", color=INK, lw=1.4)
    ax.plot(t[m], ex[m], "--", color=GREEN, lw=2.4)
    ax.axhline(0, color=SLATE, lw=0.8)
    ax.text(0.62, 14.6, "measured (black)", color=INK, fontsize=13, va="center")
    ax.text(0.62, 13.1, f"expected for constant {v['R']['pre']/1e3:.0f} kΩ (green)", color=GREEN, fontsize=13,
            va="center")
    ax.annotate(f"pulse on the device: ≈ {v['Vdev']['pulse']:.0f} V, {v['length_ns']:.0f} ns",
                (0.445, 8.75), xytext=(0.62, 8.6), fontsize=13, color=INK, va="bottom", linespacing=1.3,
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.0, relpos=(0.0, 0.25)))
    # the spikes after the two edges are shown whole and named (they are left out of the evaluation of R)
    k = int(np.argmin(v1))
    ax.annotate("spikes after the edges: not used for $R$", (t[k] + 0.02, v1[k] + 0.3), xytext=(0.62, -3.3),
                fontsize=13, color=SLATE, va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=1.0))
    ax.set_xlim(-0.15, 2.4); ax.set_ylim(-4.7, 15.6)
    ax.set_yticks([0, 5, 10, 15])
    ax.set_xlabel(r"Time, $t$ (µs)"); ax.set_ylabel(r"Transmitted voltage, $V_\mathrm{trans}$ (mV)")
    # [round 1] the inset with the report's "before / during / after" values is gone: the re-analysis (chapter G2b,
    # confirmed in the raw data by its checker) finds a fall of 12-20 % against the low-voltage resistance, so the
    # inset contradicted the backup slide. In its place: why the device sees twice the entered amplitude.
    ax.text(0.62, 7.9, "entered: 4.5 V. The generator is set for\na 50 Ω load, so a high resistance\nsees twice the entered value",
            fontsize=13, color=SLATE, va="top", ha="left", linespacing=1.3)
    keys = ["pre", "pulse", "readout"]
    R = [v["R"][k] / 1e3 for k in keys]; dR = [v["dR"][k] / 1e3 for k in keys]
    save(f, "pulse_r5c5_no_switch")
    entry("pulse_r5c5_no_switch.png", "half", "R5C5 under a 333 ns pulse with about 9 V across it: the transmitted signal "
          "stays close to the one expected for a constant 51 kOhm, so no switching (a fall of 12-20 % against the "
          "low-voltage resistance of the same hour is shown on the backup slide, chapter G2b and its checker); the "
          "spikes after the two edges are shown whole and marked as not used for R; a note says why the device sees "
          "twice the entered amplitude (generator amplitude refers to a 50 Ohm load).",
          ["t: time (us)", "V_trans: transmitted voltage at the 50 Ohm scope input (mV)"],
          {"R before (report, pre-pulse on the edge spike; not drawn)": f"{R[0]:.0f} +- {dR[0]:.0f} kOhm",
           "R during (report; not drawn)": f"{R[1]:.1f} +- {dR[1]:.1f} kOhm",
           "R after (report; not drawn)": f"{R[2]:.0f} +- {dR[2]:.0f} kOhm",
           "voltage on the device": f"{v['Vdev']['pulse']:.1f} V = 2 x entered x R/(R + 100 Ohm)",
           "pulse length": f"{v['length_ns']:.0f} ns (10 AWG samples)",
           # [finishing pass] a range, as _settled.md row 3 quotes it: 1.6 mW with the plain plateau resistance (this
           # script), 1.5 mW with the 54.5 kOhm of the re-analysis G2b (edge transient removed)
           "power on the device": f"1.5 to {v['Vdev']['pulse']**2/v['R']['pulse']*1e3:.1f} mW (one shot; 9.0 +- 0.1 V on the device, "
                                  "hard bounds 5.1 to 10.1 V from the measured channels)",
           "R during the pulse against longer low-voltage readings": "12 to 20 % lower (G2b and its checker; _settled.md row 4)"},
          "own data: task_4_measurement/task4_vo2_r5c5_pulse.txt")


# ===================================================================== 9. 2p2 set during the pulse
def fig_sup_set():
    s = D.sup_set()
    f, ax = subplots("half")
    a, b = s["4V"], s["5V"]
    ax.plot(a["tp"], a["R"] / 1e3, "-o", color=SLATE, ms=7, mfc="white", mew=1.6, lw=1.8)
    ax.plot(b["tp"], b["R"] / 1e3, "-s", color=HOT, ms=7, mew=1.4, lw=2.2)
    ax.text(a["tp"][-1] + 3, a["R"][-1] / 1e3, f"4 V entered\n(≈ {a['Vdev']:.0f} V on 2p2):\nno switch", color=SLATE,
            fontsize=13, va="center")
    ax.text(b["tp"][-1] + 3, 9.0, f"5 V entered\n(≈ {b['Vdev']:.0f} V on 2p2):\nset", color=HOT,
            fontsize=13, va="center")       # the grid line at 10 falls between two lines of the label
    k = int(np.argmax(-np.diff(b["R"])))
    # delay bracket
    y0 = 27.0
    ax.annotate("", xy=(b["tp"][k], y0), xytext=(b["tp"][0], y0),
                arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.5, mutation_scale=12, shrinkA=0, shrinkB=0))
    ax.text((b["tp"][0] + b["tp"][k]) / 2, y0 + 0.6, f"delay ≈ {b['tp'][k]-b['tp'][0]:.0f} ns", ha="center",
            va="bottom", fontsize=13)
    ax.annotate(f"{b['R'][k]/1e3:.0f} → {b['R'][k+1]/1e3:.0f} kΩ\nwithin one 10 ns sample",
                ((b["tp"][k] + b["tp"][k + 1]) / 2, (b["R"][k] + b["R"][k + 1]) / 2e3),
                xytext=(b["tp"][k] + 14, 17.5), fontsize=13, color=HOT, va="center",
                arrowprops=dict(arrowstyle="-|>", color=HOT, lw=1.2, mutation_scale=12))
    ax.text(0.0, 1.5, "supervisor's data: device 2p2, chip 4, 22 Oct 2026", fontsize=13, color=SLATE)
    ax.set_xlim(-5, 135); ax.set_ylim(0, 32)
    ax.set_xlabel(r"Time on the pulse plateau, $t$ (ns)"); ax.set_ylabel(r"Resistance of 2p2, $R$ (kΩ)")
    grid(ax, "y")
    save(f, "relax_2p2_set")
    entry("relax_2p2_set.png", "half", "Supervisor's device 2p2 during a 133 ns programming pulse: at 4 V no switch, at 5 V "
          "the resistance halves within one 10 ns sample after a 30 ns delay.",
          ["t: time on the pulse plateau (ns)", "R: resistance of device 2p2 (kOhm)"],
          {"delay": f"{b['tp'][k]-b['tp'][0]:.0f} ns", "drop": f"{b['R'][k]/1e3:.1f} -> {b['R'][k+1]/1e3:.1f} kOhm in 10 ns",
           "R at end of 5 V pulse": f"{b['R'][-1]/1e3:.1f} kOhm", "R at end of 4 V pulse": f"{a['R'][-1]/1e3:.1f} kOhm",
           "R before (readout)": f"{b['Rpre']/1e3:.0f} kOhm",
           "voltage on 2p2, 4 V entered": f"about {a['Vdev']:.0f} V (CH2 clipped {a['clip']*100:.1f} %)",
           "voltage on 2p2, 5 V entered": f"about {b['Vdev']:.0f} V"},
          "supervisor's data (device 2p2, 22 Oct 2026): teacher data/lab2/chip4_2p2_notswitching_20261022_11_49_46.txt, "
          "chip4_2p2_switchingToProcess_20261022_11_52_29.txt")


# ===================================================================== 10. 2p2 recovery
def _ramp(x):
    """Cold -> Hot through a light, non-muddy path (linear in sRGB via Sky/Amber)"""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("coldhot", [COLD, "#5B86C5", "#B8860B", HOT])(x)


def fig_sup_relax():
    sr = D.sup_relax()
    levels = [0.6, 0.9, 1.2, 1.5, 1.85, 2.0]
    for size in ("half", "wide"):
        if size == "half":
            f, ax = subplots("half"); axs = [ax]
        else:
            # [round 2] flatter canvas (11.8 x 4.0 in) for the slot of backup 23 (12.1 x 4.1 in above the takeaway)
            f, axs = plt.subplots(1, 2, figsize=(11.8, 4.0), gridspec_kw=dict(wspace=0.3, width_ratios=[1.25, 1]))
        ax = axs[0]
        ax.axvspan(-133, 0, color=MIST, lw=0)
        ax.text(-66, 62, "pulse", ha="center", fontsize=13, color=SLATE, rotation=90, va="center")
        for n, ro in enumerate(levels):
            c = sr["curves"][ro]
            col = _ramp(n / (len(levels) - 1))
            ax.plot(c["t"], c["R"] / 1e3, "-", color=col, lw=2.0)
        # the two labelled half-way points; the first label says what t50 is
        pos = {0.6: ((30, 50), dict(relpos=(0.0, 0.0))), 2.0: ((620, 8.0), {})}
        for ro in (0.6, 2.0):
            c = sr["curves"][ro]; col = _ramp(levels.index(ro) / (len(levels) - 1))
            ax.plot([c["t50"]], [c["R50"] / 1e3], "o", ms=10, color=col, mec=INK, mew=1.3, zorder=6)
            lab = rf"$t_\mathrm{{50}}$ = {c['t50']/1e3:.2f} µs"
            ax.annotate(lab, (c["t50"], c["R50"] / 1e3), xytext=pos[ro][0], color=col, fontsize=13,
                        fontweight="semibold", arrowprops=dict(arrowstyle="-", color=col, lw=1.0, **pos[ro][1]))
        ax.text(30, 64, "half-way back (in log $R$) after", color=INK, fontsize=13, ha="left", va="bottom")
        ax.set_yscale("log"); ax.set_ylim(5, 100)
        ax.set_yticks([5, 10, 20, 50, 100]); ktick(ax)
        ax.yaxis.set_minor_formatter(NullFormatter())
        ax.set_xlim(-160, 1900)
        ax.set_xlabel(r"Time after the end of the pulse, $t$ (ns)"); ax.set_ylabel(r"Resistance of 2p2, $R$ (kΩ)")
        # colour key with its heading on top
        ytop = 0.56
        ax.text(0.985, ytop, "readout (entered):", transform=ax.transAxes, fontsize=13, color=SLATE, ha="right",
                va="top", zorder=8, bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))
        for n, ro in enumerate(levels):
            ax.text(0.985, ytop - (n + 1) * 0.066, f"{ro:g} V" if ro != 2.0 else "2.0 V",
                    transform=ax.transAxes, color=_ramp(n / (len(levels) - 1)), fontsize=13, ha="right", va="top",
                    fontweight="semibold")
        ax.text(0.02, 0.03, "supervisor's data: device 2p2, 22 Oct 2026", transform=ax.transAxes, fontsize=13, color=SLATE)
        if size == "wide":
            a2 = axs[1]
            tb = sr["table"]
            m, s = sr["t50_low"], sr["dt50_low"]
            a2.fill_between([0.58, 0.97], (m - s) / 1e3, (m + s) / 1e3, color=COLD, alpha=0.15, lw=0)
            a2.plot([0.58, 0.97], [m / 1e3] * 2, "-", color=COLD, lw=1.2)
            a2.text(1.04, 0.0715, f"{sr['n_low']} shots ≤ 0.95 V:\n" rf"$t_\mathrm{{50}}$ = {m/1e3:.2f} ± {s/1e3:.2f} µs",
                    color=COLD, fontsize=13, va="center", linespacing=1.25)      # between the grid lines 0.05 and 0.1
            a2.plot(tb[:, 0], tb[:, 3] / 1e3, "o-", color=INK, ms=7, lw=1.8, label=r"$t_\mathrm{50}$")
            a2.plot(tb[:, 0], tb[:, 4] / 1e3, "s--", color=AMBER, ms=7, mfc="white", mew=1.5, lw=1.6, label=r"$t_\mathrm{90}$")
            a2.text(tb[-2, 0] + 0.05, tb[-2, 3] / 1e3 * 0.93, r"$t_\mathrm{50}$", color=INK, fontsize=13, ha="left", va="top")
            a2.text(tb[-1, 0] - 0.07, tb[-1, 4] / 1e3 * 1.07, r"$t_\mathrm{90}$", color="#B87A00", fontsize=13, ha="right",
                    va="bottom")
            a2.set_yscale("log"); a2.set_ylim(0.04, 3)
            a2.set_yticks([0.05, 0.1, 0.2, 0.5, 1, 2]); ktick(a2)
            a2.yaxis.set_minor_formatter(NullFormatter())
            a2.set_xlim(0.5, 2.1); a2.set_xticks([0.6, 1.0, 1.4, 1.8])
            a2.set_xlabel(r"Readout level after the pulse, $V_\mathrm{read}$ (V)")
            a2.set_ylabel(r"Recovery time, $t_\mathrm{50}$, $t_\mathrm{90}$ (µs)")
            a2.text(0.54, 2.75, r"$t_\mathrm{50}$, $t_\mathrm{90}$: 50 % and 90 % of" "\n" r"the way back (in log $R$)",
                    fontsize=13, color=SLATE, va="top", linespacing=1.3)
            grid(a2, "y")
        save(f, "relax_2p2_recovery" + ("_wide" if size == "wide" else ""))
    c6, c20 = sr["curves"][0.6], sr["curves"][2.0]
    nums = {"t50 (readout <= 0.95 V)": f"{sr['t50_low']/1e3:.2f} +- {sr['dt50_low']/1e3:.2f} us ({sr['n_low']} shots)",
            "t50 at 0.6 V": f"{c6['t50']/1e3:.2f} us", "t50 at 2.0 V": f"{c20['t50']/1e3:.2f} us",
            "t90 at 2.0 V": f"{c20['t90']/1e3:.2f} us", "R after recovery": f"{sr['Rend']/1e3:.0f} +- {sr['dRend']/1e3:.0f} kOhm"}
    src = "supervisor's data (device 2p2, 22 Oct 2026): teacher data/lab2/chip4_2p2_switching{ToProcess,bestdata}_*.txt"
    q = ["t: time after the end of the programming pulse (ns)", "R: resistance of device 2p2 (kOhm), 50 ns moving average",
         "readout level: amplitude of the after-pulse (V)", "t50, t90: time to recover 50 %, 90 % of log R (us)"]
    entry("relax_2p2_recovery.png", "half", "Recovery of 2p2 to the HRS after a 5 V pulse for readout levels 0.6-2.0 V: "
          "slower at higher readout, t50 (half-way back in log R, defined on the figure) from 0.12 to 1.05 us.",
          q, nums, src)
    entry("relax_2p2_recovery_wide.png", "wide", "Left: R(t) after the pulse for six readout levels; right: t50 and t90 "
          "against the readout level with the scatter of the low-level shots.", q, nums, src)


# ===================================================================== 11. load-line design
def fig_loadline():
    l = D.loops()[0]; st = D.loop_stats()
    V, I = l["V"], l["I"] * 1e3
    s, r = l["i_set"], l["i_res"]
    f, ax = subplots("half")
    V0 = 4.0
    x = np.array([0, V0])
    # three load lines for V0 = 4 V: too small (the one of the measurement), right, too large
    lines = ((D.RS, SLATE, ":", 1.8), (10e3, GREEN, "-", 2.8), (22e3, PURPLE, "--", 1.8))
    for Rs, col, ls, lw in lines:
        ax.plot(x, (V0 - x) / Rs * 1e3, ls, color=col, lw=lw, zorder=2)
    # measured branches
    ax.plot(V[:s + 1], I[:s + 1], "-", color=COLD, lw=2.6, zorder=3)
    ax.plot(V[s + 1:r + 1], I[s + 1:r + 1], "-", color=HOT, lw=2.6, zorder=3)
    stable = {}
    for Rs, col, ls, lw in lines:
        pts = D.loadline_points(V0, Rs)
        for key in ("hrs", "lrs"):
            if pts[key] is not None:
                stable[Rs] = key
                ax.plot(pts[key][0], pts[key][1] * 1e3, "o", ms=10, color=col, mec=INK, mew=1.3, zorder=6)
    assert stable == {D.RS: "lrs", 22e3: "hrs"}, stable        # 10 kOhm has no stable point
    ax.set_xlim(-0.05, 4.05); ax.set_ylim(-0.03, 2.0)
    f.canvas.draw()
    # short labels on the lines (where they are far apart); what each line does is said in the key
    for Rs, xl, txt, col in ((D.RS, 1.95, f"{D.RS/1e3:.2f} kΩ", SLATE), (10e3, 0.50, "10 kΩ", GREEN),
                             (22e3, 0.50, "22 kΩ", "#B5568C")):
        yl = (V0 - xl) / Rs * 1e3
        p1 = ax.transData.transform((xl, yl)); p2 = ax.transData.transform((xl + 1, (V0 - xl - 1) / Rs * 1e3))
        ang = np.degrees(np.arctan2(p2[1] - p1[1], p2[0] - p1[0]))
        ax.text(xl, yl + 0.022, txt, color=col, fontsize=13, rotation=ang, rotation_mode="anchor", ha="left",
                va="bottom", fontweight="semibold")
    # key, top right: longest line on top so that it clears the 2.17 kOhm line
    rows = ((rf"oscillation needs $R_\mathrm{{S}}$ > {st['RSmin']/1e3:.1f} kΩ; EMF 4 V:", INK, "normal"),
            (f"{D.RS/1e3:.2f} kΩ: stable point in the LRS", SLATE, "normal"),
            ("10 kΩ: no stable point, it oscillates", GREEN, "semibold"),
            ("arrows: its cycle (schematic)", INK, "normal"),
            ("22 kΩ: stable point in the HRS", "#B5568C", "normal"))
    for n, (txt, col, wt) in enumerate(rows):
        ax.text(3.99, 1.985 - n * 0.142, txt, ha="right", va="top", fontsize=13, color=col, fontweight=wt)
    # oscillation cycle for 10 kOhm (schematic): HRS -> set -> LRS -> reset -> HRS
    Vs, Is, Vr, Ir = st["Vset"], st["Iset"] * 1e3, st["Vreset"], st["Ireset"] * 1e3
    for (xx, yy, cc) in ((Vs, Is, HOT), (Vr, Ir, COLD)):
        ax.plot(xx, yy, "o", ms=10, color="white", mec=cc, mew=2.2, zorder=7)
    arrow(ax, (Vs - 0.07, Is + 0.045), (0.47, 1.25), color=HOT, lw=1.8, ls="--")
    ax.text(1.72, 0.74, "set", color=HOT, fontsize=13, fontweight="semibold", ha="left", va="bottom")
    arrow(ax, (0.43, 1.20), (0.43, Ir + 0.07), color=INK, lw=1.8)
    arrow(ax, (Vr - 0.07, Ir - 0.05), (Vr - 0.07, 0.05), color=COLD, lw=1.8, ls="--")
    ax.text(Vr + 0.10, 0.575, "reset", color=COLD, fontsize=13, fontweight="semibold", ha="left", va="center")
    arrow(ax, (0.62, 0.058), (1.22, 0.071), color=INK, lw=1.8)
    ax.text(0.36, 1.93, "LRS", color=HOT, fontsize=13, fontweight="semibold", va="top")
    ax.text(3.02, 0.155, "HRS", color=COLD, fontsize=13, fontweight="semibold", va="bottom")
    ax.set_xlim(-0.05, 4.05); ax.set_ylim(-0.03, 2.0)
    ax.yaxis.set_major_locator(MultipleLocator(0.5)); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}"))
    ax.set_xlabel(VB); ax.set_ylabel(CUR)
    save(f, "loadline_design")
    lo4, hi4 = (V0 - st["Vreset"]) / st["Ireset"], (V0 - st["Vset"]) / st["Iset"]
    nums = {"R_S minimum": f"{st['RSmin']/1e3:.1f} kOhm = (V_set - V_reset)/(I_reset - I_set)",
            "V0": "4 V", "window R_S = 10 kOhm": "{:.2f} V < V0 < {:.2f} V".format(*D.osc_window(10e3)),
            "window R_S = 4.7 kOhm": "{:.2f} V < V0 < {:.2f} V (so 4 V gives a stable LRS point; line not drawn)".format(
                *D.osc_window(4.7e3)),
            "window R_S = 22 kOhm": "{:.2f} V < V0 < {:.2f} V".format(*D.osc_window(22e3)),
            "R_S range without stable point at V0 = 4 V": f"{lo4/1e3:.1f} kOhm < R_S < {hi4/1e3:.0f} kOhm "
            "((V0 - V_reset)/I_reset and (V0 - V_set)/I_set; not in the lab report, not drawn)",
            # [finishing pass] _settled.md row 1: "100 kHz" is not our prediction
            "period (10 kOhm, 1 nF, 4 V)": f"the report's charging formula without the HRS leak gives {D.osc_period()*1e6:.0f} us "
                                           "(about 90 kHz); with the leak the model gives about 55 kHz, between 40 and "
                                           "70 kHz (54 kHz and 40 to 64 kHz for the manual's bench circuit; a model, "
                                           "nothing was measured)"}
    entry("loadline_design.png", "half", "Measured I(V_bias) branches of R5C5 with three load lines at V0 = 4 V: 2.17 kOhm "
          "(the series resistor of the measurement) gives a stable LRS point, 22 kOhm a stable HRS point, 10 kOhm none, "
          "so the circuit oscillates set -> reset -> set (arrows, schematic: set jump Hot, reset jump Cold). "
          "V0 is the EMF of the source: 2 x the amplitude entered in the program (50 Ohm load setting).",
          ["V_bias: bias voltage on the device (V)", "I: current (mA)", "R_S: series resistor (kOhm)",
           "V0: supply voltage of the oscillator (V)", "LRS / HRS: low / high resistance state"], nums,
          "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt (+ 3cyc file for the mean set/reset values)")
