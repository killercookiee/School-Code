"""
run_osc.py (G3a) -- predicted Task 5 oscillator of R5C5: waveforms, frequency versus C (100 pF - 1 uF),
the thermal upper frequency limit, energy per oscillation, and the sensitivity to the stage temperature.

Two device variants (both calibrated in run_dc.py, parameters in params.py):
  B2-V : measured quasi-static HRS (fit of the Task 2 loops), set when V >= V_set = 2.79 V, LRS = 0.27 V element,
         reset when the switched volume cools below T_IMT(cooling) (thermal node, Rth_LRS = 184 K/mW).
  B2-T : Arrhenius HRS heated through Rth = 83 K/mW, set when T reaches T_IMT(heating) (load-dependent set).
Thermal time constant tau_th = 0.1 us ("fast", like device 2p2) or 10 us ("slow").

Run from any folder: /Users/killercookie/neuro_venv/bin/python run_osc.py      (about 1 min CPU)
"""
import os
import sys
import time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo2model as vm                     # noqa: E402
import params as pp                       # noqa: E402
from common import plt, save, dump, BLACK, ORANGE, SKY, GREEN, BLUE, VERMIL, PURPLE  # noqa: E402

HRS = vm.fit_hrs()
TOL = dict(dV_max=0.02, dT_max=0.5)


def devV(tau, **kw):
    return pp.device(tau, V_th=vm.VSET_MEAS, hrs=HRS, **kw)


def devT(tau, **kw):
    return pp.device(tau, **kw)


def t_end_for(RS, C, V0, tau, n=9):
    Tan = vm.analytic_period(V0, RS, C + pp.CP)
    Tan = float(Tan) if np.isfinite(Tan) else 20 * RS * (C + pp.CP)
    return n * max(Tan, 6 * tau) + 20 * tau


def main():
    t_start = time.time()
    res = {"hrs_fit": HRS}
    print(f"HRS fit: R(V_set) = {HRS['R_at_set']/1e3:.1f} kOhm, rms {HRS['rms']:.3f} in ln R, n = {HRS['n']}")

    # ---- 1) waveforms at RS = 10 kOhm, C = 1 nF, V0 = 4 V ---------------------------------------------
    RS, C, V0 = 10e3, 1e-9, 4.0
    wav = {}
    for lab, tau in (("fast", pp.TAU_FAST), ("slow", pp.TAU_SLOW)):
        o = vm.simulate_adaptive(devV(tau), V0, RS, C, t_end_for(RS, C, V0, tau), Cp=pp.CP, **TOL)
        m = vm.osc_metrics(o, V0=V0)
        wav[lab] = (o, m)
        res[f"wave_{lab}"] = m
        print(f"  waveform {lab}: f = {m['f']/1e3:.1f} kHz, E_dev = {m['E_dev']*1e9:.2f} nJ, E_src = {m['E_src']*1e9:.2f} nJ,"
              f" LRS duty {m['duty_lrs']:.2f}, I_peak {m['Imax']*1e3:.0f} mA, steps {o['steps']}")
    Tan = float(vm.analytic_period(V0, RS, C + pp.CP))
    res["analytic_4V_10k_1n"] = dict(T=Tan, f=1 / Tan, f_noCp=1 / float(vm.analytic_period(V0, RS, C)))
    print(f"  analytic: T = {Tan*1e6:.1f} us, f = {1/Tan/1e3:.0f} kHz (C + Cp); without Cp {res['analytic_4V_10k_1n']['f_noCp']/1e3:.0f} kHz")
    # energy check: the capacitor energy dumped per spike, C (Vset^2 - Vreset^2)/2
    res["E_cap"] = 0.5 * (C + pp.CP) * (vm.VSET_MEAS ** 2 - pp.VH ** 2)
    print(f"  C (Vset^2 - Vh^2)/2 = {res['E_cap']*1e9:.2f} nJ")

    fig, ax = plt.subplots(2, 2, figsize=(12, 6.2), sharex="col")
    for k, (lab, title) in enumerate((("fast", r"$\tau_{th}$ = 0.1 µs"), ("slow", r"$\tau_{th}$ = 10 µs"))):
        o, m = wav[lab]
        t = o["t"] * 1e6
        t0 = t[np.where((o["s"][:-1] < 0.5) & (o["s"][1:] >= 0.5))[0][2]] - 3
        win = (t > t0) & (t < t0 + 4.2 / m["f"] * 1e6)
        ax[0, k].plot(t[win] - t0, o["V"][win], color=BLUE, lw=1.6)
        ax[0, k].axhline(vm.VSET_MEAS, color="#777777", ls=":", lw=1)
        ax[0, k].axhline(pp.VH, color="#777777", ls=":", lw=1)
        ax[0, k].set_ylabel(r"V$_{bias}$ (V)")
        ax[0, k].text(0.02, 0.95, f"{'ab'[k]}   {title}", transform=ax[0, k].transAxes, va="top", fontweight="bold")
        ax[1, k].semilogy(t[win] - t0, np.maximum(o["I"][win], 1e-6) * 1e3, color=VERMIL, lw=1.6, label="device")
        ax[1, k].semilogy(t[win] - t0, o["Is"][win] * 1e3, "--", color=BLACK, lw=1.2, label=r"through R$_S$")
        ax[1, k].set_ylabel("I (mA)"); ax[1, k].set_xlabel("t (µs)"); ax[1, k].set_ylim(1e-2, 300)
        ax[1, k].legend(loc="upper right")
    fig.tight_layout(h_pad=0.6, w_pad=1.5)
    save(fig, "G3a_waveforms")

    # ---- 2) frequency versus C (the capacitor set of the lab) -----------------------------------------
    Cs = np.array([0, 100e-12, 1e-9, 10e-9, 100e-9, 1e-6])
    fC = {}
    for lab, tau in (("fast", pp.TAU_FAST), ("slow", pp.TAU_SLOW)):
        rows = []
        for C in Cs:
            o = vm.simulate_adaptive(devV(tau), V0, RS, C, t_end_for(RS, C, V0, tau, n=6), Cp=pp.CP,
                                     max_steps=60000, **TOL)
            m = vm.osc_metrics(o, V0=V0, skip=1)
            rows.append((C, m["f"], m["E_dev"], m["E_src"], float(o["T"].max())))
        fC[lab] = np.array(rows)
        print(f"  f vs C ({lab}): " + ", ".join(f"{r[0]*1e9:g} nF: {r[1]/1e3:.3g} kHz (E_dev {r[2]*1e9:.3g} nJ, Tmax {r[4]:.0f} C)" for r in rows))
    res["f_vs_C"] = fC

    # ---- 3) sensitivity to the stage temperature (sensor use): B2-T, the variant whose set depends on T --
    Ts = np.arange(14.0, 46.1, 4.0)
    V0T = 6.0
    o = vm.simulate_adaptive(devT(pp.TAU_FAST), V0T, RS, 1e-9, 200e-6, Cp=pp.CP, T_stage=Ts, **TOL)
    fT = np.array([vm.osc_metrics(o, j=j, V0=V0T)["f"] for j in range(len(Ts))])
    ok = np.isfinite(fT)
    slope = np.polyfit(Ts[ok], fT[ok], 1)[0] if ok.sum() > 2 else np.nan
    f22 = np.interp(22.0, Ts[ok], fT[ok]) if ok.sum() > 2 else np.nan
    res["sensor"] = dict(T=Ts, f=fT, slope_Hz_per_K=slope, rel_per_K=slope / f22, V0=V0T)
    print(f"  sensor (B2-T, V0 = {V0T} V): f(T) = {np.round(fT/1e3,1).tolist()} kHz; df/dT = {slope:.0f} Hz/K"
          f" = {slope/f22*100:.2f} %/K")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3), gridspec_kw=dict(width_ratios=[1.35, 1]))
    Cg = np.logspace(-10.5, -6, 100)
    ax[0].loglog(Cg + 0 * pp.CP, 1 / vm.analytic_period(V0, RS, Cg), "-", color=BLACK, lw=1.3,
                 label=r"analytic $1/[R_SC\ln\frac{V_0-V_{reset}}{V_0-V_{set}}]$")
    for lab, col, mk, tl in (("fast", BLUE, "o", "0.1 µs"), ("slow", VERMIL, "s", "10 µs")):
        r = fC[lab]
        ax[0].loglog(r[:, 0] + pp.CP, r[:, 1], mk + "--", color=col, ms=6, mfc="none", mew=1.4,
                     label=rf"model B2-V, $\tau_{{th}}$ = {tl}")
    ax[0].set_xlabel(r"total capacitance C + C$_p$ (F)"); ax[0].set_ylabel("frequency (Hz)")
    ax[0].legend(loc="lower left", fontsize=9.5)
    ax[0].text(0.02, 0.97, "a", transform=ax[0].transAxes, va="top", fontweight="bold")
    ax[1].plot(Ts[ok], fT[ok] / 1e3, "o-", color=GREEN, ms=6)
    ax[1].set_xlabel("stage temperature T$_0$ (°C)"); ax[1].set_ylabel("frequency (kHz)")
    ax[1].text(0.02, 0.97, "b", transform=ax[1].transAxes, va="top", fontweight="bold")
    ax[1].text(0.97, 0.05, "model B2-T, V$_0$ = 6 V\nR$_S$ = 10 k$\\Omega$, C = 1 nF\nno oscillation above " +
               f"{Ts[ok].max():.0f} °C", transform=ax[1].transAxes, ha="right", va="bottom", fontsize=10.5)
    fig.tight_layout(w_pad=2)
    save(fig, "G3a_freq_vs_C")

    # ---- 4) convergence check: halve both step limits for the waveform case ----------------------------
    o2 = vm.simulate_adaptive(devV(pp.TAU_FAST), V0, RS, 1e-9, t_end_for(RS, 1e-9, V0, pp.TAU_FAST), Cp=pp.CP,
                              dV_max=0.01, dT_max=0.25)
    m2 = vm.osc_metrics(o2, V0=V0)
    res["convergence"] = dict(f_coarse=res["wave_fast"]["f"], f_fine=m2["f"])
    print(f"  convergence: f = {res['wave_fast']['f']/1e3:.2f} kHz (step limits) vs {m2['f']/1e3:.2f} kHz (halved)")
    dump("osc", res)
    print(f"done in {time.time()-t_start:.0f} s")


if __name__ == "__main__":
    main()
