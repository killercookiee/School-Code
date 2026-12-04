"""Level 1, program 1: waveforms of two coupled VO2 oscillators (idealised switch model).

(a) capacitive coupling Cc = 50 pF (5 % of C) -> anti-phase locking
(b) resistive coupling Rc = 5 kOhm, started near in-phase -> in-phase locking
Also prints the single-oscillator period (simulated and analytic) and its sensitivity to V_set,
and measures how fast the anti-phase state is reached (used to calibrate the phase model).
Runtime: about 20 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import DEV, OI, style, save, RESULTS
from vo2_circuit import simulate, period_analytic, phase_lag, circ_stats

L2 = np.array([[1.0, -1.0], [-1.0, 1.0]])
res = {}

# ---- single oscillator: analytic period and sensitivity to V_set -------------------------------
T, Tch, Tdis = period_analytic(DEV["V_set"])
T31, _, _ = period_analytic(DEV["V_set"], R_HRS=31e3)
T52, _, _ = period_analytic(DEV["V_set"], R_HRS=52e3)
T_noHRS = DEV["R_S"] * DEV["C"] * np.log((DEV["V0"] - DEV["V_reset"]) / (DEV["V0"] - DEV["V_set"]))
dV = 1e-3
dTdV = (period_analytic(DEV["V_set"] + dV)[0] - period_analytic(DEV["V_set"] - dV)[0]) / (2 * dV)
res["period_analytic_us"] = T * 1e6
res["charge_us"], res["discharge_us"] = Tch * 1e6, Tdis * 1e6
res["period_RHRS31k_us"], res["period_RHRS52k_us"] = T31 * 1e6, T52 * 1e6
res["period_report_formula_us"] = T_noHRS * 1e6
res["dlnT_dlnVset"] = dTdV * DEV["V_set"] / T
res["df_over_f_for_3pct_Vset"] = dTdV * 0.03 * DEV["V_set"] / T

# ---- simulate: 0 = capacitive (random start), 1 = resistive (start near in-phase), 2 = uncoupled
B = 3
Cc = np.array([50e-12, 0.0, 0.0])
Rc = np.array([np.inf, 5e3, np.inf])
v_init = np.array([[0.5, 2.0], [1.0, 1.15], [0.5, 2.0]])
out = simulate(L2, Cc, Rc, np.full((B, 2), DEV["V_set"]), t_end=0.6e-3, v_init=v_init,
               record=True, rec_every=5)
for b, name in enumerate(["capacitive_50pF", "resistive_5k", "uncoupled"]):
    ph, f1, f2 = phase_lag(*out["events"][b])
    m, sd = circ_stats(ph)
    res[name] = dict(f1_kHz=f1 / 1e3, f2_kHz=f2 / 1e3, phase_cycles=m, phase_sd=sd)
    # cycles until |phase - final| < 0.05 (lock time)
    e1, e2 = out["events"][b]
    ph_all = []
    for t2 in e2:
        j = np.searchsorted(e1, t2) - 1
        if 0 <= j < len(e1) - 1:
            ph_all.append(((t2 - e1[j]) / (e1[j + 1] - e1[j])) % 1)
    ph_all = np.array(ph_all)
    res[name]["phase_per_cycle"] = [round(x, 4) for x in ph_all[:40]]

# phase-model calibration: deviation from anti-phase per cycle for capacitive coupling
ph_c = np.array(res["capacitive_50pF"]["phase_per_cycle"])
dev = np.abs(((ph_c - 0.5 + 0.5) % 1) - 0.5) * 2 * np.pi        # rad from anti-phase
ok = (dev > 0.05) & (dev < 2.5)
n = np.arange(len(dev))
if ok.sum() >= 3:
    # phase model for two oscillators: d(delta)/dn = -2K sin(delta) -> ln tan(delta/2) linear in n
    y = np.log(np.tan(dev[ok] / 2))
    slope = np.polyfit(n[ok], y, 1)[0]
    res["K_eff_per_cycle_Cc50pF"] = -slope / 2
    res["K_fit_points"] = int(ok.sum())
print(json.dumps({k: v for k, v in res.items() if not isinstance(v, dict)}, indent=1))
for k in ["capacitive_50pF", "resistive_5k", "uncoupled"]:
    print(k, {a: b for a, b in res[k].items() if a != "phase_per_cycle"})
json.dump(res, open(RESULTS / "l1_waveforms.json", "w"), indent=1)

# ---- figure ---------------------------------------------------------------------------------------
style()
t = out["t"] * 1e6
fig, axs = plt.subplots(2, 1, figsize=(6.6, 5.0), sharex=True)
t0 = 450.0
sel = (t >= t0) & (t <= t0 + 70)
for ax, b, lab in ((axs[0], 0, "capacitive, $C_c$ = 50 pF: anti-phase"),
                   (axs[1], 1, r"resistive, $R_c$ = 5 k$\Omega$: in-phase")):
    ax.plot(t[sel] - t0, out["v"][sel, b, 0], color=OI[0], label="oscillator 1")
    ax.plot(t[sel] - t0, out["v"][sel, b, 1], color=OI[1], ls="--", label="oscillator 2")
    ax.axhline(DEV["V_set"], color="0.5", lw=0.8, ls=":")
    ax.axhline(DEV["V_reset"], color="0.5", lw=0.8, ls=":")
    ax.set_ylabel("device voltage (V)")
    ax.text(0.01, 1.02, lab, transform=ax.transAxes, fontsize=11, va="bottom")
    ax.set_ylim(-0.1, 3.3)
axs[0].legend(loc="lower right", bbox_to_anchor=(1.0, 0.98), frameon=False, ncol=2)
axs[1].set_xlabel(r"time ($\mu$s)")
fig.tight_layout()
save(fig, "G3b_two_osc_waveforms")
