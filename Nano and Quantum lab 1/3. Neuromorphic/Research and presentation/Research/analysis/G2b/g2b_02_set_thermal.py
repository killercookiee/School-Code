"""
g2b_02_set_thermal.py : step 2 of the G2b analysis (device 2p2, data of the supervisor).

  * voltage and power on the device from the circuit (50 ohm source, device, 50 ohm load),
  * thermometer: slope of ln R(T) of R5C5 (ANOTHER device, Task 3) in the insulating state,
  * global fits of the high-resistance state under 3 V, 4 V and 5 V pulses (the 5 V shots only up to
    the drop) with a shared linear parasitic response and
        model T : Joule heating, tau dx/dt = -x + c P(t), x = ln(R0/R)      (lumped thermal model)
        model T0: the same with tau -> 0 (instantaneous heating)
        model F : instantaneous field effect, x = V_device / V_c           (Zener-type law of Posa 2023)
  * incubation time and energy of the set transition in the 15 shots at 5 V,
  * what the lumped model predicts for 4 V and 5 V (steady state, runaway threshold, delay).
Writes figures/G2b/G2b_fig2_set_transition.(pdf|png) and analysis/G2b/results_02.json.

Usage (from any folder):  python g2b_02_set_thermal.py      (about 2 minutes)
"""
import json
import os

import numpy as np
from scipy.optimize import least_squares, brentq

from g2b_common import (DATA, HERE, Z0, plt, save, read_pulse, R_of, load_shot, parasitic, thermal_x, sup_files,
                        device_voltage, BLACK, ORANGE, SKY, GREEN, BLUE, VERM, PURPLE, GREY)

out = {}
fs = sup_files()
get = lambda key: [f for f in fs if key in f][0]

# ---------------------------------------------------------------------------------------------
print("1) thermometer: ln R(T) of R5C5 on the heating branch (Task 3, another device than 2p2)")
rows = []
with open(os.path.join(DATA, "task_3_measurement", "task_3_r5c5_RT.txt")) as f:
    for ln in f:
        if ln[0] in "#t":
            continue
        p = ln.split("\t")
        rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
d = np.array(rows)
Tc, Rt = d[:, 5], d[:, 8] / (d[:, 9] + 0.33e-6)          # current offset as in the report
imax = int(np.argmax(np.convolve(Tc, np.ones(9) / 9, mode="same")[5:-5]) + 5)
heat = np.arange(len(d)) <= imax
for lab, (a, b) in (("30-55 C", (30, 55)), ("25-45 C", (25, 45)), ("45-55 C", (45, 55))):
    m = heat & (Tc > a) & (Tc < b)
    A = np.vstack([Tc[m], np.ones(m.sum())]).T
    p, res, *_ = np.linalg.lstsq(A, np.log(Rt[m]), rcond=None)
    s = np.sqrt(res[0] / (m.sum() - 2)); eb = s / np.sqrt(np.sum((Tc[m] - Tc[m].mean()) ** 2))
    Tm = np.mean(Tc[m]) + 273.15
    print(f"   {lab}: d ln R/dT = {p[0]*100:.2f} +- {eb*100:.2f} %/K -> T1 = {-1/p[0]:.1f} K;"
          f" activation energy E_a = k T^2 |d ln R/dT| = {8.617e-5*Tm**2*(-p[0]):.3f} eV")
    if lab == "30-55 C":
        T1 = -1 / p[0]; eT1 = eb / p[0] ** 2
T1_sys = 3.0   # K: spread between the temperature windows (the curve is not a pure exponential in T)
T_IMT, T0 = 60.7, 24.5
print(f"   adopted T1 = {T1:.1f} +- {T1_sys:.0f} K; transition of R5C5 at {T_IMT} C (heating), room {T0} C -> x_IMT = (T_IMT - T0)/T1 = {(T_IMT-T0)/T1:.2f}")
out["T1"] = [float(T1), T1_sys]

# ---------------------------------------------------------------------------------------------
S3, S4 = load_shot(get("11_49_06")), load_shot(get("11_49_46"))
five, seen = [], []
for f in fs:
    if float(read_pulse(f)[0]["pulse_amplitude_V"]) < 4.9:
        continue
    S = load_shot(f)
    if any(np.array_equal(S["c1"], q) for q in seen):          # 11_56_25 is a copy of 11_56_14
        continue
    seen.append(S["c1"]); five.append(S)
print(f"\n2) {len(five)} different shots at 5 V (one file is an identical copy), readout levels {[S['entered'][2] for S in five]}")
Vd, I, Pw = device_voltage(np.array([S3["V"][1], S4["V"][1], np.mean([S["V"][1] for S in five])]), np.array([29e3, 26.5e3, 25e3]))
print(f"   input level (V into 50 ohm) 3 V, 4 V (clipped, reconstructed), 5 V: {S3['V'][1]:.3f}, {S4['V'][1]:.3f}, {np.mean([S['V'][1] for S in five]):.3f}"
      f" +- {np.std([S['V'][1] for S in five]):.3f} V")
print(f"   V_device = 2 V_in R/(R + 100 ohm): {np.round(Vd, 2).tolist()} V for R = 29, 26.5, 25 kOhm (the drop on the 100 ohm is {100/25e3*100:.1f} %);"
      f" power {np.round(Pw*1e3, 2).tolist()} mW")


def pre_drop_mask(S, exclude_last=True):
    """pre-pulse plateau + the points of the 5 V plateau before the resistance drop (raw R < 19 kOhm);
    the last point before the drop is left out, in most shots it is already lower than the two before"""
    raw = R_of(S["vin"], S["v1"], S["eta"])
    idx = np.where(S["masks"][1])[0]
    drop = idx[np.where(raw[idx] < 19e3)[0][0]]
    S["i_drop"] = drop
    return S["masks"][0] | (S["masks"][1] & (np.arange(len(raw)) < drop - (1 if exclude_last else 0)))


DT = 0.002
tgA = np.arange(-0.1, 2.45, DT); vA = np.array([np.interp(tgA, S["t"], S["vin"]) for S in (S3, S4)])
tgB = np.arange(-0.1, 0.34, DT); vB = np.array([np.interp(tgB, S["t"], S["vin"]) for S in five])
mA = [S["masks"][0] | S["masks"][1] | S["masks"][2] for S in (S3, S4)]
mB = [pre_drop_mask(S) for S in five]
ydata = np.concatenate([S["v1"][m] * 1e3 for S, m in zip((S3, S4), mA)] + [S["v1"][m] * 1e3 for S, m in zip(five, mB)])
n5 = sum(int((m & S["masks"][1]).sum()) for S, m in zip(five, mB))
print(f"   global fit: {len(ydata)} points ({n5} of them on the 5 V plateau before the drop)")


def x_of(kind, par, vin, R0, tg=None):
    """x = ln(R0/R) on the time grid for the three models"""
    if kind == "F":                                   # x = V_dev / V_c, solved with one iteration (R >> 100 ohm)
        x = 2 * vin / par[0]
        R = R0 * np.exp(-x)
        return 2 * vin * R / (R + 2 * Z0) / par[0]
    c, tau = par
    return thermal_x(vin, R0, c, tau, DT)


def model(kind, R0s, par, kp):
    outm = []
    xA = [x_of(kind, par, vA[k], R0s[k]) for k in range(2)]
    xB = x_of(kind, par, vB, R0s[2])
    for k, (S, m) in enumerate(zip((S3, S4), mA)):
        R = R0s[k] * np.exp(-np.interp(S["t"][m], tgA, xA[k]))
        outm.append((S["eta"] * 100 / (R + 100) * S["vin"][m] + parasitic(S, kp, S["t"][m])) * 1e3)
    for S, m, x in zip(five, mB, xB):
        R = R0s[2] * np.exp(-np.interp(S["t"][m], tgB, x))
        outm.append((S["eta"] * 100 / (R + 100) * S["vin"][m] + parasitic(S, kp, S["t"][m])) * 1e3)
    return np.concatenate(outm)


KLO, KHI, KSC = [0, 0.005, 0, 0.06], [5, 0.08, 5, 3], [1, 0.03, 0.5, 0.15]
K0 = [1.0, 0.03, 0.7, 0.13]


def run(kind, tau_fixed=None):
    if kind == "F":
        unpack = lambda p: (p[:3] * 1e3, [p[3]], p[4:])
        p0, lo, hi, sc = [33.5, 33.5, 33, 40] + K0, [10, 10, 10, 5] + KLO, [80, 80, 80, 500] + KHI, [30, 30, 30, 40] + KSC
    elif tau_fixed is not None:
        unpack = lambda p: (p[:3] * 1e3, [p[3], tau_fixed], p[4:])
        p0, lo, hi, sc = [33.5, 33.5, 33, 0.1] + K0, [10, 10, 10, 0] + KLO, [80, 80, 80, 1] + KHI, [30, 30, 30, 0.1] + KSC
    else:
        unpack = lambda p: (p[:3] * 1e3, [p[3], p[4]], p[5:])
        p0, lo, hi, sc = [33.5, 33.5, 33, 0.12, 0.04] + K0, [10, 10, 10, 0, 0.002] + KLO, [80, 80, 80, 1, 1] + KHI, [30, 30, 30, 0.1, 0.03] + KSC
    r = least_squares(lambda p: model(kind, *unpack(np.asarray(p))) - ydata, p0, bounds=(lo, hi), x_scale=sc)
    chi2 = float(np.sum(r.fun ** 2)); dof = len(ydata) - len(r.x)
    rms = np.sqrt(chi2 / dof)
    err = np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac))) * rms
    return dict(p=r.x, e=err, chi2=chi2, rms=rms, dof=dof, unpack=unpack)


print("\n3) global fits of the high-resistance state (errors scaled with the rms of the residuals)")
noise = np.mean([S["z"]["s1"] for S in [S3, S4] + five]) * 1e3
fitT, fitF, fitT0 = run("T"), run("F"), run("T", tau_fixed=0.002)
for lab, ft, names in (("T  (heating, tau free)", fitT, ["R0(3V) kOhm", "R0(4V)", "R0(5V)", "c 1/mW", "tau us", "a1 mV/V", "tau1 us", "a2 mV/V", "tau2 us"]),
                       ("T0 (heating, tau = 2 ns)", fitT0, ["R0(3V) kOhm", "R0(4V)", "R0(5V)", "c 1/mW", "a1 mV/V", "tau1 us", "a2 mV/V", "tau2 us"]),
                       ("F  (field, x = V/Vc)", fitF, ["R0(3V) kOhm", "R0(4V)", "R0(5V)", "Vc V", "a1 mV/V", "tau1 us", "a2 mV/V", "tau2 us"])):
    print(f"   model {lab}: chi2 = {ft['chi2']:.2f} mV^2, {ft['dof']} d.o.f., rms = {ft['rms']:.3f} mV (single-point noise {noise:.3f} mV)")
    print("        " + ";  ".join(f"{n} = {v:.3g} +- {s:.2g}" for n, v, s in zip(names, ft["p"], ft["e"])))
print(f"   chi2 differences in units of rms_T^2: T0 - T = {(fitT0['chi2']-fitT['chi2'])/fitT['rms']**2:.1f}, F - T = {(fitF['chi2']-fitT['chi2'])/fitT['rms']**2:.1f}")
print("   profile of chi2 over tau (model T, all other parameters refitted):")
prof = []
for tau in (0.01, 0.02, 0.03, 0.045, 0.07, 0.1, 0.15):
    ft = run("T", tau_fixed=tau)
    prof.append((tau, ft["chi2"], ft["p"][3]))
    print(f"      tau = {tau*1e3:4.0f} ns: chi2 = {ft['chi2']:.2f}  (delta = {(ft['chi2']-fitT['chi2'])/fitT['rms']**2:+.1f} rms^2), c = {ft['p'][3]:.3f} per mW")
R0s, (cT, tauT), kpT = fitT["unpack"](fitT["p"])
ecT, etauT = fitT["e"][3], fitT["e"][4]
_, (Vc,), kpF = fitF["unpack"](fitF["p"])
eVc = fitF["e"][3]
best = min(fitT["chi2"], fitT0["chi2"], fitF["chi2"])
print("   chi2 relative to the best of the three fits: " + ", ".join(f"tau = {t_*1e3:.0f} ns: +{(c2_/best-1)*100:.1f} %" for t_, c2_, _ in prof)
      + f"; tau = 2 ns: +{(fitT0['chi2']/best-1)*100:.1f} %; field law: +{(fitF['chi2']/best-1)*100:.1f} %")
res1 = json.load(open(os.path.join(HERE, "results_01.json")))
c_vals = [fitT0["p"][3]] + [c_ for t_, c2_, c_ in prof if t_ <= 0.03] + [res1["c_2p2"][0]]
c_ad, ec_ad = 0.5 * (min(c_vals) + max(c_vals)), 0.5 * (max(c_vals) - min(c_vals))
TAU_MAX = 0.04
print(f"   -> the three descriptions fit equally well (rms {fitT['rms']:.2f} mV, above the single-point noise because the 15 shots at 5 V scatter).")
print(f"      heating: tau is not resolved, fits with tau = 2..30 ns are equivalent, tau >= 45 ns is worse by >= {(prof[3][1]/best-1)*100:.0f} %: tau < about {TAU_MAX*1e3:.0f} ns")
print(f"      heating coefficient: {np.round(c_vals, 3).tolist()} per mW in these fits and in the plateau fit of step 1 -> adopted c = {c_ad:.2f} +- {ec_ad:.2f} per mW")
Rth = c_ad * T1; eRth = Rth * np.sqrt((ec_ad / c_ad) ** 2 + (T1_sys / T1) ** 2)
Cth_max = TAU_MAX * 1e-6 / ((Rth - eRth) * 1e3)
print(f"      with the thermometer of R5C5: R_th = c T1 = {Rth:.1f} +- {eRth:.1f} K/mW, C_th = tau/R_th < {Cth_max*1e12:.0f} pJ/K")
print(f"      field law: V_c = {Vc:.0f} +- {eVc:.0f} V (statistical)")
out.update(c_adopted=[float(c_ad), float(ec_ad)], tau_max_ns=TAU_MAX * 1e3, Cth_max_pJ_per_K=float(Cth_max * 1e12))
Cth = Cth_max; eCth = 0.0
out.update(fitT=dict(R0=[float(x) for x in R0s], c=[float(cT), float(ecT)], tau_us=[float(tauT), float(etauT)], kp=[float(x) for x in kpT], kp_T0=[float(x) for x in fitT0["p"][4:]],
                     chi2=fitT["chi2"], rms=float(fitT["rms"]), dof=fitT["dof"]),
           fitF=dict(Vc=[float(Vc), float(eVc)], kp=[float(x) for x in kpF], chi2=fitF["chi2"], rms=float(fitF["rms"])),
           fitT0=dict(c=[float(fitT0["p"][3]), float(fitT0["e"][3])], chi2=fitT0["chi2"], rms=float(fitT0["rms"])),
           Rth_K_per_mW=[float(Rth), float(eRth)],
           tau_profile=[[float(a), float(b), float(c)] for a, b, c in prof])

# ---------------------------------------------------------------------------------------------
print("\n4) the set transition in the 5 V shots (R point by point, parasitic of fit T removed)")
R0_5 = R0s[2]
tinc, tplat, Ebefore, Rbefore, Rend, xdrop, Etot = [], [], [], [], [], [], []
for S, xg in zip(five, thermal_x(vB, R0_5, cT, tauT, DT)):
    t, vin = S["t"], S["vin"]
    v1c = S["v1"] - parasitic(S, kpT)
    R = R_of(vin, v1c, S["eta"])
    S["Rcorr"] = R
    pre, pu, ro = S["V"]
    i10 = np.where((vin[:-1] < pre + 0.1 * (pu - pre)) & (vin[1:] >= pre + 0.1 * (pu - pre)) & (t[:-1] > S["te"][1] - 0.06))[0][0]
    t10 = t[i10] + (pre + 0.1 * (pu - pre) - vin[i10]) * 0.01 / (vin[i10 + 1] - vin[i10])
    idx = np.where(S["masks"][1])[0]
    half = R0_5 / 2
    j = idx[np.where(R[idx] < half)[0][0]]
    th = t[j - 1] + (np.log(half) - np.log(R[j - 1])) * 0.01 / (np.log(R[j]) - np.log(R[j - 1]))
    tinc.append((th - t10) * 1e3)
    flat = np.where(S["v2"] > 0.97 * S["v2"].max())[0]
    tplat.append((t[S["i_drop"] - 1] - t[flat[0]]) * 1e3)                    # as in the report: flat top up to the last point before the drop
    Rb = R[idx[idx < S["i_drop"] - 1]]
    Rbefore.append(Rb.mean())
    Rend.append(R[idx[-1]])
    # energy: P = (2 V_in)^2 R/(R + 100)^2; during the edge R is taken from fit T, on the plateau from the data
    tg = np.arange(t10, S["te"][2], 0.001)
    Rg = np.where(tg < t[idx[0]], R0_5 * np.exp(-np.interp(tg, tgB, xg)), np.exp(np.interp(tg, t[idx], np.log(R[idx]))))
    Pg = (2 * np.interp(tg, t, vin)) ** 2 * Rg / (Rg + 100) ** 2
    Ebefore.append(np.sum(Pg[tg < th]) * 1e-9)                               # J  (grid step 1 ns)
    Etot.append(np.sum(Pg) * 1e-9)
    xdrop.append(np.interp(t[S["i_drop"] - 1], tgB, xg))
tinc, tplat, Ebefore, Rbefore, Rend, xdrop, Etot = map(np.array, (tinc, tplat, Ebefore, Rbefore, Rend, xdrop, Etot))
ms = lambda a: f"{a.mean():.3g} +- {a.std(ddof=1):.2g} (min {a.min():.3g}, max {a.max():.3g})"
print(f"   time on the flat top before the drop (definition of the report): {ms(tplat)} ns   [report: about 30 ns]")
print(f"   incubation time, from 10 % of the pulse edge to R = R_HRS/2 = {R0_5/2e3:.1f} kOhm: {ms(tinc)} ns; sampling 10 ns, edge 10-90 % about 30 ns")
print(f"   R before the drop (points >= 35 ns after the edge, last one excluded): {ms(Rbefore/1e3)} kOhm, x = ln(R0/R) = {np.log(R0_5/Rbefore.mean()):.2f}")
kerr = abs(R_of(five[0]["V"][1], 22e-3 - 0.3 * 4.4e-3 * 0.2, 0.96) - R_of(five[0]["V"][1], 22e-3, 0.96))
print(f"   R at the end of the pulse: {ms(Rend/1e3)} kOhm (two shots with a clipped CH1 included: lower limit there)")
Vb, Ib, Pb = device_voltage(np.mean([S["V"][1] for S in five]), Rbefore.mean())
Ve, Ie, Pe = device_voltage(np.mean([S["V"][1] for S in five]), np.median(Rend))
print(f"   before the drop: {Vb:.2f} V, {Ib*1e6:.0f} uA, {Pb*1e3:.2f} mW on the device; at the end of the pulse: {Ve:.2f} V, {Ie*1e3:.2f} mA, {Pe*1e3:.1f} mW")
print(f"   energy delivered to the device up to R_HRS/2: {ms(Ebefore*1e12)} pJ; in the whole pulse: {ms(Etot*1e12)} pJ")
E4 = np.sum((2 * np.interp(np.arange(0.05, 0.35, 0.001), S4["t"], S4["vin"])) ** 2 / 26.8e3) * 1e-9
E3 = np.sum((2 * np.interp(np.arange(0.05, 0.35, 0.001), S3["t"], S3["vin"])) ** 2 / 29.2e3) * 1e-9
print(f"   for comparison, the whole non-switching pulses: 4 V: {E4*1e12:.0f} pJ, 3 V: {E3*1e12:.0f} pJ (pre-pulse and readout levels included: < 3 pJ)")
out.update(t_inc_ns=[float(tinc.mean()), float(tinc.std(ddof=1))], t_plateau_ns=[float(tplat.mean()), float(tplat.std(ddof=1))],
           E_inc_pJ=[float(Ebefore.mean() * 1e12), float(Ebefore.std(ddof=1) * 1e12)], E_pulse_pJ=[float(Etot.mean() * 1e12), float(Etot.std(ddof=1) * 1e12)],
           E_4V_pJ=float(E4 * 1e12), E_3V_pJ=float(E3 * 1e12), R_before_k=[float(Rbefore.mean() / 1e3), float(Rbefore.std(ddof=1) / 1e3)],
           R_end_k=[float(np.median(Rend) / 1e3)], P_before_mW=float(Pb * 1e3), P_end_mW=float(Pe * 1e3), V_before=float(Vb))

# ---------------------------------------------------------------------------------------------
print("\n5) what the lumped model T predicts")
V5 = np.mean([S["V"][1] for S in five]); V4 = S4["V"][1]; V3 = S3["V"][1]
for lab, V, R0 in (("3 V", V3, R0s[0]), ("4 V", V4, R0s[1]), ("5 V", V5, R0s[2])):
    a = c_ad * (2 * V) ** 2 / R0 * 1e3
    ea = a * ec_ad / c_ad
    if a < np.exp(-1):
        xs = brentq(lambda x: x * np.exp(-x) - a, 0, 1)
        txt = f"steady state x = {xs:.2f} (R = {R0*np.exp(-xs)/1e3:.1f} kOhm, dT = {xs*T1:.0f} K)"
    else:
        xi = np.linspace(0, (T_IMT - T0) / T1, 4000)
        td = tauT * np.trapezoid(1 / (a * np.exp(xi) - xi), xi)
        txt = f"no steady state: runaway, x reaches x_IMT after {td*1e3:.0f} ns"
    print(f"   {lab}: a = c (2 V_in)^2 / R0 = {a:.3f} +- {ea:.3f}  (runaway for a > 1/e = 0.368): {txt}")
    out[f"a_{lab[0]}V"] = [float(a), float(ea)]
Vcrit = np.sqrt(R0s[2] / (np.e * c_ad * 1e3)) / 2
eVcrit = Vcrit * 0.5 * ec_ad / c_ad
print(f"   runaway threshold of the model: V_in = sqrt(R0/(e c))/2 = {Vcrit:.1f} +- {eVcrit:.1f} V entered ({2*Vcrit:.0f} +- {2*eVcrit:.0f} V on the device)")
xg4 = thermal_x(vA[1], R0s[1], cT, tauT, DT)
x4_end = np.interp(S4["te"][2] - 0.01, tgA, xg4)
print(f"   x at the end of the 4 V pulse: {x4_end:.3f} (dT = {x4_end*T1:.0f} K); x at the last point before the drop at 5 V: {ms(xdrop)}"
      f" (dT = {xdrop.mean()*T1:.0f} K); transition of R5C5 needs dT = {T_IMT-T0:.0f} K")
print(f"   ratio (T_IMT - T0) / (average temperature rise at the drop) = {(T_IMT-T0)/(xdrop.mean()*T1):.1f}")
# a 4 V pulse of unlimited length in model T
xobs_drop = np.log(R0_5 / Rbefore.mean())
print(f"   measured before the drop: x = {xobs_drop:.2f} -> average temperature rise x T1 = {xobs_drop*T1:.0f} K; needed for the transition: {T_IMT-T0:.0f} K,"
      f" ratio {(T_IMT-T0)/(xobs_drop*T1):.1f}")
out.update(V_crit_entered=[float(Vcrit), float(eVcrit)], x_4V_end=float(x4_end), x_drop_model=[float(xdrop.mean()), float(xdrop.std(ddof=1))], x_drop_obs=float(xobs_drop))

# scan of the one-node model: which (c, tau) switch at 5 V within the observed time, and what do they do at 4 V?
print("   scan of (c, tau): 5 V must reach x_IMT within 110 ns after the 10 % point of the edge, 4 V must not reach it in the pulse")
x_imt = (T_IMT - T0) / T1
tg = np.arange(-0.03, 0.36, 0.001)
def trace(S, R0):
    v = np.interp(tg + S["te"][1], S["t"], S["vin"])
    return v
v5, v4 = trace(five[0], R0_5), trace(S4, R0s[1])
found = []
for c_ in np.arange(0.06, 1.01, 0.02):
    for tau_ in (0.002, 0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.2, 0.3):
        x5 = thermal_x(v5, R0_5, c_, tau_, 0.001); x4 = thermal_x(v4, R0s[1], c_, tau_, 0.001)
        pl5 = tg < 0.118
        hit5 = np.where((x5 >= x_imt) & pl5)[0]
        pl4 = (tg > 0.035) & (tg < 0.118)
        if len(hit5) and tg[hit5[0]] + 0.015 < 0.110 and x4[pl4].max() < x_imt:
            found.append((c_, tau_, tg[hit5[0]] * 1e3, 1 - np.exp(-x4[pl4].mean())))
if found:
    fa = np.array(found)
    print(f"      {len(found)} grid points qualify: c = {fa[:,0].min():.2f}..{fa[:,0].max():.2f} per mW, tau = {fa[:,1].min()*1e3:.0f}..{fa[:,1].max()*1e3:.0f} ns;"
          f" for all of them the 4 V pulse lowers R by {fa[:,3].min()*100:.0f}..{fa[:,3].max()*100:.0f} % on the plateau (measured: 14-20 %)")
    out["scan"] = dict(n=len(found), c=[float(fa[:, 0].min()), float(fa[:, 0].max())], tau_ns=[float(fa[:, 1].min() * 1e3), float(fa[:, 1].max() * 1e3)],
                       drop4=[float(fa[:, 3].min()), float(fa[:, 3].max())])
else:
    print("      no grid point qualifies")
    out["scan"] = dict(n=0)

# ---------------------------------------------------------------------------------------------
print("\n6) resistance at the end of the readout (1.3-1.9 us after the pulse) versus readout level: the slow nonlinearity")
ro, Rro, Rro2 = [], [], []
for S in five:
    t = S["t"]
    m = (t > S["te"][2] + 1.3) & (t < S["te"][2] + 1.9)
    ro.append(S["V"][2])
    Rro.append(R_of(S["v2"][m].mean(), S["v1"][m].mean(), S["eta"]))                       # zero level from before the trigger
    Rro2.append(R_of(S["v2"][m].mean() - S["z2_shift"], S["v1"][m].mean() - S["z1_shift"], S["eta"]))   # zero level from after the sequence
ro, Rro, Rro2 = map(np.array, (ro, Rro, Rro2))
Vro = 2 * ro * Rro / (Rro + 100)
for lab, Rr in (("zero level before the trigger", Rro), ("zero level after the sequence", Rro2)):
    for law, X in (("ln R = ln R00 - V/Vc", Vro), ("ln R = ln R00 - c P", Vro ** 2 / Rr * 1e3)):
        A = np.vstack([X, np.ones(len(X))]).T
        p, res, *_ = np.linalg.lstsq(A, np.log(Rr), rcond=None)
        s = np.sqrt(res[0] / (len(X) - 2)); es = s / np.sqrt(np.sum((X - X.mean()) ** 2))
        val = f"Vc = {-1/p[0]:.0f} V ({-1/(p[0]-es):.0f}..{-1/(p[0]+es):.0f})" if "Vc" in law else f"c = {-p[0]:.3f} +- {es:.3f} per mW"
        print(f"   {lab}; {law}: R00 = {np.exp(p[1])/1e3:.1f} kOhm, {val}, scatter of ln R {s*100:.1f} %")
        out[f"readout_{'F' if 'Vc' in law else 'T'}_{'before' if 'before' in lab else 'after'}"] = [float(p[0]), float(es), float(np.exp(p[1]))]
print("   (single shots, no repetition; the two zero levels differ by 2-5 % of the signal at 0.6 V)")

# the two laws on the three pulse levels (plateau means of step 1 for 3 V and 4 V, value before the drop for 5 V)
h = {r["shot"]: r for r in res1["heating"]}
Vp = np.array([h["2p2 3V"]["Vdev"], h["2p2 4V"]["Vdev"], Vb])
xp = np.array([h["2p2 3V"]["x"], h["2p2 4V"]["x"], xobs_drop])
ep = np.array([h["2p2 3V"]["ex"], h["2p2 4V"]["ex"], np.hypot(Rbefore.std(ddof=1) / Rbefore.mean(), 0.04)])
print("\n7) x = ln(R0/R) at the three pulse levels: " + ", ".join(f"{v:.1f} V: {a:.3f} +- {b:.3f}" for v, a, b in zip(Vp, xp, ep)))
for lab, X in (("x = V/V_c (field)", Vp), ("x = k V^2 (instantaneous Joule heating)", Vp ** 2)):
    k = np.sum(xp * X / ep ** 2) / np.sum(X ** 2 / ep ** 2)
    chi = np.sum(((xp - k * X) / ep) ** 2)
    print(f"   {lab}: chi2 = {chi:.1f} for 2 d.o.f." + (f", V_c = {1/k:.0f} V" if "field" in lab else f", k = {k*1e3:.2f} per 1000 V^2"))
    out["law_" + ("F" if "field" in lab else "T")] = [float(k), float(chi)]
print("   (the 5 V value was measured 35-55 ns after the edge; a thermal lag would lower it, so the comparison does not exclude heating)")

# ---------------------------------------------------------------------------------------------
#  figure 2
# ---------------------------------------------------------------------------------------------
fig, axs = plt.subplots(2, 1, figsize=(6.5, 6.9), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.36))
ax = axs[0]
for k, S in enumerate(five):
    idx = np.where(S["masks"][1])[0]
    top = S["c1"] >= S["c1"].max() - 1e-9
    if top.sum() >= 3:                                  # CH1 clipped in the low state (two shots): not shown there
        idx = idx[~top[idx]]
    ax.plot((S["t"][idx] - S["te"][1]) * 1e3, S["Rcorr"][idx] / 1e3, "-", color=VERM, lw=0.7, alpha=0.55, marker="o", ms=2.6,
            label="5 V, 15 shots" if k == 0 else None)
for S, col, mk, lab in ((S4, BLUE, "s", "4 V"), (S3, GREEN, "^", "3 V")):
    idx = np.where(S["masks"][1] & (S["t"] < S["te"][2] - 0.03))[0]
    v1c = S["v1"] - parasitic(S, kpT)
    R = R_of(S["vin"], v1c, S["eta"])
    sig = (R + 100) * S["z"]["s1"] / v1c
    ax.errorbar((S["t"][idx] - S["te"][1]) * 1e3, R[idx] / 1e3, yerr=sig[idx] / 1e3, fmt=mk, color=col, ms=4.5, lw=0.9, label=lab)
for k, (S, col) in enumerate(((S3, GREEN), (S4, BLUE))):
    xg = thermal_x(vA[k], R0s[k], cT, tauT, DT)
    m = (tgA > S["te"][1] - 0.03) & (tgA < S["te"][2] - 0.012)
    ax.plot((tgA[m] - S["te"][1]) * 1e3, R0s[k] * np.exp(-xg[m]) / 1e3, "-", color=col, lw=1.8)
xg = thermal_x(np.where(tgB > five[0]["te"][1] + 0.03, V5, vB[0]), R0_5, cT, tauT, DT)
m = tgB > five[0]["te"][1] - 0.03
ax.plot((tgB[m] - five[0]["te"][1]) * 1e3, R0_5 * np.exp(-xg[m]) / 1e3, "-", color=BLACK, lw=1.8, label="heating model T")
for V, R0, col in ((V3, R0s[0], GREEN), (V4, R0s[1], BLUE), (V5, R0s[2], BLACK)):
    ax.plot([35, 128], [R0 * np.exp(-2 * V / Vc) / 1e3] * 2, ":", color=col, lw=1.6, label="field law F" if col == BLACK else None)
ax.axvspan(-30, 35, color="#eeeeee", lw=0)
ax.text(2, 17.5, "edge:\nnot evaluated", fontsize=12.5, ha="center", va="center", color=GREY)
ax.set_yscale("log"); ax.set_ylim(4.5, 40); ax.set_xlim(-30, 135)
from matplotlib.ticker import NullFormatter
ax.yaxis.set_minor_formatter(NullFormatter())
ax.set_yticks([5, 10, 20, 30]); ax.set_yticklabels(["5", "10", "20", "30"])
ax.set_xlabel("time after the middle of the rising edge (ns)"); ax.set_ylabel(r"$R$ of device 2p2 (k$\Omega$)")
ax.legend(loc="lower left", bbox_to_anchor=(0.0, 0.0), ncol=1, handlelength=1.8, labelspacing=0.25, frameon=True, framealpha=0.9, edgecolor="none")
ax.text(0.975, 0.96, "a", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top", ha="right")

ax = axs[1]
vv = np.linspace(0, 12.6, 300)
ax.plot(vv, vv / Vc, ":", color=BLACK, lw=1.8, label=r"field law, $x=V/V_c$")
aa = c_ad * vv ** 2 / np.mean(R0s) * 1e3
xs = np.array([brentq(lambda x: x * np.exp(-x) - a, 0, 1) if a < np.exp(-1) else np.nan for a in aa])
ax.plot(vv, xs, "-", color=BLACK, lw=1.8, label="heating, steady state")
x0 = np.log(np.exp(out["readout_F_before"][2] * 0 + np.log(out["readout_F_before"][2])) / Rro)
ax.plot(Vro, x0, "D", color=GREY, ms=4.5, mfc="none", mew=1.1, label=r"readout levels, after 1.5 $\mu$s")
for r in res1["heating"]:
    if r["shot"].startswith("2p2"):
        col, mk = (GREEN, "^") if "3V" in r["shot"] else (BLUE, "s")
        ax.errorbar(r["Vdev"], r["x"], yerr=r["ex"], fmt=mk, color=col, ms=6, capsize=3, label=f"{r['shot'][4]} V pulse, plateau mean")
ax.errorbar(Vb, np.log(R0_5 / Rbefore.mean()), yerr=np.hypot(Rbefore.std(ddof=1) / Rbefore.mean(), 0.04), fmt="o", color=VERM, ms=6, capsize=3,
            label="5 V pulse, before the drop")
ax.axvline(2 * Vcrit, color=GREY, lw=1.0, ls="--")
ax.text(2 * Vcrit + 0.15, 0.66, "runaway\nof the\none-node\nheating\nmodel", fontsize=12.5, ha="left", va="center", color=GREY)
ax.set_xlim(0, 15.2); ax.set_ylim(0, 1.05)
ax.set_xlabel("voltage on the device (V)"); ax.set_ylabel(r"$x=\ln(R_0/R)$")
ax.legend(loc="upper left", bbox_to_anchor=(0.06, 1.0), handlelength=1.8, labelspacing=0.25)
ax.text(0.015, 0.96, "b", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top")
save(fig, "G2b_fig2_set_transition")

with open(os.path.join(HERE, "results_02.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n  wrote", os.path.join(HERE, "results_02.json"))
