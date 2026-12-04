"""Requested figure oscillator_waveform_sim (REQUESTS.json): the Task 5 relaxation oscillator that was NOT measured,
simulated from the measured I(V) loops of R5C5.  Own implementation of the two-state model of the checked chapters
G3a / G3c (Research/simulations/G3a/run_osc.py, G3c/vo2dev.py), with every device parameter taken from the raw data:

  insulating state (HRS): device current = measured up-branch I(V_bias) of the loop (binned median, interpolated;
                          no extrapolation: the device sets exactly at the end of the measured branch)
  set:                    when the node voltage reaches V_set (the last measured HRS point of the loop)
  metallic state (LRS):   V = V_H + r_on I, V_H = lowest measured LRS bias, r_on chosen so that the device leaves the
                          LRS at the measured reset point (V_reset, I_reset): r_on = (V_reset - V_H) / I_reset
  reset:                  when the node falls to V_reset; switching instantaneous, no dead time
  circuit:                V0 -> R_S -> node (device parallel to C [+ parasitic C_p]) -> ground

    /Users/killercookie/neuro_venv/bin/python figs_requested_oscillator.py
"""
import numpy as np
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

import data as D
from style import INK, SLATE, LINE, HOT, COLD, GREEN, fig, save, arrow, update_assets, plt

SCRIPT = "Presentation/build/figures/figs_requested_oscillator.py"
ENTRIES = []
V0, RS, C = 4.0, 10e3, 1e-9
CP_G3A = 100e-12                 # parasitic cable capacitance assumed in G3a (params.py CP)
BIN = 0.05                       # V, bin width for the measured leak


# ------------------------------------------------------------------ device from the data
def leak_branch(loops):
    """binned median of the HRS up-branches (V, I) of the given loops, up to each loop's set point"""
    V = np.concatenate([l["V"][:l["i_set"] + 1] for l in loops])
    I = np.concatenate([l["I"][:l["i_set"] + 1] for l in loops]) - D.I0
    edges = np.arange(0, V.max() + BIN, BIN)
    k = np.digitize(V, edges)
    Vb = np.array([np.median(V[k == j]) for j in np.unique(k)])
    Ib = np.array([np.median(I[k == j]) for j in np.unique(k)])
    Vb = np.concatenate([[0.0], Vb]); Ib = np.concatenate([[0.0], np.maximum(Ib, 0)])
    o = np.argsort(Vb)
    return Vb[o], Ib[o]


def device(loops, Vset, Vreset, Ireset):
    Vb, Ib = leak_branch(loops)
    VH = min(l["V"][l["i_set"] + 1:l["i_res"] + 1].min() for l in D.loops())
    return dict(Vb=Vb, Ib=Ib, Vset=Vset, Vreset=Vreset, Ireset=Ireset, VH=VH, ron=(Vreset - VH) / Ireset)


def mean_device():
    st = D.loop_stats()
    return device(D.loops(), st["Vset"], st["Vreset"], st["Ireset"])


def loop_device(l):
    return device([l], l["V_set"], l["V_reset"], l["I_reset"])


# ------------------------------------------------------------------ circuit
def simulate(dev, Ctot, t_end, dt=2e-9):
    """explicit integration of Ctot dV/dt = (V0 - V)/R_S - I_dev; returns t, V, I_dev, state (1 = LRS), set times"""
    n = int(t_end / dt)
    t = np.arange(n) * dt
    V = np.empty(n); I = np.empty(n); S = np.zeros(n, bool)
    v, lrs, sets = 0.0, False, []
    for i in range(n):
        if lrs:
            idev = (v - dev["VH"]) / dev["ron"]
        else:
            idev = np.interp(v, dev["Vb"], dev["Ib"])
        V[i], I[i], S[i] = v, idev, lrs
        if lrs and v <= dev["Vreset"]:
            lrs = False
        elif not lrs and v >= dev["Vset"]:
            lrs = True; sets.append(t[i])
            continue                                   # switch first, the discharge starts with the next step
        if lrs:                                        # exact step of the linear LRS node equation
            g = 1 / RS + 1 / dev["ron"]
            vinf = (V0 / RS + dev["VH"] / dev["ron"]) / g
            v = vinf + (v - vinf) * np.exp(-g * dt / Ctot)
        else:
            v += dt * ((V0 - v) / RS - idev) / Ctot
    return t, V, I, S, np.array(sets)


def period(dev, Ctot):
    """steady period from the interval between the 3rd and 4th set (the first charge starts at 0 V)"""
    T_an = RS * Ctot * np.log(V0 / (V0 - dev["Vset"])) * 3        # generous end time
    _, _, _, _, sets = simulate(dev, Ctot, 6 * T_an, dt=4e-9)
    if len(sets) < 4:
        return np.inf
    return float(np.diff(sets[1:]).mean())


def thevenin_ok(dev):
    """the node reaches V_set only if the load line stays above the leak everywhere below V_set"""
    v = np.linspace(0, dev["Vset"], 500)
    return bool(np.all((V0 - v) / RS > np.interp(v, dev["Vb"], dev["Ib"])))


# ------------------------------------------------------------------ figure
def fig_oscillator_waveform():
    dev = mean_device()
    T1 = period(dev, C)                      # main curve: C = 1 nF (G3c)
    T11 = period(dev, C + CP_G3A)            # with the 100 pF parasitic of G3a
    per_loop = []
    for k, l in enumerate(D.loops()):
        d = loop_device(l)
        per_loop.append((k + 1, d["Vset"], thevenin_ok(d), 1 / period(d, C), 1 / period(d, C + CP_G3A)))
    f_main, f_cp = 1 / T1, 1 / T11
    f_loops = np.array([[p[3], p[4]] for p in per_loop])
    f_lo, f_hi = f_loops.min(), f_loops.max()
    T_report = D.osc_period()
    print(f"  mean loop: V_set {dev['Vset']:.3f} V, V_reset {dev['Vreset']:.3f} V, I_reset {dev['Ireset']*1e3:.3f} mA,"
          f" V_H {dev['VH']:.3f} V, r_on {dev['ron']:.0f} Ohm")
    print(f"  T = {T1*1e6:.2f} us, f = {f_main/1e3:.1f} kHz (C = 1 nF); {T11*1e6:.2f} us, {f_cp/1e3:.1f} kHz (1.1 nF)")
    for p in per_loop:
        print(f"  loop {p[0]}: V_set {p[1]:.3f} V, reaches V_set {p[2]}, f = {p[3]/1e3:.1f} kHz (1 nF), {p[4]/1e3:.1f} kHz (1.1 nF)")

    CD = C + CP_G3A                          # drawn: 1 nF plus the 100 pF parasitic of G3a
    t, V, I, S, sets = simulate(dev, CD, 62e-6)
    tus = t * 1e6
    # discharge details for the entry
    k = int(np.searchsorted(t, sets[1]))
    seg = S[k + 1:k + 2000]
    t_dis = (seg.argmin() + 1) * (t[1] - t[0]) if (~seg).any() else np.nan
    I_peak = I[S].max()
    print(f"  discharge {t_dis*1e6:.2f} us, peak current {I_peak*1e3:.1f} mA, first set at {sets[0]*1e6:.1f} us")

    f = fig("half")
    gs = f.add_gridspec(2, 1, height_ratios=[2, 1], hspace=0.12)
    ax = f.add_subplot(gs[0]); bx = f.add_subplot(gs[1], sharex=ax)
    # voltage: charging (HRS) in Cold, discharging (LRS) in Hot
    Vh = np.where(~S, V, np.nan); Vl = np.where(S | np.r_[S[1:], False], V, np.nan)
    ax.plot(tus, Vh, color=COLD, lw=2.2, solid_capstyle="round", zorder=3)
    ax.plot(tus, Vl, color=HOT, lw=2.2, zorder=4)
    ax.axhline(dev["Vset"], color=HOT, ls="--", lw=1.4, zorder=2)
    ax.axhline(dev["Vreset"], color=COLD, ls="--", lw=1.4, zorder=2)
    ax.set_xlim(0, 62); ax.set_ylim(-0.8, 5.35)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_ylabel("Voltage on the\n" + r"device, $V_\mathrm{bias}$ (V)")
    plt.setp(ax.get_xticklabels(), visible=False)
    ax.text(0.6, dev["Vset"] + 0.07, rf"$V_\mathrm{{set}}$ = {dev['Vset']:.2f} V", color=HOT, ha="left", va="bottom",
            fontsize=13, fontweight="semibold")
    ax.text(61.6, dev["Vreset"] - 0.08, rf"$V_\mathrm{{reset}}$ = {dev['Vreset']:.2f} V", color=COLD, ha="right",
            va="top", fontsize=13, fontweight="semibold")
    # one period, between the 2nd and 3rd set
    a, b = sets[1] * 1e6, sets[2] * 1e6
    ya = 3.35
    for x in (a, b):
        ax.plot([x, x], [dev["Vset"] + 0.05, ya + 0.12], color=INK, lw=1.0, zorder=2)
    arrow(ax, (a, ya), (b, ya), color=INK, lw=1.6, style="<|-|>", ms=12)
    ax.text(61.6, ya + 0.10, rf"$T$ ≈ {T1*1e6:.1f}–{T11*1e6:.1f} µs,  $f$ ≈ {f_cp/1e3:.0f}–{f_main/1e3:.0f} kHz", ha="right", va="bottom",
            fontsize=13, color=INK, fontweight="semibold")
    ax.text(0.6, 5.3, "simulated from our measured loop: not measured", ha="left", va="top", fontsize=13,
            color=SLATE, style="italic")
    ax.text(0.6, 4.75, rf"$V_\mathrm{{0}}$ = {V0:.0f} V,  $R_\mathrm{{S}}$ = {RS/1e3:.0f} kΩ,  $C$ = {C*1e9:.0f} nF + {CP_G3A*1e9:.1f} nF cable",
            ha="left", va="top", fontsize=13, color=SLATE)
    # current through the device, log axis
    bx.semilogy(tus, np.where(~S, I, np.nan) * 1e3, color=COLD, lw=2.2)
    bx.semilogy(tus, np.where(S | np.r_[S[1:], False], I, np.nan) * 1e3, color=HOT, lw=2.2)
    bx.set_ylim(5e-3, 500)
    bx.yaxis.set_major_locator(LogLocator(base=10, numticks=6))
    bx.yaxis.set_minor_formatter(NullFormatter())
    bx.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:g}"))
    bx.set_ylabel("Device\n" + r"current, $I$ (mA)")
    bx.set_xlabel(r"Time, $t$ (µs)")
    f.align_ylabels([ax, bx])
    I_meas = max(l["I"].max() for l in D.loops())          # largest current of the four measured loops
    bx.axhline(I_meas * 1e3, color=SLATE, ls=":", lw=1.4)
    bx.text(20.6, I_meas * 1e3 * 1.35, f"we measured\nup to {I_meas*1e3:.1f} mA", ha="left", va="bottom", fontsize=13, color=SLATE)
    save(f, "oscillator_waveform_sim")

    nums = {
        "f annotated": f"{f_cp/1e3:.0f}-{f_main/1e3:.0f} kHz, T = {T1*1e6:.1f}-{T11*1e6:.1f} us (mean loop; C + C_p = 1.1 nF drawn, 1.0 nF without the assumed parasitic)",
        "f, C + C_p = 1.1 nF (drawn curve; C_p = 100 pF assumed as in G3a)": f"{f_cp/1e3:.1f} kHz, T = {T11*1e6:.1f} us",
        "f, C = 1.0 nF (no parasitic, as G3c)": f"{f_main/1e3:.1f} kHz, T = {T1*1e6:.1f} us",
        "f range over the V_set drift (not drawn)": f"{f_lo/1e3:.0f}-{f_hi/1e3:.0f} kHz (each of the 4 loops with its own HRS branch, V_set, reset point;"
                   " C = 1.0 and 1.1 nF)",
        "f per loop (1 nF / 1.1 nF)": "; ".join(f"loop {p[0]} (V_set {p[1]:.2f} V): {p[3]/1e3:.0f} / {p[4]/1e3:.0f} kHz"
                                                 for p in per_loop),
        "checked chapters": "G3a 53 kHz (1.1 nF, thermal model), G3b 61 kHz (constant 40 kOhm HRS), G3c 60 kHz "
                            "(1 nF, fitted leak); all inside the 42-70 kHz drift range, G3a 2 kHz below the annotated 55-61 kHz",
        "V_set / V_reset drawn": f"{dev['Vset']:.2f} V / {dev['Vreset']:.2f} V (mean of 4 loops)",
        "LRS model": f"V_H = {dev['VH']:.2f} V + r_on I, r_on = {dev['ron']:.0f} Ohm (from the measured reset point "
                     f"{dev['Vreset']:.2f} V, {dev['Ireset']*1e3:.2f} mA)",
        "discharge time": f"{t_dis*1e6:.2f} us",
        "peak current of the model": f"{I_peak*1e3:.0f} mA (never measured: the largest measured current is "
                                     f"{I_meas*1e3:.1f} mA, "
                                     "myDAQ limit 2 mA; the spike height is a model output, not a prediction)",
        "lab report estimate (HRS current neglected)": f"{T_report*1e6:.1f} us, i.e. about {1/T_report/1e3:.0f} kHz",
    }
    for lab, fv in (("1.0 nF", f_main), ("1.1 nF", f_cp)):
        if not 50e3 <= fv <= 60e3:
            nums[f"note ({lab})"] = f"{fv/1e3:.1f} kHz lies outside 50-60 kHz"
    ENTRIES.append(dict(
        file="oscillator_waveform_sim.png", kind="data", size="half",
        shows="SIMULATION, not a measurement: the Task 5 relaxation oscillator (V0 = 4 V, R_S = 10 kOhm, C = 1 nF) "
              "built from the measured I(V) loop of R5C5 (measured HRS branch as the leak, set at V_set, LRS clamp, "
              "reset at the measured reset point); the voltage on the device charges slowly in the HRS and drops "
              "within a fraction of a microsecond in the LRS, with current spikes through the device.",
        quantities=["V_bias: voltage on the device node (V)", "t: time (us)", "I: current through the device (mA)",
                    "V_set, V_reset: measured set and reset voltages of R5C5 (V)", "T, f: period (us) and frequency (kHz)",
                    "V0: supply voltage, R_S: series resistor, C: capacitor parallel to the device"],
        numbers=nums,
        source="simulation from own data: task_2_measurement/task_2_switch_sweep_r5c5.txt and "
               "task_2_switch_sweep_r5c5_3cyc.txt; model of chapters G3a/G3c (checked, Research/notes/G3a_check.md, "
               "G3c_check.md)",
        verified="checked chapters G3a, G3b, G3c; frequency recomputed here with own code",
        script=SCRIPT))


if __name__ == "__main__":
    D.check_against_report()
    fig_oscillator_waveform()
    update_assets(ENTRIES)
