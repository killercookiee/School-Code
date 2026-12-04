"""Requested figures (REQUESTS.json): time_scales_ladder, pulse_power_ladder.

    /Users/killercookie/neuro_venv/bin/python figs_requested_dynamics.py [time_scales_ladder] [pulse_power_ladder]

Every number of the lab is computed here from the raw data (read only); the literature numbers are typed from the
papers (page given at each constant) and the checked chapters B4 / B6.
"""
import hashlib
import sys

import numpy as np
from matplotlib.ticker import FixedLocator, NullFormatter, NullLocator

import data as D
from style import (INK, SLATE, LINE, MIST, HOT, COLD, subplots, save, grid, update_assets, plt)

SCRIPT = "Presentation/build/figures/figs_requested_dynamics.py"
ENTRIES = []

# ---------------------------------------------------------------- literature (opened in the papers)
# Schmid et al., ACS Nano 18, 21966 (2024), arXiv v1 (Research/papers/schmid2024picosecond.pdf)
SCH_TINC = (15e-12, 30e-12)   # p.8: "experimentally observed values of 15 ps < t_inc < 30 ps"; Fig. 3d (27 -> 15 ps)
SCH_PULSE = 20e-12            # p.1 abstract: 20 ps long, < 1.7 V set pulses
SCH_HRS = 600e-12             # p.7-8, Fig. 5c: HRS recovered within 600 ps (20 ps, 0.2 V probe pulse)
# Pollner et al., Adv. Electron. Mater. (2026) (Research/papers/pollner2026vo.pdf), p.8 and Fig. 5e-g;
# reset time = middle of the falling edge -> R > 10 kOhm; offsets read from Fig. 5 (B6 check)
POL_RESET = {0.31: 4.4e-9, 0.53: 9.6e-9, 0.59: 28.8e-9}   # readout offset (V): reset time (s)
POL_STUCK = 0.64                                           # ">> 100 ns" (stays ON)


def entry(file, size, shows, quantities, numbers, source, **kw):
    ENTRIES.append(dict(file=file, kind="data", size=size, shows=shows, quantities=quantities,
                        numbers=numbers, source=source, script=SCRIPT, **kw))


def _unique_shots(amplitude):
    """supervisor's 2p2 shots with the given entered pulse amplitude, identical copies removed (by content)"""
    seen, out = set(), []
    for f in D.supervisor_files():
        P, t, c2, c1 = D.read_pulse(f)
        if float(P["pulse_amplitude_V"]) != amplitude:
            continue
        with open(f, "rb") as fh:
            h = hashlib.md5(fh.read().split(b"oscilloscope data")[1]).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        out.append((f, P, t, c2, c1))
    return out


def set_shots():
    """the 15 different 5 V shots of 2p2: plateau time before the drop, samples to halve R, plain R before the drop"""
    rows = []
    for f, P, t, c2, c1 in _unique_shots(5.0):
        eta = float(P["analysis_throughput"])
        v2, v1, *_ = D.zeroed(t, c2, c1)
        flat = np.where(v2 > 0.97 * v2.max())[0]
        i0 = flat[0]
        R = D.R_of(v2, v1, eta)
        seg = np.arange(i0, flat[-1] + 1)
        k = seg[int(np.argmax(-np.diff(R[seg])))]            # last point before the largest step
        Rpre = R[i0:k + 1].mean()
        j = k + 1
        while R[j] > Rpre / 2:
            j += 1
        ch1_clipped = np.sum(c1 >= c1.max() - 1e-9) > 3       # CH1 saturated (OVERLOAD file): halving not usable
        rows.append(dict(file=f.split("/")[-1], delay=(t[k] - t[i0]) * 1e3, nhalf=j - k, Rpre=Rpre,
                         dt=np.median(np.diff(t)) * 1e3, ch1_clipped=bool(ch1_clipped)))
    return rows


# ===================================================================== time-scale ladder
def fig_time_scales():
    S = set_shots()
    dl = np.array([s["delay"] for s in S])
    nh = np.array([s["nhalf"] for s in S if not s["ch1_clipped"]])
    dt = float(np.median([s["dt"] for s in S]))                 # ns per scope point
    d_m, d_s = dl.mean(), dl.std(ddof=1)
    drop_ub = nh.max() * dt                                     # bound covering every usable shot
    n_one, n_two = int(np.sum(nh == 1)), int(np.sum(nh == 2))
    sr = D.sup_relax()
    t50_lo, dt50_lo, t50_hi = sr["t50_low"] * 1e-9, sr["dt50_low"] * 1e-9, sr["curves"][2.0]["t50"] * 1e-9
    ro_lo = max(r for r in sr["table"][:, 0] if r <= 1.0)

    # [round 2] redrawn: (1) no dashed 10 ns line through the row texts: the region that is faster than one scope
    # sample is a light band instead, named once at the bottom; (2) every label ends inside the axis frame (the
    # citations moved to the source line of the slide; the 0.64 V label is short); (3) the figure has the shape of
    # its slot on slide 15 (5.8 x 3.9 in), so the 13 pt type is shown at about 94 % and not at 82 %
    f, ax = plt.subplots(figsize=(6.2, 4.16))
    ax.set_xscale("log")
    XL, XR = 6e-12, 1.7e-5                                         # the end tick labels stay inside the canvas
    ax.set_xlim(XL, XR)
    YT = 18.6
    ax.set_ylim(0.3, YT)                                           # one unit = one line of 13 pt text
    ax.yaxis.set_major_locator(NullLocator())
    ax.spines["left"].set_visible(False)
    ticks = [1e-11, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6, 1e-5]
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.set_xticklabels(["10 ps", "100 ps", "1 ns", "10 ns", "100 ns", "1 µs", "10 µs"])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_xlabel(r"Time, $t$")
    lw_bar = 9
    kw = dict(fontsize=13, va="center", linespacing=1.12, zorder=5)
    # the band: everything left of one scope sample
    ax.axvspan(XL, dt * 1e-9, color=MIST, lw=0, zorder=0)
    ax.text(XL * 1.25, 1.6, f"shaded: faster than one point of our\nsampling ({dt:.0f} ns per point)", ha="left", color=SLATE, **kw)
    # lanes: two bold headings and a hairline between them
    ax.text(XL * 1.25, 17.85, "Device 2p2, our set-up (supervisor's data)", fontweight="bold", **kw)
    ax.plot([XL, XR], [10.25, 10.25], color=LINE, lw=1.0, zorder=1)
    ax.text(XL * 1.25, 9.5, "Published devices of the group (30–60 nm gaps)", fontweight="bold", **kw)
    # (1) delay on the plateau
    y = 16.45
    ax.errorbar([d_m * 1e-9], [y], xerr=[[d_s * 1e-9], [d_s * 1e-9]], fmt="o", color=HOT, ms=8, mec=INK, mew=1.2,
                elinewidth=2.2, capsize=5, zorder=6)
    ax.text((d_m - d_s) * 1e-9 / 1.45, y, f"delay before the set: {d_m:.0f} ± {d_s:.0f} ns", ha="right", color=INK, **kw)
    # (2) drop: upper bound
    y = 14.4
    ub = drop_ub * 1e-9
    ax.annotate("", xy=(ub / 6, y), xytext=(ub, y),
                arrowprops=dict(arrowstyle="-|>", color=HOT, lw=3.0, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6)
    ax.plot([ub, ub], [y - 0.38, y + 0.38], color=HOT, lw=3.0, solid_capstyle="butt", zorder=6)
    ax.text(ub / 7, y, f"set ≤ {drop_ub:.0f} ns:\n$R$ halves in {nh.min()}–{nh.max()} samples", ha="right", color=HOT, **kw)
    # (3) recovery
    y = 11.75
    ax.plot([t50_lo, t50_hi], [y, y], color=COLD, lw=lw_bar, solid_capstyle="butt", zorder=6)
    ax.errorbar([t50_lo], [y], xerr=[[dt50_lo], [dt50_lo]], fmt="none", ecolor=INK, elinewidth=1.4, capsize=4, zorder=7)
    ax.text((t50_lo - dt50_lo) / 1.2, y, rf"recovery $t_\mathrm{{50}}$: {t50_lo*1e6:.2f} ± {dt50_lo*1e6:.2f} → {t50_hi*1e6:.2f} µs"
            "\n" f"(entered readout ≤ {ro_lo:.2f} V → 2.0 V)", ha="right", color=COLD, **kw)
    # (4) Schmid 2024: incubation (p.8: "experimentally observed values of 15 ps < t_inc < 30 ps"; Fig. 3d)
    y = 8.1
    ax.plot(SCH_TINC, [y, y], color=HOT, lw=lw_bar, solid_capstyle="butt", zorder=6)
    ax.text(SCH_TINC[1] * 1.35, y, f"set: incubation {SCH_TINC[0]*1e12:.0f}–{SCH_TINC[1]*1e12:.0f} ps"
            f" ({SCH_PULSE*1e12:.0f} ps pulses)", ha="left", color=HOT, **kw)
    # (5) Schmid 2024: HRS back
    y = 6.7
    ax.annotate("", xy=(SCH_HRS / 8, y), xytext=(SCH_HRS, y),
                arrowprops=dict(arrowstyle="-|>", color=COLD, lw=3.0, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6)
    ax.plot([SCH_HRS], [y], "o", color=COLD, ms=9, mec=INK, mew=1.2, zorder=7)
    ax.text(SCH_HRS * 1.5, y, f"HRS back ≤ {SCH_HRS*1e12:.0f} ps, weak probe", ha="left", color=COLD, **kw)
    # (6) Pollner 2026: reset with a readout offset
    lo, hi = min(POL_RESET.values()), max(POL_RESET.values())
    # Pollner Fig. 5e-g caption: 0.31-0.64 V are readout-voltage OFFSETS of the drive pulse, not a measured
    # voltage on the device: write "readout offset", not "left on the device" (critic, 25 Nov)
    ax.text(2.5e-11, 5.3, f"reset with a {min(POL_RESET):.2f}–{max(POL_RESET):.2f} V readout offset: "
            f"{lo*1e9:.1f}–{hi*1e9:.0f} ns", ha="left", color=COLD, **kw)
    y = 4.1
    ax.plot([lo, hi], [y, y], color=COLD, lw=lw_bar, solid_capstyle="butt", zorder=6)
    ax.annotate("", xy=(1.3e-7, y), xytext=(hi * 1.15, y),
                arrowprops=dict(arrowstyle="-|>", color=COLD, lw=1.6, ls=(0, (3, 2)), mutation_scale=16,
                                shrinkA=0, shrinkB=0), zorder=6)
    ax.text(1.5e-7, y, f"{POL_STUCK:.2f} V: $\\gg$ 100 ns", ha="left", color=COLD, **kw)
    f.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.17)
    save(f, "time_scales_ladder")

    numbers = {
        "2p2 delay on the pulse top before the set": f"{d_m:.0f} ± {d_s:.0f} ns (mean ± s.d. of {len(dl)} different 5 V shots; "
                                                     f"one of 16 files is an identical copy)",
        "2p2 set (R halves)": f"within {nh.min()}–{nh.max()} samples of {dt:.0f} ns ({n_one} shots in 1, {n_two} in 2, "
                              f"{len(nh)-n_one-n_two} in 3; {len(S)-len(nh)} shot with clipped CH1 left out): drawn as ≤ {drop_ub:.0f} ns",
        "2p2 recovery t50": f"{t50_lo*1e6:.2f} ± {dt50_lo*1e6:.2f} us ({sr['n_low']} shots, entered readout 0.6-{ro_lo:.2f} V)"
                            f" to {t50_hi*1e6:.2f} us (2.0 V)",
        "sampling": f"{dt:.0f} ns per oscilloscope point",
        "Schmid 2024 incubation": "15-30 ps with 20 ps, <= 1.7 V pulses (p.8 text, re-read 25 Nov round 2: 'experimentally "
                                  "observed values of 15 ps < t_inc < 30 ps'; Fig. 3d 27 -> 15 ps; abstract 'down to 15 ps')",
        "Schmid 2024 HRS recovery": "within 600 ps, 20 ps 0.2 V probe (Fig. 5c, p.7-8)",
        "Pollner 2026 reset": "4.4 ns (0.31 V offset), 9.6 ns (0.53 V), 28.8 ns (0.59 V), >> 100 ns (0.64 V) (p.8, Fig. 5e-g)",
    }
    entry("time_scales_ladder.png", "half",
          "Time scales on one log axis: device 2p2 in our set-up (delay before the set, set bounded by the 10 ns "
          "sampling, recovery resolved) against the group's published picosecond set, 600 ps recovery and the "
          "4.4-29 ns reset with a 0.31-0.59 V readout offset of the drive (Pollner Fig. 5e-g). The shaded band is "
          "everything faster than one 10 ns scope point. Round 2: custom canvas 6.2 x 4.1 in (the slot of slide 15), "
          "no line through the labels, citations in the source line of the slide.",
          ["t: time (log axis, 10 ps to 10 us)",
           "delay: time on the flat top of the 5 V (entered) pulse before the largest resistance step (ns)",
           "set (2p2): samples needed for R to fall below half its value before the drop",
           "t50: time after the pulse to recover half-way in log R; readout = entered after-pulse amplitude (V)",
           "incubation (Schmid): 10 % of the pulse edge to R = R_HRS/2 = 15 kOhm",
           "reset (Pollner): middle of the falling edge to R > 10 kOhm; offset = readout voltage left after the pulse"],
          numbers,
          "own data (supervisor's device 2p2, 22 Oct 2026): teacher data/lab2/chip4_2p2_switching*.txt; "
          "schmid2024picosecond p.7-8 and Fig. 3d, 5c; pollner2026vo p.8 and Fig. 5e-g (numbers checked in "
          "Research/notes/B4_check.md and B6_check.md)",
          verified="2p2 numbers own recomputation from the raw files; literature numbers from the papers and the "
                   "B4/B6 checks")
    return dict(delay=(d_m, d_s), nhalf=nh.tolist(), drop_ub=drop_ub, t50=(t50_lo, dt50_lo, t50_hi), dt=dt)


# ===================================================================== pulse power ladder
def _pdev(Ve, R):
    """voltage on and power in a device R driven from a 50 Ohm source into a 50 Ohm load,
    entered amplitude Ve referring to a 50 Ohm load"""
    V = 2 * Ve * R / (R + 2 * D.Z0)
    return V, V ** 2 / R


def r5c5_power():
    P, t, c2, c1 = D.read_pulse(D.T4("task4_vo2_r5c5_pulse.txt"))
    Ve, Vpre = float(P["pulse_amplitude_V"]), float(P["pre_pulse_amplitude_V"])
    eta = 0.98                                                  # our probe throughput, task 4 (0.98 +- 0.01)
    v2, v1, *_ = D.zeroed(t, c2, c1)
    pre = (t >= 0.03) & (t <= 0.12)
    ratio = v2[pre].mean() / Vpre                               # measured / entered, from the unclipped pre-pulse
    m = (t >= 0.20) & (t <= 0.42)                               # pulse plateau (window of the report)
    V2 = Ve * ratio                                             # CH2 clipped at 2.57 V: reconstructed plateau
    V1 = v1[m].mean()
    R = D.R_of(V2, V1, eta)
    dR = np.hypot((R + 100) * v1[m].std() / np.sqrt(m.sum()) / V1, (R + 100) * np.hypot(0.01, 0.01 / 0.98))
    V, Pw = _pdev(Ve, R)
    dP = Pw * np.hypot(dR / R, 2 * 0.01)                        # +- 1 % on the generator amplitude
    return dict(R=R, dR=dR, V=V, P=Pw, dP=dP, Ve=Ve, length_ns=int(P["pulse_length_samples"]) * 1e3 / 30,
                clip=float(P["ch2_clipped_fraction"]), ratio=ratio)


def p2p2_4V_power():
    (f, P, t, c2, c1), = _unique_shots(4.0)
    Ve, Vpre = float(P["pulse_amplitude_V"]), float(P["pre_pulse_amplitude_V"])
    eta = float(P["analysis_throughput"])
    v2, v1, *_ = D.zeroed(t, c2, c1)
    pre = (t > 0.04) & (t < 0.10)
    ratio = v2[pre].mean() / Vpre
    clipped = c2 >= c2.max() - 1e-9
    vin = v2.copy()
    vin[clipped] = Ve * ratio                                   # CH2 clipped at 3.88 V: reconstructed plateau
    flat = np.where(clipped)[0]
    R = D.R_of(vin[flat], v1[flat], eta)
    Rm = R.mean()
    V, Pw = _pdev(Ve, Rm)
    Ps = _pdev(Ve, R)[1]
    return dict(R=Rm, Rrange=(R.min(), R.max()), V=V, P=Pw, dP=(Ps.max() - Ps.min()) / 2, Ve=Ve,
                length_ns=int(P["pulse_length_samples"]) * 1e3 / 30, n=len(flat), file=f.split("/")[-1])


def p2p2_5V_power():
    S = set_shots()
    _, P, *_ = _unique_shots(5.0)[0]
    Ve = float(P["pulse_amplitude_V"])
    Rb = np.array([s["Rpre"] for s in S])
    Ps = np.array([_pdev(Ve, r)[1] for r in Rb])
    V, _ = _pdev(Ve, Rb.mean())
    return dict(R=Rb.mean(), dR=Rb.std(ddof=1), V=V, P=Ps.mean(), dP=Ps.std(ddof=1), Ve=Ve, n=len(S),
                delay=np.mean([s["delay"] for s in S]), length_ns=int(P["pulse_length_samples"]) * 1e3 / 30)


def dc_power():
    L = D.loops()
    p = np.array([l["V_set"] * l["I_set"] for l in L])
    d = D.load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    return dict(P=p.mean(), dP=p.std(ddof=1), per=p, dt=float(np.median(np.diff(d[:, 0]))))


# [finishing pass] the pulse powers are RANGES over the evaluations, as _settled.md row 3 quotes them (and as the mock
# examiner for errors asked: no "+-" of one evaluation beside a spread of 20 % between evaluations). Lower ends: the
# resistance on the pulse top with the edge transient removed (chapter G2b and its checker; B4 as repaired). Upper
# ends: the plain resistance on the pulse top, computed in this script (R5C5, 2p2 at 10 V), and for the 2p2 pulse that
# did not switch the entered amplitude with the 22 kOhm at the start of the plateau, (8 V)^2 / 22 kOhm (chapter B4).
RANGE_LOW = {"r5c5": 1.5e-3, "2p2_4V": 2.3e-3, "2p2_5V": 3.8e-3}     # W: G2b (54.5 kOhm -> 1.5 mW; 2.4; 3.8), B4 (2.32; 3.81)
RANGE_HIGH_2P2_4V = 2.9e-3                                            # W: 64 V^2 / 22 kOhm (B4, B4_check)


def fig_power():
    dc, a, b, c = dc_power(), r5c5_power(), p2p2_4V_power(), p2p2_5V_power()
    mW = 1e3
    # the upper ends computed here must be the ones that _settled.md row 3 quotes
    assert abs(a["P"] * mW - 1.6) < 0.05 and abs(c["P"] * mW - 4.7) < 0.05 and b["P"] < RANGE_HIGH_2P2_4V, (a["P"], b["P"], c["P"])
    rng = {"a": (RANGE_LOW["r5c5"] * mW, round(a["P"] * mW, 1)), "b": (RANGE_LOW["2p2_4V"] * mW, RANGE_HIGH_2P2_4V * mW),
           "c": (RANGE_LOW["2p2_5V"] * mW, round(c["P"] * mW, 1))}
    bars = [  # label, low end, high end, colour, tag, value text
        # [round 2] 0.15 s per point as on slide 7 and in the report (150 ms per step); the file's cadence is 0.156 s
        ("R5C5, DC sweep\n(0.15 s per point)", dc["P"] * mW, dc["dP"] * mW, HOT, "sets", None),
        (f"R5C5, {a['length_ns']:.0f} ns pulse,\n≈ {a['V']:.0f} V (one shot)", *rng["a"], SLATE, "no switch", None),
        (f"Device 2p2, {b['length_ns']:.0f} ns\npulse, ≈ {b['V']:.0f} V", *rng["b"], SLATE, "no switch", None),
        (f"Device 2p2, {c['length_ns']:.0f} ns\npulse, ≈ {c['V']:.0f} V", *rng["c"], HOT,
         f"sets after {c['delay']:.0f} ns", None),
    ]
    f, ax = subplots("half")
    ax.set_xscale("log"); ax.set_xlim(0.1, 10)
    ys = [3.3, 2.0, 1.0, 0.0]
    ax.set_ylim(-0.75, 3.95)
    for n, ((lab, v, e, col, tag, _), y) in enumerate(zip(bars, ys)):
        ax.text(0.092, y, lab, transform=ax.transData, ha="right", va="center", fontsize=13, color=INK,
                linespacing=1.15)
        if n == 0:                                   # DC: mean +- s.d. of the four loops
            ax.barh(y, v - 0.1, left=0.1, height=0.58, color=col, zorder=2)
            ax.errorbar([v], [y], xerr=[[e], [e]], fmt="none", ecolor=INK, elinewidth=1.5, capsize=5, zorder=3)
            ax.text(v + e + 0.04, y, f"{v:.2f} ± {e:.2f} mW\n{tag}", ha="left", va="center", fontsize=13, color=col,
                    linespacing=1.15, fontweight="semibold")
        else:                                        # pulses: a bar to the low end, a lighter piece up to the high end
            lo, hi = v, e
            ax.barh(y, lo - 0.1, left=0.1, height=0.58, color=col, zorder=2)
            ax.barh(y, hi - lo, left=lo, height=0.58, color=col, alpha=0.45, lw=0, zorder=2)
            ax.text(0.115, y, f"{lo:.1f}–{hi:.1f} mW", ha="left", va="center", fontsize=13, color="white",
                    fontweight="semibold")
            ax.text(0.115, y - 0.47, tag, ha="left", va="center", fontsize=13, color=col, fontweight="semibold")
    # bracket DC -> pulse
    yb = 2.62
    ratio = a["P"] / dc["P"]
    ax.annotate("", xy=(a["P"] * mW, yb), xytext=(dc["P"] * mW, yb),
                arrowprops=dict(arrowstyle="|-|", color=INK, lw=1.2, mutation_scale=5, shrinkA=0, shrinkB=0))
    ax.text(a["P"] * mW * 1.15, yb, f"≈ {ratio:.0f} × DC set power,\nstill no set: slow\nheat paths help",
            ha="left", va="center", fontsize=13, color=INK, linespacing=1.15,
            bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
    ax.yaxis.set_major_locator(NullLocator())
    ax.spines["left"].set_visible(False)
    ax.set_xticks([0.1, 0.2, 0.5, 1, 2, 5, 10]); ax.set_xticklabels(["0.1", "0.2", "0.5", "1", "2", "5", "10"])
    ax.xaxis.set_minor_formatter(NullFormatter())
    grid(ax, "x")
    ax.set_xlabel(r"Power in the device, $P = V^2/R$ (mW)")
    f.subplots_adjust(left=0.29, right=0.97, top=0.98, bottom=0.40)
    ax.text(0.5, 0.0, "Pulses: $V$ = 2$V_\\mathrm{entered}$$R$/($R$ + 100 Ω), 50 Ω source and load.\n"
            "Ranges (light part of a bar): $R$ on the pulse top, with the\n"
            "transient after the edge removed (low end) or not (high end).\n"
            "DC: $V_\\mathrm{set}I_\\mathrm{set}$, mean ± s.d. of 4 loops.",
            transform=f.transFigure, ha="center", va="bottom", fontsize=13, color=SLATE, linespacing=1.2)
    save(f, "pulse_power_ladder")

    numbers = {
        "R5C5 DC set power": f"{dc['P']*mW:.2f} ± {dc['dP']*mW:.2f} mW (mean ± s.d. of 4 loops: "
                             + ", ".join(f"{p*mW:.3f}" for p in dc["per"]) + f" mW); {dc['dt']:.3f} s per point",
        "R5C5 pulse": f"{rng['a'][0]:.1f} to {rng['a'][1]:.1f} mW (_settled.md row 3). High end computed here: {a['P']*mW:.2f} mW, "
                      f"R = {a['R']/1e3:.1f} ± {a['dR']/1e3:.1f} kOhm on the plateau, V = {a['V']:.2f} V from {a['Ve']} V entered, "
                      f"{a['length_ns']:.0f} ns, one shot; low end: G2b, 54.5 kOhm with the edge transient removed",
        "2p2 4 V entered (no set)": f"{rng['b'][0]:.1f} to {rng['b'][1]:.1f} mW (_settled.md row 3). Computed here: {b['P']*mW:.2f} mW, "
                                    f"R = {b['R']/1e3:.1f} kOhm (plateau mean, {b['Rrange'][0]/1e3:.1f}-{b['Rrange'][1]/1e3:.1f} kOhm "
                                    f"over {b['n']} points), V = {b['V']:.2f} V; low end: B4 repaired 2.32 mW, G2b 2.4 mW; "
                                    "high end: (8 V)^2 / 22 kOhm = 2.9 mW (B4)",
        "2p2 5 V entered (set)": f"{rng['c'][0]:.1f} to {rng['c'][1]:.1f} mW (_settled.md row 3). High end computed here: {c['P']*mW:.2f} mW, "
                                 f"R before the drop = {c['R']/1e3:.1f} ± {c['dR']/1e3:.1f} kOhm ({c['n']} shots), V = {c['V']:.2f} V; "
                                 f"set after {c['delay']:.0f} ns on the plateau; low end: G2b and B4, 3.8 mW",
        "ratio pulse (R5C5) / DC": f"about {ratio:.0f} ({rng['a'][0]/(dc['P']*mW):.1f} to {ratio:.1f})",
    }
    entry("pulse_power_ladder.png", "half",
          "Power in the device for the DC set of R5C5 and the three pulses, the pulses as ranges over our evaluations: "
          "the 333 ns pulse on R5C5 (1.5-1.6 mW) got less power than the pulse that left device 2p2 unswitched "
          "(2.3-2.9 mW); 2p2 set at 3.8-4.7 mW.",
          ["P: power dissipated in the device, P = V^2/R (mW)",
           "V: voltage on the device, V = 2 V_entered R/(R + 100 Ohm) for the pulses (V)",
           "R: resistance on the pulse plateau, plain transmission method R = 2 Z0 (eta V_ref/V_trans - 1) (kOhm)"],
        numbers,
          "own data: task_2_measurement/task_2_switch_sweep_r5c5{,_3cyc}.txt; task_4_measurement/task4_vo2_r5c5_pulse.txt; "
          "teacher data/lab2/chip4_2p2_notswitching_20261022_11_49_46.txt and the 15 different chip4_2p2_switching*.txt",
          verified="high ends: own recomputation (R on the pulse top, edge transient not removed); low ends: the checked "
                   "chapters G2b and B4; ranges as in _settled.md row 3 (finishing pass)")
    return dict(dc=dc, a=a, b=b, c=c, ratio=ratio)


ALL = {"time_scales_ladder": fig_time_scales, "pulse_power_ladder": fig_power}

if __name__ == "__main__":
    names = sys.argv[1:] or list(ALL)
    for n in names:
        print(n)
        r = ALL[n]()
        print("  ", {k: v for k, v in r.items() if k not in ("dc", "a", "b", "c")} if n == "time_scales_ladder" else
              {k: (round(v["P"] * 1e3, 3), round(v.get("dP", 0) * 1e3, 3), round(v.get("R", 0)), round(v.get("V", 0), 2))
               if isinstance(v, dict) else v for k, v in r.items()})
    update_assets(ENTRIES)
