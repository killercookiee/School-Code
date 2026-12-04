"""
Evaluation and figures for the Neuromorphic Electronics lab report.

Usage (from any folder):
    python make_figures.py

Reads the raw data from ../neuromorph_phi/, writes fig_*.pdf next to this file
and prints every number that is quoted in main.tex.  The photo_*.jpg and shot_*.png
files are cropped copies of ../photos/ and of the program screenshots in the data folders.
"""
import glob
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "neuromorph_phi")

RS = 2170.0          # series resistor (Ohm), handheld multimeter
Z0 = 50.0            # wave impedance (Ohm)

# colours (colour-blind-safe categorical set), always combined with different markers / line styles
BLUE, ORANGE, AQUA, YELLOW, VIOLET, RED = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#6250d6", "#e34948"
INK, MUTED = "#0b0b0b", "#7a7975"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 7.5,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "font.family": "serif", "mathtext.fontset": "cm",
    "axes.linewidth": 0.6, "lines.linewidth": 1.1, "lines.markersize": 3,
    "axes.grid": True, "grid.color": "#dddddd", "grid.linewidth": 0.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    "axes.titlelocation": "left", "axes.titlepad": 4,
})
W = 6.3   # text width of the report in inches (A4, 2.5 cm margins)


def panel(ax, letter):
    ax.set_title(f"{letter})", fontweight="bold")


def save(fig, name):
    fig.savefig(os.path.join(HERE, name))
    plt.close(fig)
    print("  saved", name)


# ----------------------------------------------------------------------------------------------
#  helpers
# ----------------------------------------------------------------------------------------------
def load_iv(rel):
    """t, V_set, V_AI0, V_AI1, V_bias, I  (file written by the C# control program)"""
    return np.loadtxt(os.path.join(DATA, rel), comments="#", skiprows=3)


def linfit(V, I):
    """I = V/R + I0  ->  R, sigma_R, I0, rms of the residuals"""
    A = np.vstack([V, np.ones_like(V)]).T
    p = np.linalg.lstsq(A, I, rcond=None)[0]
    r = I - A @ p
    cov = (r @ r) / (len(V) - 2) * np.linalg.inv(A.T @ A)
    g, dg = p[0], np.sqrt(cov[0, 0])
    return 1 / g, dg / g ** 2, p[1], r.std(), r


def read_pulse(path):
    """File of the relaxation time measurement program: parameters, t (us), CH2 (V), CH1 (V)"""
    with open(path, encoding="utf-8", errors="replace") as f:
        L = f.read().split("\n")
    io = [i for i, l in enumerate(L) if l.startswith("oscilloscope data")][0]
    P = dict(m.split("=", 1) for m in (L[0] + "; " + L[io]).split("; ") if "=" in m)
    rows = [l.split("\t") for l in L[io + 2:] if l.count("\t") >= 2]
    d = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows])
    return P, d[:, 0], d[:, 1], d[:, 2]


def zeroed(t, c2, c1):
    """subtract the zero level of both channels (mean of the points before the trigger)"""
    m = t < -0.15
    return c2 - c2[m].mean(), c1 - c1[m].mean(), c2[m].mean(), c1[m].mean(), c2[m].std(), c1[m].std()


def R_of(v2, v1, eta):
    """Eq. (4) of the report (Eq. III.4.2 of the manual, with the probe throughput eta)"""
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * Z0 * (eta * v2 / v1 - 1)


def smooth(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


# ----------------------------------------------------------------------------------------------
#  Task 1
# ----------------------------------------------------------------------------------------------
def task1():
    """numbers only: the report shows the screenshot of the control program for this task"""
    print("\nTASK 1")
    res = []
    for f, lab in (("task_1_measurement/task_1_sweep.txt", "sweep 1"), ("task_1_measurement/task_1_sweep2.txt", "sweep 2")):
        d = load_iv(f)
        R, dR, I0, rms, r = linfit(d[:, 4], d[:, 5])
        res.append(R)
        print(f"  {lab}: R = {R:.1f} +- {dR:.1f} Ohm, I0 = {I0*1e6:.2f} uA, rms = {rms*1e6:.2f} uA,"
              f" |AI0 - set| max = {np.abs(d[:,2]-d[:,1]).max()*1e3:.1f} mV, I max = {d[:,5].max()*1e3:.3f} mA")
    Rm = np.mean(res)
    print(f"  mean R = {Rm:.1f} Ohm; with sigma(RS)/RS = {5/2170*100:.2f} % -> +- {Rm*5/2170:.0f} Ohm")


# ----------------------------------------------------------------------------------------------
#  Task 2
# ----------------------------------------------------------------------------------------------
def find_jumps(d, thr):
    """indices i where |I[i+1] - I[i]| > thr"""
    return [i for i in range(len(d) - 1) if abs(d[i + 1, 5] - d[i, 5]) > thr]


def plot_branches(ax, V, I, thr, jumps=True, **kw):
    """I(V) with the stable branches as lines and the jumps (|dI| > thr) as thin dotted lines"""
    j = np.where(np.abs(np.diff(I)) > thr)[0]
    Vb, Ib = V.astype(float).copy(), I.astype(float).copy()
    Vn, In = np.insert(Vb, j + 1, np.nan), np.insert(Ib, j + 1, np.nan)
    line, = ax.plot(Vn, In, **kw)
    for k in (j if jumps else []):
        ax.plot(V[k:k + 2], I[k:k + 2], ":", color=line.get_color(), lw=0.6)
    return line


def task2():
    print("\nTASK 2")
    d = load_iv("task_2_measurement/task_2_dev12_lowV.txt")
    R, dR, I0, rms, _ = linfit(d[:, 4], d[:, 5])
    print(f"  R3C2 low-voltage check: R = {R/1e3:.2f} +- {dR/1e3:.2f} kOhm (fit), I0 = {I0*1e6:.2f} uA, rms {rms*1e6:.2f} uA,"
          f" total +- {R/1e3*np.hypot(dR/R, 5/2170):.2f} kOhm")
    I0 = -0.33e-6   # current offset of the set-up (zero offset of AI1), from the linear fits

    fig, axs = plt.subplots(1, 3, figsize=(W, 2.15))
    devs = (("r3c2", "R3C2", BLUE, "-"), ("r1c3", "R1C3", AQUA, "--"), ("r1c2", "R1C2", YELLOW, "-."),
            ("r1c1", "R1C1", VIOLET, ":"), ("r5c5", "R5C5", RED, "-"))
    print("  device: R(low V, slope for V_drive <= 1 V) | R at 3.9 V (offset corrected) | I at 4 V | P max")
    for key, lab, col, ls in devs:
        d = load_iv(f"task_2_measurement/task_2_switch_sweep_{key}.txt")
        up = np.arange(len(d)) <= np.argmax(d[:, 1])
        m = up & (d[:, 1] <= (1.0 if key != "r5c5" else 0.5))
        Rl, dRl, _, _, _ = linfit(d[m, 4], d[m, 5])
        j = np.where(up)[0][np.argmin(np.abs(d[up, 1] - 3.9))]
        Rh = d[j, 4] / (d[j, 5] - I0)
        print(f"   {lab}: {Rl/1e3:.1f} +- {dRl/1e3:.1f} kOhm | {Rh/1e3:.1f} kOhm ({(1-Rh/Rl)*100:.0f} % lower) |"
              f" {d[np.argmax(d[:,1]),5]*1e6:.1f} uA | {np.max(d[:,4]*d[:,5])*1e6:.0f} uW | largest step {np.abs(np.diff(d[:,5])).max()*1e6:.2f} uA")
        k = up if key != "r5c5" else (np.arange(len(d)) <= np.argmax(d[:, 5] > 2e-4) - 1)
        axs[0].plot(d[k, 4], d[k, 5] * 1e6, ls, color=col, label=lab + (" (to set)" if key == "r5c5" else ""), lw=1.0)
    axs[0].set_xlabel(r"$V_\mathrm{bias}$ (V)"); axs[0].set_ylabel(r"$I$ ($\mu$A)")
    axs[0].set_ylim(0, 240); axs[0].set_xlim(0, 4.1); axs[0].legend(loc="upper left", handlelength=2.2, labelspacing=0.15, fontsize=7)

    # first switching loop of R5C5
    d = load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    plot_branches(axs[1], d[:, 2], d[:, 5] * 1e3, 0.2, ls="--", color=MUTED, lw=1.0, label=r"vs. $V_\mathrm{drive}$")
    plot_branches(axs[1], d[:, 4], d[:, 5] * 1e3, 0.2, ls="-", color=RED, lw=1.1, label=r"vs. $V_\mathrm{bias}$")
    js = find_jumps(d, 2e-4)
    i_set, i_res = js[0], js[1]
    print(f"  R5C5 first loop: set after V_drive = {d[i_set,1]:.2f} V: V_bias {d[i_set,4]:.3f} -> {d[i_set+1,4]:.3f} V,"
          f" I {d[i_set,5]*1e3:.3f} -> {d[i_set+1,5]*1e3:.3f} mA, R {d[i_set,4]/(d[i_set,5]-I0)/1e3:.1f} k -> {d[i_set+1,4]/d[i_set+1,5]:.0f} Ohm,"
          f" P before set {d[i_set,4]*d[i_set,5]*1e6:.0f} uW")
    print(f"                  reset after V_drive = {d[i_res,1]:.2f} V: V_bias {d[i_res,4]:.3f} -> {d[i_res+1,4]:.3f} V,"
          f" I {d[i_res,5]*1e3:.3f} -> {d[i_res+1,5]*1e3:.3f} mA, R {d[i_res,4]/d[i_res,5]:.0f} Ohm -> {d[i_res+1,4]/(d[i_res+1,5]-I0)/1e3:.1f} k")
    im = np.argmax(d[:, 1])
    print(f"                  at 4 V: V_bias {d[im,4]:.3f} V, I {d[im,5]*1e3:.3f} mA, R_LRS {d[im,4]/d[im,5]:.0f} Ohm;"
          f" |AI0 - set| max {np.abs(d[:,2]-d[:,1]).max()*1e3:.1f} mV")
    lrs = np.arange(i_set + 1, i_res + 1)
    print(f"                  LRS: V_bias {d[lrs,4].min():.3f} .. {d[lrs,4].max():.3f} V")
    print("                  intermediate step (V_drive, V_bias, I uA, R kOhm):")
    for i in (39, 40, 53, 54):
        print(f"                     {d[i,1]:.2f} {d[i,4]:.3f} {d[i,5]*1e6:.1f} {d[i,4]/(d[i,5]-I0)/1e3:.1f}")
    axs[1].annotate("set", (d[i_set, 4], d[i_set, 5] * 1e3), xytext=(2.3, 0.55), fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color=INK))
    axs[1].annotate("reset", (d[i_res, 4], d[i_res, 5] * 1e3), xytext=(0.75, 0.95), fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color=INK))
    axs[1].set_xlabel(r"$V$ (V)"); axs[1].set_ylabel(r"$I$ (mA)"); axs[1].legend(loc="upper left")
    axs[1].set_ylim(-0.05, 2.25)

    # three consecutive cycles
    d3 = load_iv("task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt")
    zero = np.where(d3[:, 1] == 0)[0]
    bounds = [zero[0]] + [z for z in zero[1:] if z - 1 not in zero] + [len(d3)]
    bounds = sorted(set(bounds))
    cyc = [(a, b) for a, b in zip(bounds[:-1], bounds[1:]) if b - a > 50]
    sets, resets = [(d[i_set, 1], d[i_set, 4], d[i_set, 5])], [(d[i_res, 1], d[i_res, 4], d[i_res, 5])]
    for n, ((a, b), col, ls) in enumerate(zip(cyc, (BLUE, ORANGE, AQUA), ("-", "--", ":"))):
        c = d3[a:b + 1]
        j = find_jumps(c, 1.5e-4)
        good = np.ones(len(c), bool)
        good[[i for i in j if c[i, 4] < 0.1]] = False        # point averaged across the transition (cycle 2)
        plot_branches(axs[2], c[good, 4], c[good, 5] * 1e3, 0.15, ls=ls, color=col, lw=1.0, label=f"cycle {n+1}")
        s, r = j[0], j[-1]
        if c[r, 4] < 0.1:          # point averaged across the transition (cycle 2): use the last full LRS point
            r -= 1
        sets.append((c[s, 1], c[s, 4], c[s, 5])); resets.append((c[r, 1], c[r, 4], c[r, 5]))
    print("  loop: V_drive@set, V_set, I before set (mA) | V_drive@reset, V_reset, I before reset (mA)")
    for s, r in zip(sets, resets):
        print(f"     {s[0]:.2f} {s[1]:.3f} {s[2]*1e3:.3f} | {r[0]:.2f} {r[1]:.3f} {r[2]*1e3:.3f}   R_LRS before reset {r[1]/r[2]:.0f} Ohm")
    vs, vr = np.array([s[1] for s in sets]), np.array([r[1] for r in resets])
    print(f"  V_set = {vs.mean():.3f} +- {vs.std(ddof=1):.3f} V, V_reset = {vr.mean():.3f} +- {vr.std(ddof=1):.3f} V (mean, std of 4 loops)")
    print(f"  I_set = {np.mean([s[2] for s in sets])*1e3:.3f} mA, I_reset (median) = {np.median([r[2] for r in resets])*1e3:.3f} mA")
    axs[2].set_xlabel(r"$V_\mathrm{bias}$ (V)"); axs[2].set_ylabel(r"$I$ (mA)"); axs[2].legend(loc="upper right")
    axs[2].set_ylim(-0.05, 2.25)
    for ax, l in zip(axs, "abc"):
        panel(ax, l)
    fig.tight_layout(w_pad=1.2)
    save(fig, "fig_t2_iv.pdf")
    return d, dict(Vset=vs.mean(), Vreset=vr.mean(), Iset=np.mean([s[2] for s in sets]), Ireset=np.median([r[2] for r in resets]))


# ----------------------------------------------------------------------------------------------
#  Task 3
# ----------------------------------------------------------------------------------------------
def crossing(T, logR, lvl):
    """temperature where the (binned) log R curve crosses lvl, linear interpolation"""
    k = np.where((logR[:-1] - lvl) * (logR[1:] - lvl) <= 0)[0][0]
    return T[k] + (lvl - logR[k]) * (T[k + 1] - T[k]) / (logR[k + 1] - logR[k])


def task3():
    print("\nTASK 3")
    for f, lab in (("task_3_measurement/task3_r5c5_lowV.txt", "before"), ("task_3_measurement/task3_r5c5_lowV_after.txt", "after")):
        d = load_iv(f)
        m = np.abs(d[:, 1]) <= 0.3001
        R, dR, I0, _, _ = linfit(d[m, 4], d[m, 5])
        print(f"  contact check {lab}: R = {R/1e3:.2f} +- {R/1e3*np.hypot(dR/R, 5/2170):.2f} kOhm (|V| <= 0.3 V, {m.sum()} points), I0 = {I0*1e6:.2f} uA")
    rows = []
    with open(os.path.join(DATA, "task_3_measurement/task_3_r5c5_RT.txt")) as f:
        for ln in f:
            if ln[0] in "#t":
                continue
            p = ln.split("\t")
            rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
    d = np.array(rows)
    t, T = d[:, 0], d[:, 5]
    I0 = -0.33e-6                       # current offset, see Task 1-2 (zero offset of AI1)
    R = d[:, 8] / (d[:, 9] - I0)        # offset-corrected sample resistance
    imax = int(np.argmax(smooth(T, 9)[5:-5]) + 5)
    turn = int(np.argmax(d[:, 11]))
    print(f"  {len(d)} points in {t[-1]:.0f} s; T = {T.min():.1f} .. {T.max():.1f} C; ramp turned at t = {t[turn]:.0f} s (T = {T[turn]:.1f} C),"
          f" T maximum at t = {t[imax]:.0f} s; Peltier max {d[:,2].max():.2f} V, {d[:,3].max():.2f} A")
    print(f"  bias power: max {np.max(d[:,8]*d[:,9])*1e6:.1f} uW, in the insulating state {d[0,8]*d[0,9]*1e6:.1f} uW;"
          f" offset correction changes R(25 C) from {d[:9,10].mean()/1e3:.1f} to {R[:9].mean()/1e3:.1f} kOhm")
    heat, cool = np.arange(len(d)) <= imax, np.arange(len(d)) > imax
    mh, mc = heat & (T > 35) & (T < 60), cool & (T > 35) & (T < 60)
    print(f"  rates: heating {np.polyfit(t[mh], T[mh], 1)[0]*60:.1f} C/min, cooling {np.polyfit(t[mc], T[mc], 1)[0]*60:.1f} C/min")

    fig, axs = plt.subplots(1, 2, figsize=(W, 2.1), gridspec_kw=dict(width_ratios=[1.45, 1]))
    out = {}
    for m, col, mk, lab in ((heat, RED, "o", "heating"), (cool, BLUE, "s", "cooling")):
        axs[0].semilogy(T[m], R[m], mk, color=col, ms=2.2, mfc="none", mew=0.6, label=lab)
        axs[1].plot(t[m] / 60, T[m], "-", color=col, label=lab)
        # median of log R in 0.5 C bins
        bins = np.arange(np.floor(T[m].min()), np.ceil(T[m].max()) + 0.5, 0.5)
        idx = np.digitize(T[m], bins)
        Tb = np.array([np.median(T[m][idx == k]) for k in np.unique(idx)])
        Lb = np.array([np.median(np.log10(R[m][idx == k])) for k in np.unique(idx)])
        o = np.argsort(Tb); Tb, Lb = Tb[o], Lb[o]
        Rmet = 10 ** np.median(Lb[Tb >= Tb.max() - 1.0])
        Tst = Tb[np.argmin(np.gradient(Lb, Tb))]
        Tmid = crossing(Tb, Lb, 3.0)                  # R = 1 kOhm
        T10, T100 = crossing(Tb, Lb, 4.0), crossing(Tb, Lb, 2.0 + np.log10(1.5))
        out[lab] = (Tmid, Tst)
        print(f"  {lab}: T(R = 1 kOhm) = {Tmid:.1f} C, steepest slope at {Tst:.1f} C, R = 10 kOhm at {T10:.1f} C, 150 Ohm at {T100:.1f} C,"
              f" R metallic = {Rmet:.0f} Ohm")
        for Tq in (25, 30, 33, 40, 50, 55):
            q = m & (np.abs(T - Tq) < 0.4)
            if q.any():
                print(f"       R({Tq} C) = {np.median(R[q])/1e3:.1f} kOhm")
        axs[0].axvline(Tmid, color=col, ls="--", lw=0.7)
    print(f"  hysteresis (1 kOhm crossing) = {out['heating'][0]-out['cooling'][0]:.1f} C, centre {np.mean([out['heating'][0], out['cooling'][0]]):.1f} C;"
          f" steepest slope: {out['heating'][1]-out['cooling'][1]:.1f} C, centre {np.mean([out['heating'][1], out['cooling'][1]]):.1f} C")
    print(f"  end of the run: T = {T[-1]:.1f} C, R = {R[-5:].mean()/1e3:.1f} kOhm; R minimum {R.min():.0f} Ohm at {T[np.argmin(R)]:.1f} C")
    axs[0].plot([24.4], [54.3e3], "D", color=INK, ms=4, label="DC check before")
    axs[0].plot([26.0], [71.5e3], "D", color=INK, ms=4, mfc="none", label="DC check after")
    axs[0].axhline(1e3, color=MUTED, lw=0.6, ls=":")
    axs[0].set_xlabel(r"$T$ ($^\circ$C)"); axs[0].set_ylabel(r"$R$ ($\Omega$)"); axs[0].legend(loc="lower left")
    axs[0].set_xlim(22, 66)
    axs[1].axvline(t[turn] / 60, color=MUTED, lw=0.7, ls=":")
    axs[1].text(t[turn] / 60 - 0.3, 27, "ramp\nreversed", fontsize=7, ha="right", color=INK)
    axs[1].set_xlabel(r"$t$ (min)"); axs[1].set_ylabel(r"$T$ ($^\circ$C)"); axs[1].legend(loc="upper left")
    panel(axs[0], "a"); panel(axs[1], "b")
    fig.tight_layout(w_pad=1.5)
    save(fig, "fig_t3_rt.pdf")


# ----------------------------------------------------------------------------------------------
#  Task 4
# ----------------------------------------------------------------------------------------------
def edge_time(t, x, lvl):
    i = np.where((x[:-1] < lvl) & (x[1:] >= lvl))[0][0]
    return t[i] + (lvl - x[i]) * (t[i + 1] - t[i]) / (x[i + 1] - x[i])


def task4_probe():
    print("\nTASK 4: probe loss and SMD resistor")
    P, t, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement/task4_same_pad.txt"))
    v2, v1, z2, z1, s2, s1 = zeroed(t, c2, c1)
    print(f"  same pad: zero CH2 {z2*1e3:.1f} mV, CH1 {z1*1e3:.1f} mV; noise {s2*1e3:.1f} / {s1*1e3:.1f} mV; step {np.min(np.diff(np.unique(c1)))*1e3:.2f} mV")
    for lab, (a, b) in (("pre-pulse", (0.03, 0.12)), ("readout", (0.25, 2.05))):
        m = (t >= a) & (t <= b)
        eta = v1[m].mean() / v2[m].mean()
        e = eta * np.hypot(c1[m].std() / np.sqrt(m.sum()) / v1[m].mean(), c2[m].std() / np.sqrt(m.sum()) / v2[m].mean())
        print(f"   {lab}: {m.sum()} points, CH2 {v2[m].mean():.4f} V, CH1 {v1[m].mean():.4f} V, throughput {eta:.3f} +- {e:.3f}"
              f" ({20*np.log10(eta):.2f} dB); without zero correction {c1[m].mean()/c2[m].mean():.3f}")
    h = 0.5 * v2[(t > 0.03) & (t < 0.12)].mean()
    dly = (edge_time(t, v1, h * 0.98) - edge_time(t, v2, h)) * 1e3
    tt = np.arange(-0.2, 2.4, 0.001)
    b = np.interp(tt, t, v1)
    lsq = min((np.sum((0.98 * np.interp(tt - dl / 1e3, t, v2) - b) ** 2), dl) for dl in np.arange(0, 15, 0.1))[1]
    print(f"   delay CH1 vs CH2: half-height crossing {dly:.1f} ns, least-squares shift {lsq:.1f} ns")

    fig, axs = plt.subplots(1, 2, figsize=(W, 1.9))
    m = (t > -0.08) & (t < 0.26)
    axs[0].plot(t[m] * 1e3, v2[m], "-o", color=INK, ms=2.2, lw=0.8, label=r"CH2 (reference, $V_\mathrm{IN}$)")
    axs[0].plot(t[m] * 1e3, v1[m], "--s", color=RED, ms=2.2, lw=0.8, mfc="none", label=r"CH1 (transmitted)")
    axs[0].set_xlabel(r"$t$ (ns)"); axs[0].set_ylabel(r"$V$ (V)"); axs[0].legend(loc="upper left")
    axs[0].set_ylim(-0.1, 2.6)

    print("  SMD resistor, readout plateau (0.25-2.05 us), throughput 0.98:")
    for f, col, mk, lab in (("task_4_opposite_pad_pulse.txt", MUTED, "o", "CH1 range 4 V"),
                            ("task4_opposite_pad_proper_setup.txt", BLUE, "s", "CH1 range 80 mV")):
        P, t, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement", f))
        v2, v1, z2, z1, s2, s1 = zeroed(t, c2, c1)
        step1 = np.min(np.diff(np.unique(c1))); step2 = np.min(np.diff(np.unique(c2)))
        m = (t >= 0.25) & (t <= 2.05); n = m.sum()
        V2, V1 = v2[m].mean(), v1[m].mean()
        R = R_of(V2, V1, 0.98)
        stat = (R + 100) * np.hypot(c1[m].std() / np.sqrt(n) / V1, c2[m].std() / np.sqrt(n) / V2)
        res = (R + 100) * np.sqrt((step1 / V1) ** 2 + (step2 / V2) ** 2 + (0.01 / 0.98) ** 2)
        Rp = R_of(v2[m], v1[m], 0.98)
        print(f"   {lab}: zero CH2 {z2*1e3:.2f} mV, CH1 {z1*1e3:.3f} mV; CH1 step {step1*1e3:.3f} mV, noise {s1*1e3:.3f} mV;"
              f" V2 = {V2*1e3:.1f} mV, V1 = {V1*1e3:.3f} mV")
        print(f"      R = {R:.0f} Ohm; statistical +- {stat:.0f}; resolution/throughput estimate +- {res:.0f}"
              f" (terms: V1 {step1/V1*100:.1f} %, V2 {step2/V2*100:.1f} %, eta 1.0 %); raw (no zero correction) {R_of(c2[m].mean(), c1[m].mean(), 0.98):.0f};"
              f" single-point scatter (16-84 %) {np.percentile(Rp,16):.0f} .. {np.percentile(Rp,84):.0f}")
        mm = (t >= 0.03) & (t <= 2.1)
        axs[1].semilogy(t[mm], R_of(v2[mm], v1[mm], 0.98) / 1e3, mk, color=col, ms=2, mfc="none", mew=0.6, label=lab)
    axs[1].axhline(5.17, color=RED, ls="--", lw=0.9, label=r"DC value, $5.17\,\mathrm{k\Omega}$")
    axs[1].set_ylim(1, 400); axs[1].set_xlabel(r"$t$ ($\mu$s)"); axs[1].set_ylabel(r"$R$ (k$\Omega$)")
    axs[1].legend(loc="upper right", ncol=1)
    panel(axs[0], "a"); panel(axs[1], "b")
    fig.tight_layout(w_pad=2)
    save(fig, "fig_t4_probe.pdf")


def task4_vo2():
    print("\nTASK 4: our VO2 shots (throughput 0.98, zero levels subtracted)")
    fig, axs = plt.subplots(2, 2, figsize=(W, 2.6), sharex="col", gridspec_kw=dict(height_ratios=[1, 1.25]))
    shots = (("task4_vo2_r5c5_pulse.txt", "R5C5", 4.5, {"pre": (0.03, 0.12), "pulse": (0.20, 0.42), "readout": (1.0, 2.35)}),
             ("task4_vo2_r2c5_pulse.txt", "R2C5", 2.0, {"pre": (0.05, 0.62), "pulse": (0.72, 1.28), "readout": (1.9, 2.25)}))
    for k, (f, dev, vp, seg) in enumerate(shots):
        P, t, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement", f))
        v2, v1, z2, z1, s2, s1 = zeroed(t, c2, c1)
        clip = float(P["ch2_clipped_fraction"])
        print(f"  {dev}: pulse {P['pulse_amplitude_V']} V x {P['pulse_length_samples']} samples, pre {P['pre_pulse_amplitude_V']} V,"
              f" readout {P['after_pulse_amplitude_V']} V; CH1 zero {z1*1e3:.3f} mV, noise {s1*1e3:.3f} mV; CH2 clipped {clip*100:.1f} %")
        Rs = {}
        for lab, (a, b) in seg.items():
            m = (t >= a) & (t <= b); n = m.sum()
            V2, V1 = v2[m].mean(), v1[m].mean()
            if lab == "pulse" and clip > 0:
                V2 = vp * v2[(t >= seg["pre"][0]) & (t <= seg["pre"][1])].mean() / float(P["pre_pulse_amplitude_V"])   # nominal, scaled
            R = R_of(V2, V1, 0.98)
            Rs[lab] = R
            print(f"     {lab}: n = {n}, V_IN = {V2:.3f} V, CH1 = {V1*1e3:.3f} mV, R = {R/1e3:.1f} +- {(R+100)*c1[m].std()/np.sqrt(n)/V1/1e3:.1f} kOhm,"
                  f" voltage across the device = {2*V2*R/(R+100):.2f} V")
        if clip > 0:
            mp, mq = (t >= seg["pulse"][0]) & (t <= seg["pulse"][1]), (t >= seg["pre"][0]) & (t <= seg["pre"][1])
            print(f"     CH1 ratio pulse / pre-pulse = {v1[mp].mean()/v1[mq].mean():.2f}, entered amplitudes {vp/float(P['pre_pulse_amplitude_V']):.2f}")
        m = (t > -0.15) & (t < 2.75)
        axs[0, k].plot(t[m], v2[m], "-", color=INK, lw=0.9)
        axs[0, k].set_title(f"{'ab'[k]}) {dev}: {vp:.1f} V $\\times$ {P['pulse_length_samples']} samples", fontweight="bold")
        if clip > 0:
            axs[0, k].axhline(vp, color=MUTED, ls=":", lw=0.8)
            axs[0, k].text(0.62, vp - 0.15, "entered amplitude (CH2 clipped)", fontsize=7, va="top")
            axs[0, k].set_ylim(-0.3, 5.0)
        # CH1 expected for a constant resistance equal to the value before the pulse
        vin = v2.copy()
        if clip > 0:
            vin[c2 >= c2.max() - 1e-6] = vp
        axs[1, k].plot(t[m], 0.98 * vin[m] * 100 / (Rs["pre"] + 100) * 1e3, "-", color=ORANGE, lw=1.6,
                       label=rf"constant $R={Rs['pre']/1e3:.0f}\,\mathrm{{k\Omega}}$")
        axs[1, k].plot(t[m], v1[m] * 1e3, "-", color=BLUE, lw=0.7, label="CH1 measured")
        axs[1, k].axhline(0, color=INK, lw=0.5)
        axs[1, k].set_xlabel(r"$t$ ($\mu$s)"); axs[1, k].legend(loc="upper right")
    axs[0, 0].set_ylabel(r"$V_\mathrm{IN}$ (V)"); axs[1, 0].set_ylabel(r"$V_\mathrm{TRANS}$ (mV)")
    fig.tight_layout(w_pad=1.5, h_pad=0.6)
    save(fig, "fig_t4_vo2.pdf")


def task4_supervisor():
    print("\nTASK 4: data set of the supervisor (chip4, device '2p2', 22 Oct 2026)")
    # the folder with the supervisor's files has been moved/renamed, so search for the files themselves
    files = sorted(glob.glob(os.path.join(DATA, "**", "chip4_2p2_*.txt"), recursive=True))
    if not files:
        raise SystemExit("supervisor's data (chip4_2p2_*.txt) not found below " + DATA)
    get = lambda key: [f for f in files if key in f][0]
    fig, axs = plt.subplots(1, 3, figsize=(W, 2.0), gridspec_kw=dict(width_ratios=[1, 1.25, 0.95]))

    # a) the set transition during the programming pulse
    for key, col, mk, lab in (("11_49_46", MUTED, "o", "4 V pulse"), ("11_52_29", RED, "s", "5 V pulse")):
        P, t, c2, c1 = read_pulse(get(key))
        eta = float(P["analysis_throughput"])
        v2, v1, *_ = zeroed(t, c2, c1)
        flat = np.where(v2 > 0.97 * np.max(v2))[0]
        m = (t >= t[flat[0]]) & (t <= t[flat[-1]])
        if key == "11_49_46":
            m &= t < t[flat[-1]]                      # last point is already on the falling edge
        R = R_of(v2[m], v1[m], eta)
        axs[0].plot((t[m] - t[flat[0]]) * 1e3, R / 1e3, "-" + mk, color=col, ms=2.5, mfc="none", mew=0.7, lw=0.8, label=lab)
        print(f"  {key}: pulse {P['pulse_amplitude_V']} V x {P['pulse_length_samples']}, plateau {t[flat[0]]*1e3:.0f}-{t[flat[-1]]*1e3:.0f} ns;"
              f" R on the plateau (kOhm): {np.round(R/1e3,1).tolist()}")
        pre = (t > 0.04) & (t < 0.10)
        print(f"        R before the pulse ({P['pre_pulse_amplitude_V']} V) = {R_of(v2[pre].mean(), v1[pre].mean(), eta)/1e3:.1f} kOhm")
    axs[0].set_xlabel(r"time on the pulse plateau (ns)"); axs[0].set_ylabel(r"$R$ (k$\Omega$)")
    axs[0].set_ylim(0, 40); axs[0].legend(loc="upper right")

    # b), c) relaxation at different readout levels (pulse 5 V x 4 samples)
    sel = [f for f in files if ("ToProcess" in f or "bestdata" in f)]
    shots = {}
    for f in sel:
        P, t, c2, c1 = read_pulse(f)
        if float(P["ch1_range_V"]) < 0.16:
            continue
        shots[float(P["after_pulse_amplitude_V"])] = (P, t, c2, c1)      # identical duplicates collapse
    levels = sorted(shots)
    cmap = plt.get_cmap("Blues")
    table = []
    for n, ro in enumerate(levels):
        P, t, c2, c1 = shots[ro]
        eta = float(P["analysis_throughput"])
        v2, v1, *_ = zeroed(t, c2, c1)
        pa = float(P["pulse_amplitude_V"])
        hi = np.where(v2 > (pa + ro) / 2)[0]
        t_end = t[hi[-1]]                                   # end of the programming pulse (half-height)
        t_stop = t_end + 60 / 30 - 0.08                     # end of the readout segment
        R = R_of(smooth(v2, 5), smooth(v1, 5), eta)         # 50 ns moving average
        m = (t > t_end + 0.03) & (t < t_stop)
        tr, Rr = t[m] - t_end, R[m]
        Rend = np.median(Rr[tr > tr[-1] - 0.4])
        imin = int(np.argmin(Rr[:40])); Rmin = Rr[imin]
        L0, L1 = np.log10(Rmin), np.log10(Rend)
        tq = []
        for fr in (0.5, 0.9):
            k = np.where((np.log10(Rr) >= L0 + fr * (L1 - L0)) & (np.arange(len(Rr)) > imin))[0]
            tq.append(tr[k[0]] * 1e3)
        pre = (t > 0.04) & (t < 0.10)
        Rpre = R_of(v2[pre].mean(), v1[pre].mean(), eta)
        table.append((ro, Rpre, Rmin, Rend, tq[0], tq[1]))
        if ro in (0.6, 0.9, 1.2, 1.5, 1.85, 2.0):
            mm = (t > t_end - 0.16) & (t < t_stop)
            axs[1].plot((t[mm] - t_end) * 1e3, R[mm] / 1e3, "-", color=cmap(0.35 + 0.65 * n / (len(levels) - 1)), lw=1.0,
                        label=f"{ro:.2f} V".replace("0 V", " V") if ro not in (1.85,) else "1.85 V")
    print("  readout (V) | R before pulse | R min | R end (kOhm) | t50, t90 (ns)")
    for r in table:
        print(f"     {r[0]:.2f} | {r[1]/1e3:.1f} | {r[2]/1e3:.1f} | {r[3]/1e3:.1f} | {r[4]:.0f}, {r[5]:.0f}")
    tb = np.array(table)
    print(f"  R end: {tb[:,3].mean()/1e3:.1f} +- {tb[:,3].std(ddof=1)/1e3:.1f} kOhm; R min: {tb[:,2].min()/1e3:.1f} .. {tb[:,2].max()/1e3:.1f} kOhm;"
          f" t50 for readout <= 1.0 V: {tb[tb[:,0]<=1.0,4].mean():.0f} +- {tb[tb[:,0]<=1.0,4].std(ddof=1):.0f} ns")
    axs[1].axvspan(-133, 0, color="#f3e3c4", lw=0)
    axs[1].set_xlim(-160, 1900); axs[1].set_ylim(0, 92)
    axs[1].set_xlabel(r"time after the pulse (ns)"); axs[1].set_ylabel(r"$R$ (k$\Omega$)")
    axs[1].legend(loc="upper right", title="readout level", title_fontsize=7, ncol=3, columnspacing=0.8, handlelength=1.0, handletextpad=0.4)
    axs[2].semilogy(tb[:, 0], tb[:, 4], "-o", color=BLUE, ms=3.5, label=r"$t_{50}$")
    axs[2].semilogy(tb[:, 0], tb[:, 5], "--s", color=ORANGE, ms=3.5, mfc="none", label=r"$t_{90}$")
    axs[2].set_xlabel(r"readout level (V)"); axs[2].set_ylabel(r"recovery time (ns)"); axs[2].legend(loc="upper left")
    axs[2].set_ylim(30, 3000); axs[2].set_xticks([0.6, 1.0, 1.5, 2.0])
    for ax, l in zip(axs, "abc"):
        panel(ax, l)
    fig.tight_layout(w_pad=1.0)
    save(fig, "fig_t4_relaxation.pdf")


# ----------------------------------------------------------------------------------------------
#  Task 5 (design only)
# ----------------------------------------------------------------------------------------------
def task5(d, p):
    print("\nTASK 5 (design from the Task 2 data)")
    Vs, Vr, Is, Ir = p["Vset"], p["Vreset"], p["Iset"], p["Ireset"]
    print(f"  V_set {Vs:.2f} V, I_set {Is*1e3:.3f} mA, V_reset {Vr:.2f} V, I_reset {Ir*1e3:.3f} mA;"
          f" minimum R_S = {(Vs-Vr)/(Ir-Is)/1e3:.2f} kOhm")
    for Rs in (4.7e3, 10e3, 22e3):
        lo, hi = Vs + Is * Rs, Vr + Ir * Rs
        V0 = 4.0 if Rs == 10e3 else None
        extra = ""
        if V0:
            extra = f"; V0 = 4 V, C = 1 nF: T ~ R_S C ln((V0-Vr)/(V0-Vs)) = {Rs*1e-9*np.log((V0-Vr)/(V0-Vs))*1e6:.1f} us"
        print(f"   R_S = {Rs/1e3:.1f} kOhm: {lo:.2f} V < V0 < {hi:.2f} V{extra}")
    fig, ax = plt.subplots(figsize=(3.5, 1.8))
    plot_branches(ax, d[:, 4], d[:, 5] * 1e3, 0.2, jumps=False, ls="-", color=RED, lw=1.2, label=r"R5C5, measured $I(V_\mathrm{bias})$")
    x = np.array([0, 4.0])
    for Rs, col, ls in ((2.17e3, MUTED, ":"), (10e3, BLUE, "--")):
        ax.plot(x, (4.0 - x) / Rs * 1e3, ls, color=col, lw=1.0, label=rf"load line, $R_S={Rs/1e3:g}\,\mathrm{{k\Omega}}$")
    ax.set_xlim(0, 4.1); ax.set_ylim(-0.05, 2.0)
    ax.set_xlabel(r"$V_\mathrm{bias}$ (V)"); ax.set_ylabel(r"$I$ (mA)"); ax.legend(loc="upper right")
    fig.tight_layout()
    save(fig, "fig_t5_loadline.pdf")


if __name__ == "__main__":
    task1()
    d5, par = task2()
    task3()
    task4_probe()
    task4_vo2()
    task4_supervisor()
    task5(d5, par)
