"""
g2b_01_resistance.py : step 1 of the G2b analysis.

Recomputes the resistances of the pulsed measurements (Task 4) from the raw files:
  * probe throughput and SMD reference resistor (reproduction of the report),
  * R before / during / after the programming pulse for R5C5, R2C5 and for the supervisor's
    non-switching shots on device 2p2, once exactly as in the report (plain window means) and once
    with a fitted linear parasitic response of the chip (see g2b_common.fit_kernel),
  * the self-heating coefficient c = ln(R_low / R_pulse) / P for every non-switching shot,
  * noise, digitisation step and the smallest detectable resistance change on each range.
Writes figures/G2b/G2b_fig1_r5c5_pulse.(pdf|png) and analysis/G2b/results_01.json.

Usage (from any folder):  python g2b_01_resistance.py
"""
import json
import os

import numpy as np

from g2b_common import (T4, HERE, Z0, plt, save, read_pulse, zero_levels, R_of, load_shot, fit_kernel, parasitic,
                        kernel, sup_files, device_voltage, BLACK, ORANGE, SKY, GREEN, BLUE, VERM, PURPLE, GREY)

S_ETA = 0.01          # uncertainty of the probe throughput (report)
out = {}


def wmean(x, m):
    return x[m].mean(), x[m].std(ddof=1) / np.sqrt(m.sum()), m.sum()


# ---------------------------------------------------------------------------------------------
print("1) probe throughput (both needles on the same pad)")
P, t, c2, c1 = read_pulse(os.path.join(T4, "task4_same_pad.txt"))
z = zero_levels(t, c2, c1)
v2, v1 = c2 - z["z2"], c1 - z["z1"]
for lab, (a, b) in (("pre-pulse 0.4 V", (0.03, 0.12)), ("readout 0.25 V", (0.25, 2.05))):
    m = (t >= a) & (t <= b)
    V2, e2, n = wmean(v2, m)
    V1, e1, _ = wmean(v1, m)
    eta = V1 / V2
    stat = eta * np.hypot(e1 / V1, e2 / V2)
    zero = eta * np.hypot(z["e1"] / V1, z["e2"] / V2)          # error of the two zero levels
    print(f"   {lab}: n = {n}, eta = {eta:.4f} +- {stat:.4f} (stat) +- {zero:.4f} (zero levels)")
    out[f"eta_{lab.split()[0]}"] = [eta, float(np.hypot(stat, zero))]
print("   report: 0.98 +- 0.01")

# ---------------------------------------------------------------------------------------------
print("\n2) SMD reference resistor, readout plateau 0.25-2.05 us, eta = 0.98")
for f in ("task_4_opposite_pad_pulse.txt", "task4_opposite_pad_proper_setup.txt"):
    P, t, c2, c1 = read_pulse(os.path.join(T4, f))
    z = zero_levels(t, c2, c1)
    v2, v1 = c2 - z["z2"], c1 - z["z1"]
    m = (t >= 0.25) & (t <= 2.05)
    V2, e2, n = wmean(v2, m)
    V1, e1, _ = wmean(v1, m)
    R = R_of(V2, V1, 0.98)
    stat = (R + 100) * np.hypot(e1 / V1, e2 / V2)
    late = t > 2.17 + 0.6
    zs1 = abs(c1[late].mean() - z["z1"])
    zs2 = abs(c2[late].mean() - z["z2"])
    zero = (R + 100) * np.hypot(max(zs1, z["e1"]) / V1, max(zs2, z["e2"]) / V2)
    thr = (R + 100) * S_ETA / 0.98
    print(f"   {f}: CH1 range {P['ch1_range_V']} V: R = {R:.0f} +- {stat:.0f} (stat) +- {zero:.0f} (zero) +- {thr:.0f} (eta) Ohm;"
          f" CH2 zero moved by {zs2*1e3:.1f} mV, CH1 by {zs1*1e3:.3f} mV after the sequence")
    out["smd_" + P["ch1_range_V"]] = [float(R), float(stat), float(zero), float(thr)]
print("   report: 4.5 +- 1.1 kOhm (4 V range), 5.04 +- 0.06 kOhm (80 mV range); DC 5.17 +- 0.01 kOhm")

# ---------------------------------------------------------------------------------------------
print("\n3) generator linearity: measured CH2 level / entered level (unclipped levels only)")
fs = sup_files()
get = lambda key: [f for f in fs if key in f][0]
shots = {"R2C5": load_shot(os.path.join(T4, "task4_vo2_r2c5_pulse.txt")),
         "R5C5": load_shot(os.path.join(T4, "task4_vo2_r5c5_pulse.txt")),
         "2p2 3V": load_shot(get("11_49_06")),
         "2p2 4V": load_shot(get("11_49_46")),
         "2p2 5V": load_shot(get("11_52_29"))}
ratios = []
for k, S in shots.items():
    r = [S["v2"][m].mean() / e for m, e in zip(S["masks"], S["entered"])]
    txt = "  ".join(f"{e:.2f} V: {x:.4f}" + (" (clipped)" if (S["clip"] > 0 and j == 1) else "") for j, (e, x) in enumerate(zip(S["entered"], r)))
    print(f"   {k:7s} {txt}")
    if S["clip"] == 0:
        ratios.append(r[1] / (0.5 * (r[0] + r[2])))
print(f"   pulse-level ratio / mean low-level ratio in the unclipped shots: {np.round(ratios, 4).tolist()}"
      f" (first number: the readout level after the pulse of R2C5 reads 3 % low)")
pr = [(S["v2"][S["masks"][1]].mean() / S["entered"][1]) / (S["v2"][S["masks"][0]].mean() / S["entered"][0]) for S in shots.values() if S["clip"] == 0]
print(f"   pulse-level ratio / pre-pulse ratio in the unclipped shots: {np.round(pr, 4).tolist()} -> a clipped plateau is set to"
      f" entered amplitude x pre-pulse ratio x 1.005, uncertainty 1 %")
S_VIN = 0.01          # adopted relative uncertainty of a reconstructed (clipped) input level

# ---------------------------------------------------------------------------------------------
print("\n4) R before / during / after the pulse")
print("   a) as in the report (plain means, report's windows, pulse level of R5C5 = entered amplitude x pre-pulse ratio)")
rep = {"R5C5": {"pre": (0.03, 0.12), "pulse": (0.20, 0.42), "readout": (1.0, 2.35)},
       "R2C5": {"pre": (0.05, 0.62), "pulse": (0.72, 1.28), "readout": (1.9, 2.25)}}
for dev, seg in rep.items():
    S = shots[dev]
    t, v2, v1 = S["t"], S["v2"], S["v1"]
    line = []
    for lab, (a, b) in seg.items():
        m = (t >= a) & (t <= b)
        V2, V1 = v2[m].mean(), v1[m].mean()
        if lab == "pulse" and S["clip"] > 0:
            mp = (t >= seg["pre"][0]) & (t <= seg["pre"][1])
            V2 = S["entered"][1] * v2[mp].mean() / S["entered"][0]
        R = R_of(V2, V1, S["eta"])
        line.append(f"{lab} {R/1e3:.1f} +- {(R+100)*v1[m].std(ddof=1)/np.sqrt(m.sum())/V1/1e3:.1f}")
    print(f"      {dev}: " + " | ".join(line) + " kOhm")
print("      report: R5C5 51 +- 2 | 51.0 +- 0.4 | 67 +- 1;  R2C5 68.8 +- 0.7 | 66.3 +- 0.2 | 76 +- 2 kOhm")

print("   b) with the fitted parasitic response (kernel a1 exp(-t/tau1) + a2 exp(-t/tau2), in mV per V of input step)")
fits, kern = {}, {}
for key, group in (("R2C5", ["R2C5"]), ("R5C5", ["R5C5"]), ("2p2", ["2p2 3V", "2p2 4V"])):
    kp, ekp, res, rms = fit_kernel([shots[g] for g in group])
    kern[key] = dict(kp=kp, ekp=ekp, rms=rms)
    print(f"      {key}: a1 = {kp[0]:.2f} +- {ekp[0]:.2f} mV/V, tau1 = {kp[1]*1e3:.0f} +- {ekp[1]*1e3:.0f} ns,"
          f" a2 = {kp[2]:.2f} +- {ekp[2]:.2f} mV/V, tau2 = {kp[3]*1e3:.0f} +- {ekp[3]*1e3:.0f} ns; rms of the fit {rms:.3f} mV"
          f" (CH1 noise before the trigger {np.mean([shots[g]['z']['s1'] for g in group])*1e3:.3f} mV)")
    for g, r in zip(group, res):
        S = shots[g]
        V1 = r["g"] * S["V"] * 1e-3
        zero = (r["R"] + 100) * max(abs(S["z1_shift"]), S["z"]["e1"]) / V1          # baseline moved by z1_shift after the sequence
        dip = abs(S["V"][2] / S["entered"][2] - S["V"][0] / S["entered"][0])       # readout level after the pulse reads low: scope or generator?
        vin = (r["R"] + 100) * np.array([0, S_VIN if S["clip"] > 0 else 0.002, dip])
        tot = np.sqrt(r["eR"] ** 2 + zero ** 2 + vin ** 2)
        Vd, I, Pw = device_voltage(S["V"], r["R"])
        fits[g] = dict(R=r["R"], stat=r["eR"], zero=zero, vin=vin, tot=tot, Vdev=Vd, P=Pw, V=S["V"])
        print(f"         {g:7s} R = " + " | ".join(f"{R/1e3:.1f} +- {a/1e3:.1f} (stat) +- {np.hypot(b, c)/1e3:.1f} (syst)"
                                                 for R, a, b, c in zip(r["R"], r["eR"], zero, vin)) + " kOhm")
        print(f"                 input level {np.round(S['V'], 3).tolist()} V, voltage on the device {np.round(Vd, 2).tolist()} V,"
              f" power {np.round(Pw*1e3, 3).tolist()} mW; CH1 baseline after the sequence {S['z1_shift']*1e3:+.3f} mV")

# R5C5 check shot without programming pulse (14:54): levels 0.4 V (133 ns) and 0.25 V (2 us)
P, t, c2, c1 = read_pulse(os.path.join(T4, "task4_vo2_r5c5_test.txt"))
z = zero_levels(t, c2, c1)
v2, v1 = c2 - z["z2"], c1 - z["z1"]
kp5 = kern["R5C5"]["kp"]
par = (0.4 * kernel(kp5, t - 0.0) + (0.25 - 0.4) * kernel(kp5, t - 0.133)) * 1e-3
late = t > 2.17 + 0.6
zs = abs(c1[late].mean() - z["z1"])
test = {}
for lab, (a, b) in (("pre 0.4 V", (0.035, 0.115)), ("readout 0.25 V", (0.30, 2.05))):
    m = (t >= a) & (t <= b)
    V2, V1raw, V1 = v2[m].mean(), v1[m].mean(), (v1 - par)[m].mean()
    e1 = v1[m].std(ddof=1) / np.sqrt(m.sum())
    R, Rraw = R_of(V2, V1, 0.98), R_of(V2, V1raw, 0.98)
    test[lab] = (R, (R + 100) * e1 / V1, (R + 100) * max(zs, z["e1"]) / V1)
    print(f"         R5C5 check shot, {lab}: raw {Rraw/1e3:.1f}, parasitic-corrected {R/1e3:.1f} +- {test[lab][1]/1e3:.1f} (stat) +- {test[lab][2]/1e3:.1f} (zero) kOhm")

# low-voltage reference of R5C5 at the time of the pulse test: weighted mean of the four estimates
est = [(fits["R5C5"]["R"][0], fits["R5C5"]["tot"][0]), (fits["R5C5"]["R"][2], fits["R5C5"]["tot"][2]),
       (test["pre 0.4 V"][0], np.hypot(*test["pre 0.4 V"][1:])), (test["readout 0.25 V"][0], np.hypot(*test["readout 0.25 V"][1:]))]
w = np.array([1 / e ** 2 for _, e in est]); x = np.array([r for r, _ in est])
R0_5 = np.sum(w * x) / w.sum(); eR0_5 = 1 / np.sqrt(w.sum())
chi2 = np.sum(w * (x - R0_5) ** 2)
eR0_5 *= max(1.0, np.sqrt(chi2 / 3))
print(f"      R5C5 at low voltage (two levels of the pulse shot and two of the check shot): {np.round(x/1e3, 1).tolist()} kOhm"
      f" -> weighted mean {R0_5/1e3:.1f} +- {eR0_5/1e3:.1f} kOhm (chi2 = {chi2:.1f} for 3 d.o.f.)")
print("      DC check 80 min earlier (Task 3): 71.5 +- 0.5 kOhm; DC before the thermal cycle: 54.3 +- 0.3 kOhm")

# ---------------------------------------------------------------------------------------------
print("\n5) self-heating coefficient c = ln(R_low / R_pulse) / P_pulse of the non-switching shots")
rows = []
for g, R0, eR0 in (("R2C5", None, None), ("R5C5", R0_5, eR0_5), ("2p2 3V", None, None), ("2p2 4V", None, None)):
    F = fits[g]
    if R0 is None:                                    # low-voltage reference = weighted mean of pre and readout of the same shot
        w = 1 / F["tot"][[0, 2]] ** 2
        R0 = np.sum(w * F["R"][[0, 2]]) / w.sum(); eR0 = 1 / np.sqrt(w.sum())
        eR0 *= max(1.0, abs(F["R"][0] - F["R"][2]) / np.hypot(*F["tot"][[0, 2]]))
    Rp, eRp = F["R"][1], F["tot"][1]
    x = np.log(R0 / Rp); ex = np.hypot(eR0 / R0, eRp / Rp)
    Pw = F["P"][1] * 1e3
    rows.append((g, R0, eR0, Rp, eRp, F["Vdev"][1], Pw, x, ex))
    print(f"   {g:7s} R_low = {R0/1e3:.1f} +- {eR0/1e3:.1f} kOhm, R_pulse = {Rp/1e3:.2f} +- {eRp/1e3:.2f} kOhm at {F['Vdev'][1]:.2f} V, {Pw:.2f} mW:"
          f" R_pulse/R_low = {Rp/R0:.3f} +- {Rp/R0*ex:.3f}, ln(R_low/R_pulse) = {x:.3f} +- {ex:.3f}, c = {x/Pw:.3f} +- {ex/Pw:.3f} per mW")
xs = np.array([r[7] for r in rows]); es = np.array([r[8] for r in rows]); Ps = np.array([r[6] for r in rows])
c_all = np.sum(xs * Ps / es ** 2) / np.sum(Ps ** 2 / es ** 2); ec_all = 1 / np.sqrt(np.sum(Ps ** 2 / es ** 2))
chi2 = np.sum((xs - c_all * Ps) ** 2 / es ** 2)
print(f"   one common coefficient for the three devices: c = {c_all:.3f} +- {ec_all:.3f} per mW (chi2 = {chi2:.1f} for 3 d.o.f.)")
m2 = np.array([r[0].startswith("2p2") for r in rows])
c_2p2 = np.sum(xs[m2] * Ps[m2] / es[m2] ** 2) / np.sum(Ps[m2] ** 2 / es[m2] ** 2); ec_2p2 = 1 / np.sqrt(np.sum(Ps[m2] ** 2 / es[m2] ** 2))
print(f"   device 2p2 alone (3 V and 4 V): c = {c_2p2:.3f} +- {ec_2p2:.3f} per mW;"
      f" exponent n in ln(R_low/R) ~ V^n between the two: {np.log(xs[m2][1]/xs[m2][0])/np.log(rows[3][5]/rows[2][5]):.1f},"
      f" in ~ P^m: {np.log(xs[m2][1]/xs[m2][0])/np.log(Ps[m2][1]/Ps[m2][0]):.2f}")

# ---------------------------------------------------------------------------------------------
print("\n6) noise and resolution during the programming pulse")
print("   shot | CH1 range, step, noise (mV) | CH1 on the pulse (mV) | single point dR/R | mean of 10 points (100 ns) | smallest step between two 100 ns halves (2 sigma)")
for g in ("R2C5", "R5C5", "2p2 3V", "2p2 4V", "2p2 5V"):
    S = shots[g]
    V1 = S["v1"][S["masks"][1]][-6:].mean() if g != "2p2 5V" else S["v1"][S["masks"][1]][:3].mean()
    R = R_of(S["V"][1], V1, S["eta"])
    noise = S["z"]["s1"]
    single = (1 + 100 / R) * noise / V1
    print(f"   {g:7s} | {float(S['P']['ch1_range_V'])*1e3:.0f}, {S['step1']*1e3:.3f}, {noise*1e3:.3f} | {V1*1e3:.2f} | {single*100:.2f} % ({single*R:.0f} Ohm)"
          f" | {single/np.sqrt(10)*100:.2f} % | {2*np.sqrt(2)*single/np.sqrt(10)*100:.2f} % ({2*np.sqrt(2)*single/np.sqrt(10)*R:.0f} Ohm)")
    out[f"resolution_{g}"] = [float(noise * 1e3), float(V1 * 1e3), float(single)]
# readout levels: where the resolution is worst
for g in ("R5C5", "R2C5", "2p2 4V"):
    S = shots[g]
    V1 = S["v1"][S["masks"][2]].mean()
    print(f"   {g:7s} readout {S['entered'][2]} V: CH1 = {V1*1e3:.3f} mV, noise {S['z']['s1']*1e3:.3f} mV -> single point {S['z']['s1']/V1*100:.0f} %,"
          f" zero-level shift {abs(S['z1_shift'])*1e3:.3f} mV = {abs(S['z1_shift'])/V1*100:.1f} % of the signal")

# slope of CH1 during the last 200 ns of the R5C5 pulse (is the resistance still changing?)
S = shots["R5C5"]
t, v1 = S["t"], S["v1"]
corr = v1 - parasitic(S, kern["R5C5"]["kp"])
m = (t > S["te"][2] - 0.21) & (t < S["te"][2] - 0.012)
for lab, y in (("raw", v1), ("parasitic-corrected", corr)):
    A = np.vstack([t[m] - t[m].mean(), np.ones(m.sum())]).T
    p, res, *_ = np.linalg.lstsq(A, y[m] * 1e3, rcond=None)
    s = np.sqrt(res[0] / (m.sum() - 2)); es = s / np.sqrt(np.sum(A[:, 0] ** 2))
    print(f"   R5C5, last 200 ns of the pulse ({m.sum()} points), {lab}: CH1 = {p[1]:.3f} mV, slope {p[0]:+.2f} +- {es:.2f} mV/us"
          f" -> dR/R over 200 ns = {-p[0]*0.2/p[1]*100:+.1f} +- {es*0.2/p[1]*100:.1f} %")
    out[f"r5c5_slope_{lab.split('-')[0]}"] = [float(p[1]), float(p[0]), float(es)]

# ---------------------------------------------------------------------------------------------
#  figure 1: the R5C5 shot
# ---------------------------------------------------------------------------------------------
S = shots["R5C5"]; F = fits["R5C5"]; kp = kern["R5C5"]["kp"]
t, v1, vin = S["t"], S["v1"], S["vin"]
fig, axs = plt.subplots(2, 1, figsize=(6.5, 6.0), gridspec_kw=dict(height_ratios=[1.15, 1], hspace=0.42))
ax = axs[0]
m = (t > -0.1) & (t < 1.25)
g_pre = S["eta"] * 100 / (51.0e3 + 100)                      # report: constant 51 kOhm
ax.plot(t[m], v1[m] * 1e3, "o", color=GREY, ms=3.2, mfc="none", mew=0.8, label="CH1 measured")
ax.plot(t[m], g_pre * vin[m] * 1e3, "--", color=ORANGE, lw=1.6, label=r"constant 51 k$\Omega$ (report)")
tt = np.linspace(-0.1, 1.25, 1400)
segv = np.where(tt < S["te"][0], 0, np.where(tt < S["te"][1], 0, np.where(tt < S["te"][2], 1, 2)))
gfit = S["eta"] * 100 / (F["R"] + 100)
lev = np.where(tt < S["te"][0], 0.0, (gfit * S["V"])[segv])
model = lev * 1e3 + parasitic(S, kp, tt) * 1e3
ok = np.ones_like(tt, bool)
for e in S["te"]:
    ok &= ~((tt > e - 0.02) & (tt < e + 0.035))
model[~ok] = np.nan
ax.plot(tt, model, "-", color=BLUE, lw=2.0, label="resistive + parasitic fit")
ax.plot(tt, np.where(ok, lev * 1e3, np.nan), ":", color=VERM, lw=1.8, label="resistive part of the fit")
ax.axhline(0, color=BLACK, lw=0.6)
ax.set_xlabel(r"time ($\mu$s)"); ax.set_ylabel(r"transmitted signal (mV)")
ax.set_ylim(-4.6, 15.5); ax.set_xlim(-0.1, 1.25)
ax.legend(loc="upper right", handlelength=1.8, labelspacing=0.2, borderaxespad=0.1)
ax.text(0.015, 0.94, "a", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top")

ax = axs[1]
mp = S["masks"][1]
Rraw = R_of(S["V"][1], v1[mp], S["eta"]) / 1e3
Rcor = R_of(S["V"][1], (v1 - parasitic(S, kp))[mp], S["eta"]) / 1e3
tp = (t[mp] - S["te"][1]) * 1e3
sig = (Rcor * 1e3 + 100) * S["z"]["s1"] / (v1 - parasitic(S, kp))[mp] / 1e3
ax.plot(tp, Rraw, "o", color=GREY, ms=3.2, mfc="none", mew=0.8, label="point by point, raw")
ax.errorbar(tp, Rcor, yerr=sig, fmt="s", color=BLUE, ms=3.6, lw=0.9, capsize=0, label="parasitic removed")
Rp, eRp = F["R"][1] / 1e3, F["tot"][1] / 1e3
ax.axhspan(Rp - eRp, Rp + eRp, color=SKY, alpha=0.35, lw=0)
ax.axhspan((R0_5 - eR0_5) / 1e3, (R0_5 + eR0_5) / 1e3, color=GREEN, alpha=0.25, lw=0)
ax.text(322, R0_5 / 1e3, r"low voltage: %.1f $\pm$ %.1f k$\Omega$" % (R0_5 / 1e3, eR0_5 / 1e3), color=GREEN, ha="right", va="center", fontsize=12.5)
ax.text(322, Rp + 2.3, r"9 V: %.1f $\pm$ %.1f k$\Omega$" % (Rp, eRp), color=BLUE, ha="right", va="bottom", fontsize=12.5)
ax.axhline(51.0, color=ORANGE, ls="--", lw=1.4)
ax.text(128, 46.5, r"report: 51 k$\Omega$", color=ORANGE, ha="left", va="center", fontsize=12.5)
ax.set_xlabel("time after the start of the pulse (ns)"); ax.set_ylabel(r"$R$ of R5C5 (k$\Omega$)")
ax.set_ylim(36, 70); ax.set_xlim(20, 330)
ax.legend(loc="lower right", handlelength=1.2, labelspacing=0.2, borderaxespad=0.1)
ax.text(0.015, 0.94, "b", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top")
save(fig, "G2b_fig1_r5c5_pulse")

# ---------------------------------------------------------------------------------------------
out.update(dict(
    kernels={k: dict(kp=[float(x) for x in kern[k]["kp"]], ekp=[float(x) for x in kern[k]["ekp"]], rms=float(kern[k]["rms"])) for k in ("R2C5", "R5C5", "2p2")},
    shots={g: {k: [float(x) for x in fits[g][k]] for k in ("R", "stat", "zero", "vin", "tot", "Vdev", "P", "V")} for g in ("R2C5", "R5C5", "2p2 3V", "2p2 4V")},
    R5C5_low=[float(R0_5), float(eR0_5)],
    heating=[dict(shot=r[0], R_low=float(r[1]), eR_low=float(r[2]), R_pulse=float(r[3]), eR_pulse=float(r[4]), Vdev=float(r[5]),
                  P_mW=float(r[6]), x=float(r[7]), ex=float(r[8])) for r in rows],
    c_all=[float(c_all), float(ec_all)], c_2p2=[float(c_2p2), float(ec_2p2)]))
with open(os.path.join(HERE, "results_01.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n  wrote", os.path.join(HERE, "results_01.json"))
