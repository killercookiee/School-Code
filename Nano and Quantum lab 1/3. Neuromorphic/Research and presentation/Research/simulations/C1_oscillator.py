"""C1: quasi-static model of the Task 5 VO2 relaxation oscillator (Pearson-Anson type).

Circuit: V0 -- RS -- node(V) ; C and the VO2 device in parallel from node to ground.
Device: two-state hysteretic switch.
  OFF (HRS): R_H(V), linear from R_H0 = 52 kOhm at 0 V to R_Hset = V_set/I_set at V_set
             (measured R5C5 values: 52 kOhm at low bias, 0.092 mA at V_set = 2.79 V).
  ON  (LRS): ohmic R_L (measured R_LRS = 0.13-0.45 kOhm; 0.30 kOhm used).
  OFF -> ON when V >= V_set ; ON -> OFF when V <= V_reset.
No thermal dynamics, no switching delay: this is the upper bound of the frequency for the given parts.
Run:  $PY C1_oscillator.py  -> prints the numbers used in chapter C1 and writes the figures.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

VSET, VRESET = 2.79, 0.29
ISET, IRESET = 0.092e-3, 0.67e-3
RH0, RHSET = 52e3, VSET / ISET
RL = 0.30e3
OUT = Path(__file__).resolve().parents[1] / "figures" / "C1"


def RH(V):
    return RH0 + (RHSET - RH0) * np.clip(V / VSET, 0, 1)


def simulate(RS, C, V0, RL=RL, leak=True, ncyc=6, dt_frac=2e-4):
    """Event-driven RK4; returns t, V, Idev, Isrc and the steady period (None if no oscillation)."""
    from scipy.integrate import solve_ivp
    tau = RS * C
    V, on, t0 = 0.0, False, 0.0
    ts, Vs, sw, ons = [], [], [], []
    for _ in range(2 * ncyc + 2):
        if on:
            rdev = lambda V: RL
        elif leak:
            rdev = RH
        else:
            rdev = lambda V: 1e15
        fun = lambda t, y, rdev=rdev: [((V0 - y[0]) / RS - y[0] / rdev(y[0])) / C]
        thr = VRESET if on else VSET
        ev = lambda t, y, thr=thr: y[0] - thr
        ev.terminal = True
        tc = RL * C if on else tau
        sol = solve_ivp(fun, (t0, t0 + 50 * tc), [V], events=ev, max_step=tc / 100, rtol=1e-8, atol=1e-11)
        ts.append(sol.t); Vs.append(sol.y[0]); ons.append(np.full(sol.t.size, on))
        if sol.status != 1:
            break
        t0 = sol.t_events[0][0]; V = sol.y_events[0][0][0]
        on = not on
        sw.append(("set" if on else "reset", t0))
    ts = np.concatenate(ts); Vs = np.concatenate(Vs); ons = np.concatenate(ons)
    Id = np.where(ons, Vs / RL, Vs / (RH(Vs) if leak else 1e15)); Is = (V0 - Vs) / RS
    sets = [x[1] for x in sw if x[0] == "set"]
    t, V = ts, Vs
    T = (sets[-1] - sets[-2]) if len(sets) >= 3 else None
    return np.array(ts), np.array(Vs), np.array(Id), np.array(Is), T, sets


def analytic(RS, C, V0, RHoff=None, RL=RL):
    """Two-phase Thevenin formula (Maher et al. 2024 / Carapezzi et al. 2023 form)."""
    if RHoff is None:
        tch = RS * C * np.log((V0 - VRESET) / (V0 - VSET)) if V0 > VSET else np.inf
    else:
        Vth = V0 * RHoff / (RHoff + RS); Rth = RHoff * RS / (RHoff + RS)
        tch = Rth * C * np.log((Vth - VRESET) / (Vth - VSET)) if Vth > VSET else np.inf
    VthL = V0 * RL / (RL + RS); RthL = RL * RS / (RL + RS)
    tdis = RthL * C * np.log((VSET - VthL) / (VRESET - VthL)) if VthL < VRESET else np.inf
    return tch, tdis


def energy_per_cycle(t, V, Id, Is, sets, V0):
    m = (t >= sets[-2]) & (t < sets[-1])
    tt = t[m]
    Esrc = np.trapezoid(V0 * Is[m], tt)
    Edev = np.trapezoid(V[m] * Id[m], tt)
    return Esrc, Edev


if __name__ == "__main__":
    RS, C, V0 = 10e3, 1e-9, 4.0
    print("R_H at set point = %.1f kOhm" % (RHSET / 1e3))
    tch0, tdis = analytic(RS, C, V0)
    print("ideal: t_charge = %.2f us -> f = %.1f kHz ; t_discharge(RL=0.3k) = %.3f us" % (tch0 * 1e6, 1e-3 / tch0, tdis * 1e6))
    for RHo in (52e3, 40e3, RHSET):
        tch, tdis = analytic(RS, C, V0, RHoff=RHo)
        print("Thevenin RH=%.0fk: t_ch=%.2f us t_dis=%.3f us f=%.1f kHz" % (RHo / 1e3, tch * 1e6, tdis * 1e6, 1e-3 / (tch + tdis)))
    t, V, Id, Is, T, sets = simulate(RS, C, V0)
    Esrc, Edev = energy_per_cycle(t, V, Id, Is, sets, V0)
    print("numeric (R_H(V) linear 52k->%.0fk): T = %.2f us, f = %.1f kHz" % (RHSET / 1e3, T * 1e6, 1e-3 / T))
    print("peak device current = %.2f mA" % (Id.max() * 1e3))
    print("E_C = C(Vset^2-Vreset^2)/2 = %.2f nJ" % (C * (VSET**2 - VRESET**2) / 2 * 1e9))
    print("per cycle: from source %.2f nJ, dissipated in device %.2f nJ ; mean power %.2f mW" % (Esrc * 1e9, Edev * 1e9, Esrc / T * 1e3))
    # scaling tables
    print("f vs C (RS=10k, V0=4):")
    for Cc in (100e-12, 330e-12, 1e-9, 3.3e-9, 10e-9):
        T2 = simulate(RS, Cc, V0)[4]
        print("   C=%g nF  f=%.1f kHz  f*C=%.3g" % (Cc * 1e9, 1e-3 / T2, Cc / T2))
    print("f vs V0 (RS=10k, C=1n):")
    V0s = np.arange(3.6, 7.01, 0.2); fV = []
    for v in V0s:
        T2 = simulate(RS, C, v)[4]; fV.append(1 / T2 if T2 else np.nan)
        print("   V0=%.1f V  f=%s kHz" % (v, "none" if not T2 else "%.1f" % (1e-3 / T2)))
    print("f vs RS (C=1n, V0=5):")
    for r in (4.7e3, 10e3, 22e3):
        T2 = simulate(r, C, 5.0)[4]
        print("   RS=%.1fk f=%s kHz" % (r / 1e3, "none" if not T2 else "%.1f" % (1e-3 / T2)))

    # ---- figure 1: waveform ----
    plt.rcParams.update({"font.size": 9})
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7))
    m = t < 4 * T
    ax[0].plot(t[m] * 1e6, V[m], color="#1F4E79")
    ax[0].axhline(VSET, ls="--", lw=0.8, color="grey"); ax[0].axhline(VRESET, ls="--", lw=0.8, color="grey")
    ax[0].text(T*1e6*0.25, VSET - 0.25, r"$V_\mathrm{set}$", fontsize=8); ax[0].text(T*1e6*0.25, VRESET - 0.22, r"$V_\mathrm{reset}$", fontsize=8)
    ax[0].set_xlabel(r"$t$ ($\mu$s)"); ax[0].set_ylabel(r"$V_\mathrm{bias}$ (V)")
    ax[0].set_title(r"$R_S$=10 k$\Omega$, $C$=1 nF, $V_0$=4 V: $f$=%.0f kHz" % (1e-3 / T), fontsize=8)
    ax2 = ax[0].twinx(); ax2.plot(t[m] * 1e6, Id[m] * 1e3, color="#B03A2E", lw=0.8); ax2.set_ylabel(r"$I_\mathrm{dev}$ (mA)", color="#B03A2E")
    # f vs V0 for three C
    for Cc, col in ((330e-12, "#1E7B4B"), (1e-9, "#1F4E79"), (3.3e-9, "#C8741A")):
        fv = []
        for v in V0s:
            T2 = simulate(RS, Cc, v)[4]; fv.append(1 / T2 if T2 else np.nan)
        ax[1].plot(V0s, np.array(fv) / 1e3, "o-", ms=3, color=col, label="C = %g nF" % (Cc * 1e9))
    ax[1].set_yscale("log"); ax[1].set_xlabel(r"$V_0$ (V)"); ax[1].set_ylabel(r"$f$ (kHz)")
    ax[1].set_title(r"$R_S$ = 10 k$\Omega$ (model)", fontsize=8); ax[1].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(OUT / "C1_model_waveform.png", dpi=200)

    # ---- figure 2: map of published oscillators, f vs C ----
    fig, axm = plt.subplots(figsize=(5.6, 3.6))
    Cg = np.logspace(-14, -8, 40)
    for r, col in ((10e3, "#1F4E79"), (22e3, "#5F6B76")):
        tch, tdis = analytic(r, Cg, 4.0 if r == 10e3 else 5.0, RHoff=40e3)
        axm.plot(Cg, 1 / (tch + tdis), "-", lw=1, color=col,
                 label=r"model, R5C5 switch, $R_S$=%d k$\Omega$, $V_0$=%d V" % (r / 1e3, 4 if r == 10e3 else 5))
    pts = [  # (C [F], f [Hz], label, marker, colour)
        (1e-9, 1 / T, "this lab, Task 5 design (model)", "*", "#C8741A"),
        (5e-9, 41.7e3, "Carapezzi 2023 TCAD", "D", "#1E7B4B"),
        (500e-12, 221.4e3, None, "D", "#1E7B4B"),
        (10e-9, 5e3, "Maher 2024 (arXiv), 7 devices", "s", "#B03A2E"),
        (11.27e-9, 2e3, "Maher 2024 Nat. Commun. ONN", "v", "#B03A2E"),
        (100e-12, 0.525e6, "Kim 2010 (intrinsic C)", "o", "#5F6B76"),
        (2e-15, 167e6, "Pollner 2025 (stray C, line-limited)", "^", "#1F4E79"),
    ]
    for Cc, fr, lab, mk, col in pts:
        axm.plot(Cc, fr, mk, ms=8 if mk == "*" else 6, color=col, label=lab, ls="none")
    axm.axhline(9e6, ls=":", color="grey", lw=0.8); axm.text(1.3e-14, 1.1e7, "9 MHz (Mian 2015)", fontsize=7, color="grey")
    axm.set_xscale("log"); axm.set_yscale("log"); axm.set_xlabel("parallel capacitance C (F)"); axm.set_ylabel("frequency f (Hz)")
    axm.legend(fontsize=6.5, loc="lower left"); axm.set_ylim(1e3, 1e11)
    fig.tight_layout(); fig.savefig(OUT / "C1_map_f_vs_C.png", dpi=200)
    print("figures written")
