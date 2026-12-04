"""
run_dc.py (G3a) -- calibrate the electro-thermal model on the DC data of R5C5 and compare the simulated
quasi-static I(V) loop (RS = 2.17 kOhm, myDAQ staircase 0 -> 4 -> 0 V in 0.05 V steps) with the measurement.

Run from any folder:  /Users/killercookie/neuro_venv/bin/python run_dc.py
Writes figures/G3a/G3a_dc_loop.{pdf,png} and simulations/G3a/results/dc.json
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo2model as vm                                       # noqa: E402
from common import plt, save, dump, staircase, sweep_points, BLACK, ORANGE, BLUE, VERMIL, SKY, GREEN  # noqa

rt = vm.fit_rt()
lrs = vm.fit_lrs()
SCALE = 52e3 / vm.R_ins(rt, vm.T0_ROOM)       # Task 2 device: 52 kOhm at room temperature (Task 3 fit gives 60)
VD = np.r_[np.arange(0, 4.0001, 0.05), np.arange(3.95, -0.0001, -0.05)]
TAU = 0.4e-6                                 # any tau << hold gives the quasi-static loop
HOLD = 15 * TAU
NST = len(VD)


def run(mode, Rth, Rth_on=None, Vh=0.27, Ron=20.0):
    dev = vm.Device(rt, mode=mode, Rth=Rth, Rth_on=Rth_on, tau_th=TAU, scale=SCALE, Vh=Vh, Ron=Ron)
    out = vm.simulate(dev, 0.0, vm.RS_DC, 0.0, NST * HOLD, dt=TAU / 25, Cp=100e-12,
                      V0_of_t=staircase(VD, HOLD), record_every=5)
    return out


def set_reset(p, j=None):
    """read set/reset like the lab report: bias and current of the last point before each jump"""
    s = p["s"] if j is None else p["s"][:, j]
    V = p["V"] if j is None else p["V"][:, j]
    I = p["Is"] if j is None else p["Is"][:, j]
    up = np.where((s[:-1] < 0.5) & (s[1:] >= 0.5))[0]
    dn = np.where((s[:-1] >= 0.5) & (s[1:] < 0.5))[0]
    r = {}
    if len(up):
        i = up[0]; r.update(Vset=V[i], Iset=I[i], Rset=V[i] / I[i], Vd_set=VD[i])
    if len(dn):
        i = dn[0]; r.update(Vreset=V[i], Ireset=I[i], Vd_reset=VD[i])
    return r


def main():
    res = {"rt_fit": rt, "lrs_fit": lrs, "scale": SCALE}
    print("R(T) fit:", {k: round(float(v), 4) for k, v in rt.items()})
    print("LRS fit V = Vh + Ron I:", {k: round(float(v), 4) for k, v in lrs.items()})
    print(f"1/a at 22 C: {1/vm.alpha_ins(rt, 22):.1f} K (NOT the set temperature rise: see checker note, the model sets at T_on)")
    # checker G3a: fold (runaway) condition with the series resistor, a(T) dT (R-RS)/(R+RS) = 1, evaluated at T_on
    Ton = rt["Tc_heat"]; Ron_ = SCALE * vm.R_ins(rt, Ton)
    print(f"fold factor at T_on: a(T_on)*(T_on-T0)*(R-RS)/(R+RS) = "
          f"{vm.alpha_ins(rt, Ton)*(Ton-vm.T0_ROOM)*(Ron_-vm.RS_DC)/(Ron_+vm.RS_DC):.2f} (<1: no runaway before T_on);"
          f" uniform R_I(T_on) = {Ron_/1e3:.1f} kOhm")

    # 1) scan Rth (HRS) for both variants: which value reproduces V_set = 2.79 V?
    grid = np.arange(70e3, 160e3 + 1, 10e3)
    scan = {}
    for mode in ("thermal", "filament"):
        P = sweep_points(run(mode, grid, Rth_on=grid), NST, HOLD)
        vs = []
        for j in range(len(grid)):
            r = set_reset(P, j)
            vs.append(r.get("Vset", np.nan))
            print(f"  {mode:8s} Rth = {grid[j]/1e3:5.0f} K/mW: " + ", ".join(f"{k} {v:.3g}" for k, v in r.items()))
        scan[mode] = np.array(vs)
    # interpolate Rth for V_set = 2.79 V +- 0.09 V (V_set falls with Rth)
    cal = {}
    for mode in scan:
        v = scan[mode]
        f = lambda target: float(np.interp(target, v[::-1], grid[::-1]))
        cal[mode] = (f(vm.VSET_MEAS), f(vm.VSET_MEAS + 0.09), f(vm.VSET_MEAS - 0.09))
        print(f"  {mode}: Rth for V_set = 2.79 V: {cal[mode][0]/1e3:.0f} K/mW (range {cal[mode][1]/1e3:.0f}-{cal[mode][2]/1e3:.0f})")
    res["Rth_scan"] = {"grid": grid, **scan}
    res["Rth_cal"] = cal

    # 2) LRS thermal resistance from the reset point: P_reset = (T_off - T0)/Rth_on
    P_reset = vm.VRESET_MEAS * vm.IRESET_MEAS
    Rth_on = (rt["Tc_cool"] - vm.T0_ROOM) / P_reset
    print(f"  P_reset = {P_reset*1e3:.3f} mW -> Rth_on = {Rth_on/1e3:.0f} K/mW")
    res["Rth_on"] = Rth_on
    res["Rth_brief"] = vm.RTH_BRIEF

    # 3) final runs: A (thermal, Rth calibrated), B1 (filament, one Rth), B2 (filament, Rth_on from reset),
    #    and the brief's Rth = 143 K/mW for reference
    RA, RB = cal["thermal"][0], cal["filament"][0]
    runs = {"A": ("thermal", RA, None), "B1": ("filament", RB, RB), "B2": ("filament", RB, Rth_on),
            "B_brief": ("filament", vm.RTH_BRIEF, vm.RTH_BRIEF)}
    sims = {}
    for key, (mode, r1, r2) in runs.items():
        P = sweep_points(run(mode, r1, Rth_on=r2), NST, HOLD)
        sims[key] = P
        sr = set_reset(P)
        k4 = int(np.argmax(VD))
        sr.update(V_at4=P["V"][k4], I_at4=P["Is"][k4], T_at4=P["T"][k4])
        m = (VD[:k4] <= 1.8) & (VD[:k4] >= 1.75)
        sr["R_at_1p8V"] = float(P["V"][:k4][m][0] / P["Is"][:k4][m][0])
        res["final_" + key] = sr
        print(f"  {key}: " + ", ".join(f"{k} {v:.4g}" for k, v in sr.items()))
    # measured R at V_drive = 1.8 V (first loop) for the low-bias heating check
    d = vm.load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    k = int(np.argmin(np.abs(d[:, 1] - 1.8)))
    res["R_meas_1p8V"] = d[k, 4] / (d[k, 5] - vm.I0_OFFSET)
    print(f"  measured R at V_drive = 1.8 V: {res['R_meas_1p8V']/1e3:.1f} kOhm")
    dump("dc", res)

    # ---- figure: a) R(T) fit, b) I(V) loop, c) R(V) in the HRS ---------------------------------------
    T, R, heat = vm.load_rt()
    fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.0), gridspec_kw=dict(width_ratios=[1, 1.15, 1]))
    Tg = np.linspace(22, 66, 400)
    ax[0].semilogy(T[heat], R[heat], "o", ms=2.5, mfc="none", color=VERMIL, alpha=0.6, label="heating (data)")
    ax[0].semilogy(T[~heat], R[~heat], "s", ms=2.5, mfc="none", color=BLUE, alpha=0.6, label="cooling (data)")
    for lab, col, ls in (("heat", VERMIL, "-"), ("cool", BLUE, "--")):
        x = vm.logistic(Tg, rt[f"Tc_{lab}"], rt[f"w_{lab}"])
        ax[0].semilogy(Tg, np.exp((1 - x) * np.log(vm.R_ins(rt, Tg)) + x * np.log(rt["RM"])), ls, color=BLACK,
                       lw=1.3, label=f"model, {lab}ing" if lab == "heat" else "model, cooling")
    ax[0].set_xlabel("stage temperature T (°C)"); ax[0].set_ylabel(r"R ($\Omega$)")
    ax[0].legend(loc="lower left", fontsize=9.5)
    ax[0].text(0.03, 0.97, "a", transform=ax[0].transAxes, fontweight="bold", va="top")

    for f, lab in (("task_2_switch_sweep_r5c5.txt", "measured, loop 1"), ("task_2_switch_sweep_r5c5_3cyc.txt", "measured, loops 2-4")):
        d = vm.load_iv("task_2_measurement/" + f)
        ax[1].plot(d[:, 4], d[:, 5] * 1e3, "o", ms=3, mfc="none", color="#999999" if "2-4" in lab else BLACK,
                   label=lab, zorder=1)
    sty = {"A": (VERMIL, "-", "A: single node, no filament"), "B2": (BLUE, "--", "B2: filament, two R$_{th}$"),
           "B1": (GREEN, ":", "B1: filament, one R$_{th}$")}
    for key, (col, ls, lab) in sty.items():
        P = sims[key]
        if key == "B2":          # stable loop: line, broken at the jumps
            V, I = P["V"].copy(), P["Is"] * 1e3
            j = np.where(np.abs(np.diff(I)) > 0.2)[0] + 1
            ax[1].plot(np.insert(V, j, np.nan), np.insert(I, j, np.nan), ls, color=col, lw=2.0, label=lab, zorder=3)
        else:                    # these variants oscillate in the LRS: show the sampled points only
            ax[1].plot(P["V"], P["Is"] * 1e3, "x" if key == "A" else "+", ms=5, color=col,
                       label=lab + " (no stable LRS)", zorder=2)
    ax[1].set_xlabel(r"device voltage V$_{bias}$ (V)"); ax[1].set_ylabel("I (mA)")
    ax[1].set_xlim(-0.05, 3.6); ax[1].set_ylim(-0.05, 2.6); ax[1].legend(loc="upper right", fontsize=9)
    ax[1].text(0.03, 0.97, "b", transform=ax[1].transAxes, fontweight="bold", va="top")

    d = vm.load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    k4 = int(np.argmax(d[:, 1])); m = (d[:k4, 5] < 3e-4) & (d[:k4, 4] > 0.1)
    ax[2].plot(d[:k4][m, 4], d[:k4][m, 4] / (d[:k4][m, 5] - vm.I0_OFFSET) / 1e3, "o", ms=3.5, mfc="none",
               color=BLACK, label="measured, loop 1 (up)")
    # loops 2-4 (checker G3a: loop 1 alone shows two discrete jumps; the later loops are smooth)
    d3 = vm.load_iv("task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt")
    up3 = np.r_[True, np.diff(d3[:, 1]) > 0]
    m3 = up3 & (d3[:, 5] < 3e-4) & (d3[:, 4] > 0.1)
    ax[2].plot(d3[m3, 4], d3[m3, 4] / (d3[m3, 5] - vm.I0_OFFSET) / 1e3, "s", ms=2.5, mfc="none",
               color="#999999", label="measured, loops 2-4 (up)")
    for key, (col, ls, lab) in sty.items():
        P = sims[key]; k4s = int(np.argmax(VD))
        # first point where the state leaves the HRS (x > 0.05 also catches variant A's partial switching)
        first = int(np.argmax(P["s"][:k4s] > 0.05)) if (P["s"][:k4s] > 0.05).any() else k4s
        mm = (np.arange(k4s) < first) & (P["V"][:k4s] > 0.1) & (P["s"][:k4s] < 0.05)
        # keep the descending HRS branch only (variant A partly switches and recovers before its set)
        Rv = np.where(mm, P["V"][:k4s] / np.where(mm, P["Is"][:k4s], 1.0), np.inf)
        mm &= np.arange(k4s) <= int(np.argmin(Rv))
        ax[2].plot(P["V"][:k4s][mm], P["V"][:k4s][mm] / P["Is"][:k4s][mm] / 1e3, ls, color=col, lw=1.8, label=lab.split(":")[0])
    ax[2].set_xlabel(r"device voltage V$_{bias}$ (V)"); ax[2].set_ylabel(r"HRS resistance V/I (k$\Omega$)")
    ax[2].set_ylim(10, 56); ax[2].legend(loc="lower left", fontsize=9.5)
    ax[2].text(0.03, 0.97, "c", transform=ax[2].transAxes, fontweight="bold", va="top")
    fig.tight_layout(w_pad=1.5)
    save(fig, "G3a_dc_loop")


if __name__ == "__main__":
    main()
