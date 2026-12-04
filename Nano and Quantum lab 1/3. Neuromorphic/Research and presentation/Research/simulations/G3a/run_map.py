"""
run_map.py (G3a) -- oscillation window of the predicted Task 5 circuit in the (V0, RS) plane, C = 1 nF,
compared with the load-line limits of the lab report; frequency versus V0 at RS = 10 kOhm for both variants.

Run from any folder: /Users/killercookie/neuro_venv/bin/python run_map.py
"""
import os
import sys
import time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo2model as vm                     # noqa: E402
import params as pp                       # noqa: E402
from common import plt, save, dump, BLACK, BLUE, VERMIL, GREEN, ORANGE  # noqa: E402

HRS = vm.fit_hrs()
C = 1e-9


def main():
    t0 = time.process_time()
    V0s = np.arange(3.0, 9.01, 0.5)
    RSs = np.array([3.3e3, 4.7e3, 6.8e3, 10e3, 15e3, 22e3])
    VV, RR = np.meshgrid(V0s, RSs)                     # shape (nRS, nV0)
    dev = pp.device(pp.TAU_FAST, V_th=vm.VSET_MEAS, hrs=HRS)
    t_end = 10 * 22e3 * (C + pp.CP)                    # >= ~4 periods for the slowest corner
    o = vm.simulate_adaptive(dev, VV.ravel(), RR.ravel(), C, t_end, Cp=pp.CP, dV_max=0.03, dT_max=0.6,
                             max_steps=80000)
    F = np.full(VV.size, np.nan)
    for j in range(VV.size):
        F[j] = vm.osc_metrics(o, j=j, V0=VV.ravel()[j], skip=1)["f"]
    F = F.reshape(VV.shape)
    print(f"  map: {o['steps']} steps")
    for i, R in enumerate(RSs):
        print(f"   RS = {R/1e3:4.1f} kOhm: " + " ".join("  -  " if not np.isfinite(f) else f"{f/1e3:5.0f}" for f in F[i]))

    # V0 scan at RS = 10 kOhm: B2-V (fast, slow) and B2-T (fast)
    V0l = np.arange(3.0, 9.01, 0.25)
    lines = {}
    for lab, d in (("B2-V fast", pp.device(pp.TAU_FAST, V_th=vm.VSET_MEAS, hrs=HRS)),
                   ("B2-V slow", pp.device(pp.TAU_SLOW, V_th=vm.VSET_MEAS, hrs=HRS)),
                   ("B2-T fast", pp.device(pp.TAU_FAST))):
        te = 12 * 10e3 * (C + pp.CP) + (80e-6 if "slow" in lab else 0)
        oo = vm.simulate_adaptive(d, V0l, 10e3, C, te, Cp=pp.CP, dV_max=0.03, dT_max=0.6, max_steps=80000)
        lines[lab] = np.array([vm.osc_metrics(oo, j=j, V0=V0l[j], skip=1)["f"] for j in range(len(V0l))])
        ok = np.isfinite(lines[lab])
        print(f"  {lab}: oscillates for V0 = {V0l[ok].min() if ok.any() else np.nan:.2f} .. {V0l[ok].max() if ok.any() else np.nan:.2f} V")
    lo, hi = vm.analytic_window(RSs)
    dump("map", dict(V0=V0s, RS=RSs, f=F, V0_line=V0l, lines=lines, analytic_lo=lo, analytic_hi=hi))

    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw=dict(width_ratios=[1.1, 1]))
    dV = 0.25
    ye = np.sqrt(RSs[:-1] * RSs[1:])
    ye = np.r_[RSs[0] ** 2 / ye[0], ye, RSs[-1] ** 2 / ye[-1]] / 1e3          # geometric cell edges (kOhm)
    pc = ax[0].pcolormesh(np.r_[V0s - dV, V0s[-1] + dV], ye, np.ma.masked_invalid(F / 1e3),
                          cmap="viridis", shading="flat")
    cb = fig.colorbar(pc, ax=ax[0]); cb.set_label("frequency (kHz)")
    Rf = np.logspace(np.log10(ye[0] * 1e3), np.log10(ye[-1] * 1e3), 200)
    l1, h1 = vm.analytic_window(Rf)
    ax[0].plot(l1, Rf / 1e3, "--", color=VERMIL, lw=2.4, label="report: lower limit of V$_0$")
    ax[0].plot(h1, Rf / 1e3, ":", color=VERMIL, lw=2.8, label="report: upper limit of V$_0$")
    ax[0].axhline(4.3, color=BLACK, lw=1.2, ls="-.", label=r"report: R$_S$ > 4.3 k$\Omega$")
    ax[0].set_yscale("log"); ax[0].set_yticks(RSs / 1e3); ax[0].set_yticklabels([f"{r/1e3:g}" for r in RSs])
    ax[0].minorticks_off(); ax[0].grid(False)
    ax[0].set_xlabel(r"supply voltage V$_0$ (V)"); ax[0].set_ylabel(r"R$_S$ (k$\Omega$)")
    ax[0].set_xlim(V0s[0] - dV, V0s[-1] + dV); ax[0].set_ylim(ye[0], ye[-1])
    ax[0].legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.0, 0.9))
    ax[0].text(0.02, 0.97, "a", transform=ax[0].transAxes, va="top", fontweight="bold")
    win = (V0l >= vm.analytic_window(10e3)[0] - 0.01) & (V0l <= vm.analytic_window(10e3)[1] + 0.01)
    ax[1].plot(V0l[win], 1 / vm.analytic_period(V0l[win], 10e3, C + pp.CP) / 1e3, "-", color=BLACK, lw=1.3, label="analytic (charging only)")
    for lab, col, mk in (("B2-V fast", BLUE, "o"), ("B2-V slow", VERMIL, "s"), ("B2-T fast", GREEN, "^")):
        ax[1].plot(V0l, lines[lab] / 1e3, mk + "--", color=col, ms=5.5, mfc="none", mew=1.3,
                   label=lab.replace("fast", r"$\tau_{th}$=0.1 µs").replace("slow", r"$\tau_{th}$=10 µs"))
    lo10, hi10 = vm.analytic_window(10e3)
    for v in (lo10, hi10):
        ax[1].axvline(v, color="#777777", ls=":", lw=1)
    ax[1].set_xlabel(r"supply voltage V$_0$ (V)"); ax[1].set_ylabel("frequency (kHz)")
    ax[1].legend(loc="upper left", fontsize=9.5)
    ax[1].text(0.97, 0.35, r"R$_S$ = 10 k$\Omega$, C = 1 nF", transform=ax[1].transAxes, ha="right", fontsize=10.5)
    ax[1].text(0.55, 0.97, "b", transform=ax[1].transAxes, va="top", ha="left", fontweight="bold")
    fig.tight_layout(w_pad=1.5)
    save(fig, "G3a_freq_map")
    print(f"done, CPU {time.process_time()-t0:.0f} s")


if __name__ == "__main__":
    main()
