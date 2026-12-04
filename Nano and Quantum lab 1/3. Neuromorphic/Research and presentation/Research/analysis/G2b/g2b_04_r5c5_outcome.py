"""
g2b_04_r5c5_outcome.py : step 4 of the G2b analysis.

  * DC self-heating coefficient of R5C5 from its first I(V) loop (Task 2): ln R against P and against V,
  * what the 333 ns, 9 V pulse on R5C5 (no switching) says about the time constant of the DC heating,
  * four estimates of the pulse amplitude that R5C5 would have needed,
  * the "power, duration and outcome" diagram of all pulsed and DC experiments, with two literature points.
Needs results_01.json, results_02.json, results_03.json.
Writes figures/G2b/G2b_fig4_outcome.(pdf|png) and analysis/G2b/results_04.json.

Usage (from any folder):  python g2b_04_r5c5_outcome.py
"""
import json
import os

import numpy as np
from scipy.optimize import brentq

from g2b_common import DATA, HERE, plt, save, BLACK, ORANGE, SKY, GREEN, BLUE, VERM, PURPLE, GREY

r1 = json.load(open(os.path.join(HERE, "results_01.json")))
r2 = json.load(open(os.path.join(HERE, "results_02.json")))
r3 = json.load(open(os.path.join(HERE, "results_03.json")))
out = {}

# ---------------------------------------------------------------------------------------------
print("1) DC: high-resistance branch of the first loop of R5C5 (Task 2, 5 November, before the thermal cycle)")
d = np.loadtxt(os.path.join(DATA, "task_2_measurement", "task_2_switch_sweep_r5c5.txt"), comments="#", skiprows=3)
I0 = -0.33e-6
i_set = int(np.argmax(np.abs(np.diff(d[:, 5])) > 2e-4))
V, I = d[:i_set + 1, 4], d[:i_set + 1, 5] - I0
R = V / I
P = V * I * 1e3                                           # mW
m = V > 0.3
print(f"   set after the point V = {V[-1]:.3f} V, I = {I[-1]*1e3:.4f} mA, P = {P[-1]:.3f} mW, R = {R[-1]/1e3:.1f} kOhm; dwell 150 ms per 50 mV step")
fitres = {}
for lab, X in (("ln R = ln R0 - c P", P), ("ln R = ln R0 - V/Vc", V)):
    A = np.vstack([X[m], np.ones(m.sum())]).T
    p, res, *_ = np.linalg.lstsq(A, np.log(R[m]), rcond=None)
    s = np.sqrt(res[0] / (m.sum() - 2)); es = s / np.sqrt(np.sum((X[m] - X[m].mean()) ** 2))
    fitres[lab] = (p, es, s)
    val = f"c_DC = {-p[0]:.2f} +- {es:.2f} per mW" if "c P" in lab else f"V_c = {-1/p[0]:.1f} V"
    print(f"   {lab}: R0 = {np.exp(p[1])/1e3:.1f} kOhm, {val}, rms of ln R = {s*100:.1f} %")
# the first loop has a step in the current at 2.0-2.7 V drive (see the report); robust value from the end points
R0dc = np.exp(fitres["ln R = ln R0 - c P"][0][1])
x_set = np.log(52.3e3 / R[-1])
c_dc = x_set / P[-1]
print(f"   from the end points: x_set = ln(52.3 kOhm / {R[-1]/1e3:.1f} kOhm) = {x_set:.2f} at {P[-1]:.3f} mW -> c_DC = {c_dc:.2f} per mW"
      f" (fit over the branch: {-fitres['ln R = ln R0 - c P'][0][0]:.2f})")
c_dc_lo, c_dc_hi = sorted([c_dc, -fitres["ln R = ln R0 - c P"][0][0]])
out.update(c_DC=[float(c_dc), float(c_dc_lo), float(c_dc_hi)], x_set_DC=float(x_set), P_set_DC_mW=float(P[-1]), V_set_first=float(V[-1]))

# ---------------------------------------------------------------------------------------------
print("\n2) the pulse on R5C5: 333 ns")
h = [r for r in r1["heating"] if r["shot"] == "R5C5"][0]
xo, exo, Pp, Vp = h["x"], h["ex"], h["P_mW"], h["Vdev"]
c5 = xo / Pp; ec5 = exo / Pp
tp = 10 / 30.0                                            # us
print(f"   measured: R fell from {h['R_low']/1e3:.1f} +- {h['eR_low']/1e3:.1f} to {h['R_pulse']/1e3:.1f} +- {h['eR_pulse']/1e3:.1f} kOhm at {Vp:.1f} V, {Pp:.2f} mW:"
      f" x = {xo:.3f} +- {exo:.3f}, c(333 ns) = {c5:.3f} +- {ec5:.3f} per mW;  DC: {c_dc:.1f} per mW -> ratio {c_dc/c5:.0f} (range {c_dc_lo/(c5+ec5):.0f}..{c_dc_hi/(c5-ec5):.0f})")
print(f"   if the DC self-heating acted with one time constant tau_s, x(t) = c_DC P (1 - exp(-t/tau_s)), with c_DC P = {c_dc*Pp:.2f}:")
bounds = {}
for lab, cd in (("c_DC from the end points", c_dc), ("lower c_DC", c_dc_lo)):
    xmax = xo + 2 * exo                                   # all of the observed drop attributed to the slow part, 2 sigma
    tau1 = -tp / np.log(1 - xmax / (cd * Pp))
    # change of x during the last 200 ns: slope of CH1, raw and parasitic-corrected (g2b_01)
    sl = r1["r5c5_slope_parasitic"]; dx_max = max(0.0, sl[1] * 0.2 / sl[0]) + 2 * sl[2] * 0.2 / sl[0]
    f = lambda tau: cd * Pp * (np.exp(-(tp - 0.2) / tau) - np.exp(-tp / tau)) - dx_max
    tau2 = brentq(f, 0.5, 1e4)
    sl = r1["r5c5_slope_raw"]; dx_raw = max(0.0, sl[1] * 0.2 / sl[0]) + 2 * sl[2] * 0.2 / sl[0]
    tau3 = brentq(lambda tau: cd * Pp * (np.exp(-(tp - 0.2) / tau) - np.exp(-tp / tau)) - dx_raw, 0.5, 1e4)
    bounds[lab] = (tau1, tau2, tau3)
    print(f"      {lab} ({cd:.2f} per mW): total drop x <= {xmax:.2f} (2 sigma) -> tau_s > {tau1:.1f} us;"
          f" change in the last 200 ns <= {dx_max:.3f} (parasitic removed) -> tau_s > {tau2:.1f} us; <= {dx_raw:.3f} (raw) -> tau_s > {tau3:.1f} us")
tau_min = min(b[0] for b in bounds.values())
print(f"   -> tau_s > {tau_min:.0f} us (conservative: lower c_DC, total drop). Compare: device 2p2 heats within < {r2['tau_max_ns']:.0f} ns, relaxes with t50 = {r3['rate_law']['t0_ns'][0]:.0f} ns")
t_need = -tau_min * np.log(1 - x_set / (c_dc * Pp))
print(f"   time for the slow heating to reach the DC set condition x_set = {x_set:.2f} at {Pp:.2f} mW: t = -tau_s ln(1 - x_set/(c_DC P)) > {t_need:.1f} us (lower limit, tau_s is only bounded from below)")
out.update(c_R5C5_pulse=[float(c5), float(ec5)], tau_s_min_us=float(tau_min), tau_s_bounds={k: [float(x) for x in v] for k, v in bounds.items()},
           t_need_min_us=float(t_need), ratio_cDC_cpulse=float(c_dc / c5))

# ---------------------------------------------------------------------------------------------
print("\n3) amplitude that a fast (333 ns) pulse on R5C5 would have needed: four criteria taken from device 2p2")
R0 = h["R_low"]
x2 = r2["x_drop_obs"]; P2 = r2["P_before_mW"]; V2 = r2["V_before"]
est = {}
est["same voltage on the device as 2p2 at its set"] = V2
Pn = x2 / c5
est["same fractional resistance drop before the set (x = %.2f)" % x2] = np.sqrt(Pn * 1e-3 * R0 * np.exp(-x2))
est["same power as 2p2 before its set (%.1f mW)" % P2] = np.sqrt(P2 * 1e-3 * R0 * np.exp(-P2 * c5))
est["runaway of the one-node model, V = sqrt(R0/(e c))"] = np.sqrt(R0 / (np.e * c5 * 1e3))
for k, v in est.items():
    print(f"   {k}: {v:.1f} V on the device = {v/2:.1f} V entered")
vals = np.array(list(est.values()))
print(f"   applied: {Vp:.1f} V on the device ({Vp/2:.2f} V entered); generator limit 5 V into 50 ohm = 10 V on the device")
print(f"   -> needed {vals.min():.0f}-{vals.max():.0f} V on the device, i.e. {vals.min()/Vp:.2f}-{vals.max()/Vp:.2f} times what was applied")
out["needed_V_device"] = {k: float(v) for k, v in est.items()}

# ---------------------------------------------------------------------------------------------
#  figure 4: power, duration, outcome
# ---------------------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.9))
tt = np.logspace(-11.5, 0.5, 50)
for E, lab in ((1e-15, "1 fJ"), (1e-12, "1 pJ"), (1e-9, "1 nJ"), (1e-6, r"1 $\mu$J")):
    ax.plot(tt, E / tt * 1e3, "-", color="#cfcfcf", lw=1.0, zorder=1)
    yl = 0.055 if E < 1e-14 else 13
    ax.text(E / (yl * 1e-3) * 1.35, yl, lab, color="#8a8a8a", fontsize=12, rotation=-67, ha="center", va="center")
pts = [  # label, time (s), power (mW), switched, colour, marker, text offset (factor in x, factor in y), ha
    ("R2C5, 4 V", 667e-9, [r for r in r1["heating"] if r["shot"] == "R2C5"][0]["P_mW"], False, PURPLE, "o", (1.5, 0.80), "left"),
    ("R5C5, 9 V", 333e-9, Pp, False, BLUE, "o", (1.9, 1.0), "left"),
    ("2p2, 6 V", 133e-9, [r for r in r1["heating"] if r["shot"] == "2p2 3V"][0]["P_mW"], False, VERM, "o", (0.62, 0.72), "right"),
    ("2p2, 8 V", 133e-9, [r for r in r1["heating"] if r["shot"] == "2p2 4V"][0]["P_mW"], False, VERM, "o", (0.62, 0.95), "right"),
    ("2p2, 10 V: set", r2["t_inc_ns"][0] * 1e-9, P2, True, VERM, "o", (0.62, 1.3), "right"),
    ("R5C5, DC set", 0.15, out["P_set_DC_mW"], True, BLUE, "s", (0.6, 1.25), "right"),
    ("four devices, DC", 0.15, 0.20, False, GREY, "s", (0.6, 0.66), "right"),
    ("Schmid 2024 (5 fJ)", 20e-12, 5e-15 / 20e-12 * 1e3, True, GREEN, "D", (1.9, 1.0), "left"),
    ("Pósa 2023, DC", 0.2, 1.71 * 40e-6 * 1e3, True, GREEN, "D", (0.6, 0.72), "right"),
]
for lab, t_, p_, sw, col, mk, (fx, fy), ha in pts:
    ax.plot(t_, p_, mk, color=col, ms=9, mfc=col if sw else "white", mew=1.8, zorder=3)
    ax.text(t_ * fx, p_ * fy, lab, color=col, fontsize=12, ha=ha, va="center")
ax.plot([], [], "o", color=BLACK, ms=8, mfc=BLACK, label="switched")
ax.plot([], [], "o", color=BLACK, ms=8, mfc="white", mew=1.8, label="did not switch")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(3e-12, 3); ax.set_ylim(0.03, 30)
ax.set_xticks([1e-11, 1e-9, 1e-7, 1e-5, 1e-3, 1e-1])
ax.set_xticklabels(["10 ps", "1 ns", "100 ns", r"10 $\mu$s", "1 ms", "0.1 s"])
ax.set_yticks([0.1, 1, 10]); ax.set_yticklabels(["0.1", "1", "10"])
ax.set_xlabel("duration at this power (pulse length, or time to the set)"); ax.set_ylabel("power in the device (mW)")
ax.legend(loc="lower left", bbox_to_anchor=(0.10, 0.0), handletextpad=0.3, labelspacing=0.25)
save(fig, "G2b_fig4_outcome")

with open(os.path.join(HERE, "results_04.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n  wrote", os.path.join(HERE, "results_04.json"))
