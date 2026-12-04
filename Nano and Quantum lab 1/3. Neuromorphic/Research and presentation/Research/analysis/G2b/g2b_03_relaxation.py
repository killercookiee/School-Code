"""
g2b_03_relaxation.py : step 3 of the G2b analysis: relaxation of device 2p2 after the 5 V pulse.

  * recovery times t50, t90 exactly as in the report (50 ns moving average, log R from its minimum to
    its end value), from the raw signal and after removing the parasitic response of the chip,
  * fits of ln R(t) of every shot with (a) a single exponential, (b) a stretched exponential,
  * (c) one global fit of all readout levels with the heat-balance model
          tau dx/dt = -x + c_r P(t),   x = ln(R00/R),   P = (2 V_read)^2 R/(R + 100 ohm)^2
    (two shared parameters tau, c_r; per shot the start value x(0) and R00),
  * the holding voltage of model (c), and the comparison with the DC reset point of R5C5.
Needs results_01.json and results_02.json (run g2b_01 and g2b_02 first).
Writes figures/G2b/G2b_fig3_relaxation.(pdf|png) and analysis/G2b/results_03.json.

Usage (from any folder):  python g2b_03_relaxation.py
"""
import json
import os

import numpy as np
from scipy.optimize import least_squares, curve_fit, brentq

from g2b_common import (HERE, Z0, plt, save, read_pulse, R_of, load_shot, parasitic, sup_files, smooth,
                        BLACK, ORANGE, SKY, GREEN, BLUE, VERM, PURPLE, GREY)

r1 = json.load(open(os.path.join(HERE, "results_01.json")))
r2 = json.load(open(os.path.join(HERE, "results_02.json")))
KERNELS = {"fit T": r2["fitT"]["kp"], "fit T0": r2["fitT"]["kp_T0"], "fit F": r2["fitF"]["kp"], "plateau fit": r1["kernels"]["2p2"]["kp"]}
out = {}

five, seen = [], []
for f in sup_files():
    P = read_pulse(f)[0]
    if float(P["pulse_amplitude_V"]) < 4.9 or float(P["ch1_range_V"]) < 0.16:      # as in the report: the two shots with a clipped CH1 are left out
        continue
    S = load_shot(f)
    if any(np.array_equal(S["c1"], q) for q in seen):
        continue
    seen.append(S["c1"]); five.append(S)
levels = np.array([S["entered"][2] for S in five])
print(f"{len(five)} shots, readout levels {levels.tolist()} V (entered), i.e. {np.round(2*np.array([S['V'][2] for S in five]), 2).tolist()} V open-circuit")


# ---------------------------------------------------------------------------------------------
def recovery_times(S, v1):
    """t50 and t90 as defined in the report (make_figures.py, task4_supervisor)"""
    t, v2 = S["t"], S["v2"]
    pa, ro = S["entered"][1], S["entered"][2]
    hi = np.where(v2 > (pa + ro) / 2)[0]
    t_end = t[hi[-1]]
    t_stop = t_end + 60 / 30 - 0.08
    R = R_of(smooth(v2, 5), smooth(v1, 5), S["eta"])
    m = (t > t_end + 0.03) & (t < t_stop)
    tr, Rr = t[m] - t_end, R[m]
    Rend = np.median(Rr[tr > tr[-1] - 0.4])
    imin = int(np.argmin(Rr[:40])); Rmin = Rr[imin]
    L0, L1 = np.log10(Rmin), np.log10(Rend)
    tq = []
    for fr in (0.5, 0.9):
        k = np.where((np.log10(Rr) >= L0 + fr * (L1 - L0)) & (np.arange(len(Rr)) > imin))[0]
        tq.append(tr[k[0]] * 1e3)
    return tq[0], tq[1], Rmin, Rend


print("\n1) recovery times with the definition of the report (ns)")
print("   readout | raw: t50 t90 Rmin Rend (kOhm) | parasitic removed (kernel of fit T): t50 t90 Rmin Rend | t50 with the other three kernels")
tab = []
for S in five:
    raw = recovery_times(S, S["v1"])
    cor = {k: recovery_times(S, S["v1"] - parasitic(S, kp)) for k, kp in KERNELS.items()}
    c = cor["fit T"]
    tab.append((S["entered"][2], raw[0], raw[1], c[0], c[1], min(v[0] for v in cor.values()), max(v[0] for v in cor.values()), raw[2], c[2], c[3]))
    print(f"   {S['entered'][2]:.2f} V | {raw[0]:5.0f} {raw[1]:5.0f} {raw[2]/1e3:5.1f} {raw[3]/1e3:5.1f} | {c[0]:5.0f} {c[1]:5.0f} {c[2]/1e3:5.1f} {c[3]/1e3:5.1f} |"
          + " ".join(f"{cor[k][0]:5.0f}" for k in ("fit T0", "fit F", "plateau fit")))
tab = np.array(tab)
low = tab[:, 0] <= 1.0
print(f"   t50 for readout <= 0.95 V ({low.sum()} shots): raw {tab[low,1].mean():.0f} +- {tab[low,1].std(ddof=1):.0f} ns   [report: 0.12 +- 0.03 us];"
      f" parasitic removed {tab[low,3].mean():.0f} +- {tab[low,3].std(ddof=1):.0f} ns (kernel choice: {tab[low,5].mean():.0f}..{tab[low,6].mean():.0f} ns)")
print(f"   t50 at 2.0 V: raw {tab[-1,1]:.0f} ns [report: 1.05 us], parasitic removed {tab[-1,3]:.0f} ns ({tab[-1,5]:.0f}..{tab[-1,6]:.0f})")
print(f"   R minimum after the pulse: raw {tab[low,7].mean()/1e3:.1f} kOhm, parasitic removed {tab[low,8].mean()/1e3:.1f} kOhm (low readout levels)")
out["t50_low"] = dict(raw=[float(tab[low, 1].mean()), float(tab[low, 1].std(ddof=1))], corrected=[float(tab[low, 3].mean()), float(tab[low, 3].std(ddof=1))],
                      kernel_range=[float(tab[low, 5].mean()), float(tab[low, 6].mean())])
out["table"] = [[float(x) for x in row] for row in tab]


# ---------------------------------------------------------------------------------------------
def relax_data(S, kp, guard=0.035):
    t = S["t"]
    m = (t > S["te"][2] + guard) & (t < S["t4"] - 0.03)
    v1c = (S["v1"] - parasitic(S, kp))[m]
    R = R_of(S["v2"][m], v1c, S["eta"])
    good = (v1c > 2 * S["z"]["s1"]) & (R > 0)
    sig = (1 + 100 / np.where(good, R, 1)) * S["z"]["s1"] / np.where(good, v1c, 1)
    return (t[m] - S["te"][2])[good], np.log(R[good]), sig[good]


kpT = KERNELS["fit T"]
data = [relax_data(S, kpT) for S in five]

print("\n2) fits of ln R(t) of every shot: (a) L - A exp(-t/tau), (b) L - A exp(-(t/tau)^beta)")
fa = lambda t, L, A, tau: L - A * np.exp(-t / tau)
fb = lambda t, L, A, tau, beta: L - A * np.exp(-(t / tau) ** beta)
res_ab = []
for S, (t, y, s) in zip(five, data):
    pa, _ = curve_fit(fa, t, y, p0=[y[-30:].mean(), 1.2, 0.15], sigma=s, bounds=([8, 0, 0.005], [12, 6, 5]))
    ca = np.sum(((fa(t, *pa) - y) / s) ** 2)
    pb, cb_ = curve_fit(fb, t, y, p0=[pa[0], pa[1], pa[2], 1.5], sigma=s, bounds=([8, 0, 0.005, 0.3], [12, 8, 5, 12]))
    cb = np.sum(((fb(t, *pb) - y) / s) ** 2)
    res_ab.append((S["entered"][2], pa[2], ca / (len(t) - 3), pb[2], pb[3], np.sqrt(cb_[3, 3]), cb / (len(t) - 4), len(t)))
    print(f"   {S['entered'][2]:.2f} V: (a) tau = {pa[2]*1e3:5.0f} ns, chi2/dof = {ca/(len(t)-3):5.2f} | (b) tau = {pb[2]*1e3:5.0f} ns, beta = {pb[3]:4.1f} +- {np.sqrt(cb_[3,3]):.1f},"
          f" chi2/dof = {cb/(len(t)-4):5.2f}")
res_ab = np.array(res_ab)
print(f"   mean chi2/dof: (a) {res_ab[:,2].mean():.1f}, (b) {res_ab[:,6].mean():.1f}; for readout <= 0.95 V: (a) {res_ab[low,2].mean():.1f}, (b) {res_ab[low,6].mean():.1f};"
      f" median beta = {np.median(res_ab[:,4]):.1f} (beta > 1: slower than an exponential at the start, faster at the end)")
out["fits_ab"] = [[float(x) for x in row] for row in res_ab]

# ---------------------------------------------------------------------------------------------
print("\n3) (c) heat-balance model with the readout power, global fit of all shots")
DT = 0.002
tg = np.arange(0.0, 1.96, DT)


def simulate(x0, R00, Vr, c_r, tau, tgrid=tg, dt=DT):
    """x(t) for arrays of shots; start at tgrid[0] = guard time after the falling edge"""
    x0, R00, Vr = (np.atleast_1d(np.asarray(a, float)) for a in (x0, R00, Vr))
    x = np.empty((len(x0), len(tgrid)))
    xn = x0.copy()
    f = np.exp(-dt / tau)
    for n in range(len(tgrid)):
        x[:, n] = xn
        R = R00 * np.exp(-xn)
        Pm = (2 * Vr) ** 2 * R / (R + 2 * Z0) ** 2 * 1e3
        xn = np.clip(xn * f + c_r * Pm * (1 - f), 0, 8)
    return x


Vr = np.array([S["V"][2] for S in five])
ns = len(five)


def resid_c(p):
    c_r, tau = p[0], p[1]
    x0, R00 = p[2:2 + ns], p[2 + ns:] * 1e3
    x = simulate(x0, R00, Vr, c_r, tau)
    outr = []
    for k, (t, y, s) in enumerate(data):
        outr.append((np.log(R00[k]) - np.interp(t - 0.035, tg, x[k]) - y) / s)
    return np.concatenate(outr)


p0 = np.r_[0.3, 0.12, [np.log(np.exp(y[-30:].mean()) / np.exp(y[:2].mean())) for t, y, s in data], [np.exp(y[-30:].mean()) / 1e3 for t, y, s in data]]
lo = np.r_[0.0, 0.01, np.zeros(ns), np.full(ns, 20.0)]
hi = np.r_[5.0, 2.0, np.full(ns, 4.0), np.full(ns, 60.0)]
rc = least_squares(resid_c, p0, bounds=(lo, hi), x_scale=np.r_[0.3, 0.1, np.ones(ns), np.full(ns, 30.0)])
N = len(rc.fun); dof = N - len(rc.x)
chi2c = np.sum(rc.fun ** 2)
err = np.sqrt(np.diag(np.linalg.pinv(rc.jac.T @ rc.jac)) * chi2c / dof)
c_r, tau_r = rc.x[0], rc.x[1]
x0f, R00f = rc.x[2:2 + ns], rc.x[2 + ns:] * 1e3
chi_a = np.sum(res_ab[:, 2] * (res_ab[:, 7] - 3)); chi_b = np.sum(res_ab[:, 6] * (res_ab[:, 7] - 4))
print(f"   {N} points, {len(rc.x)} parameters (2 shared + 2 per shot): chi2/dof = {chi2c/dof:.2f}"
      f"   [(a): {chi_a/(N-3*ns):.2f} with 3 per shot, (b): {chi_b/(N-4*ns):.2f} with 4 per shot]")
print(f"   tau = {tau_r*1e3:.0f} +- {err[1]*1e3:.0f} ns, c_r = {c_r:.3f} +- {err[0]:.3f} per mW (errors scaled with sqrt(chi2/dof))")
print(f"   start values x(0) = ln(R00/R) 35 ns after the edge: {np.round(x0f, 2).tolist()}")
print(f"   R00 (kOhm): {np.round(R00f/1e3, 1).tolist()}")

# the same global fit with the other kernels: systematic error of tau and c_r
alt = {}
for k, kp in KERNELS.items():
    if k == "fit T":
        continue
    data_k = [relax_data(S, kp) for S in five]
    def rk(p, d=data_k):
        x = simulate(p[2:2 + ns], p[2 + ns:] * 1e3, Vr, p[0], p[1])
        return np.concatenate([(np.log(p[2 + ns + j] * 1e3) - np.interp(t - 0.035, tg, x[j]) - y) / s for j, (t, y, s) in enumerate(d)])
    rr = least_squares(rk, rc.x, bounds=(lo, hi), x_scale=np.r_[0.3, 0.1, np.ones(ns), np.full(ns, 30.0)])
    alt[k] = (rr.x[0], rr.x[1], np.sum(rr.fun ** 2) / dof)
    print(f"   kernel '{k}': tau = {rr.x[1]*1e3:.0f} ns, c_r = {rr.x[0]:.3f} per mW, chi2/dof = {alt[k][2]:.2f}")
c_lo, c_hi = min([c_r] + [v[0] for v in alt.values()]), max([c_r] + [v[0] for v in alt.values()])
t_lo, t_hi = min([tau_r] + [v[1] for v in alt.values()]), max([tau_r] + [v[1] for v in alt.values()])
print(f"   -> tau = {tau_r*1e3:.0f} ns (range {t_lo*1e3:.0f}..{t_hi*1e3:.0f}), c_r = {c_r:.2f} per mW (range {c_lo:.2f}..{c_hi:.2f})")
print(f"      compare the high-resistance state: c = {r2['c_adopted'][0]:.2f} +- {r2['c_adopted'][1]:.2f} per mW within 133 ns, tau < {r2['tau_max_ns']:.0f} ns (step 2);"
      f" {-r2['readout_T_before'][0]:.2f} +- {r2['readout_T_before'][1]:.2f} per mW after 1.5 us")

# holding voltage: the unstable fixed point x2 of -x + a exp(x) = 0 must lie above the start value
x0m, R00m = np.median(x0f), np.median(R00f)


def t50_model(V, x0=x0m, R00=R00m, c=c_r, tau=tau_r):
    tl = np.arange(0, 40.0, 0.002)
    x = simulate([x0], [R00], [V], c, tau, tgrid=tl, dt=0.002)[0]
    if x[-1] > 0.5 * x0:
        return np.nan
    xe = x[-1]
    return tl[np.argmax(x <= xe + 0.5 * (x0 - xe))] + 0.035


def holds(V):
    tl = np.arange(0, 60.0, 0.005)
    x = simulate([x0m], [R00m], [V], c_r, tau_r, tgrid=tl, dt=0.005)[0]
    return x[-1] > 0.5 * x0m


Vh = brentq(lambda V: (1.0 if holds(V) else -1.0), 1.0, 12.0, xtol=1e-3)
a_h = c_r * (2 * Vh) ** 2 / R00m * 1e3
print(f"   holding level of the model for the median start value x(0) = {x0m:.2f} (R = {R00m*np.exp(-x0m)/1e3:.1f} kOhm): V_hold = {Vh:.2f} V entered"
      f" = {2*Vh:.1f} V on the device; there a = c_r (2V)^2/R00 = {a_h:.3f} and x(0) exp(-x(0)) = {x0m*np.exp(-x0m):.3f}")
Vh_lo = np.sqrt(x0m * np.exp(-x0m) * R00m / (c_hi * 1e3)) / 2; Vh_hi = np.sqrt(x0m * np.exp(-x0m) * R00m / (c_lo * 1e3)) / 2
print(f"   with the range of c_r: V_hold = {Vh_lo:.1f}..{Vh_hi:.1f} V entered")
Rmin = R00m * np.exp(-x0m)
P_hold = (2 * Vh) ** 2 / Rmin * 1e3
print(f"   power in the device at the holding level: (2 V_hold)^2/R = {P_hold:.1f} mW;  DC reset point of R5C5: 0.29 V x 0.67 mA = {0.29*0.67:.2f} mW"
      f" -> 'DC logic' sqrt(P_reset,DC x R) = {np.sqrt(0.29*0.67e-3*Rmin):.1f} V on the device = {np.sqrt(0.29*0.67e-3*Rmin)/2:.2f} V entered")
print(f"   power at the highest measured readout (2.0 V) just after the pulse: {(2*Vr[-1])**2/(R00f[-1]*np.exp(-x0f[-1]))*1e3:.1f} mW: the device still relaxed")
# empirical law: the recovery rate falls linearly with the readout power, 1/t50 = k0 (1 - (V/V_h)^2)
frate = lambda V, k0, Vh_: k0 * (1 - (V / Vh_) ** 2)
laws = {}
for lab, col in (("raw", 1), ("parasitic removed", 3)):
    y = 1e3 / tab[:, col]                                   # 1/us
    pl, cl = curve_fit(frate, tab[:, 0], y, p0=[9, 2.2], sigma=0.2 * y)        # 20 % scatter of t50 between nominally equal shots
    chi = np.sum(((frate(tab[:, 0], *pl) - y) / (0.2 * y)) ** 2)
    laws[lab] = (pl, np.sqrt(np.diag(cl)), chi)
    print(f"   empirical law 1/t50 = k0 (1 - (V/V_h)^2), {lab}: t50(0) = {1e3/pl[0]:.0f} +- {1e3*np.sqrt(cl[0,0])/pl[0]**2:.0f} ns,"
          f" V_h = {pl[1]:.2f} +- {np.sqrt(cl[1,1]):.2f} V entered ({2*pl[1]:.1f} V on the device), chi2 = {chi:.1f} for {len(y)-2} d.o.f. (20 % errors)")
(k0e, Vhe), (ek0e, eVhe), _ = laws["parasitic removed"]
Ih = 2 * Vhe / (Rmin + 100); Ph = Ih ** 2 * Rmin
print(f"   at V_h the device (R = {Rmin/1e3:.1f} kOhm just after the pulse) carries {Ih*1e3:.2f} mA and dissipates {Ph*1e3:.1f} mW;"
      f" DC reset point of R5C5: 0.29 V, 0.67 mA, 0.19 mW, R_LRS = 0.43 kOhm")
out["rate_law"] = dict(t0_ns=[float(1e3 / k0e), float(1e3 * ek0e / k0e ** 2)], V_h=[float(Vhe), float(eVhe)], I_hold_mA=float(Ih * 1e3), P_hold_mW=float(Ph * 1e3),
                       raw=dict(t0_ns=float(1e3 / laws["raw"][0][0]), V_h=[float(laws["raw"][0][1]), float(laws["raw"][1][1])]))
tm = np.array([t50_model(V) for V in Vr])
print("   t50 of the model at the measured levels (ns): " + ", ".join(f"{V:.2f} V: {a*1e3:.0f}" for V, a in zip(levels, tm)))
print(f"   ratio t50(2.0 V)/t50(<= 0.95 V): model {tm[-1]/np.nanmean(tm[low]):.1f}, data (parasitic removed) {tab[-1,3]/tab[low,3].mean():.1f}, raw {tab[-1,1]/tab[low,1].mean():.1f}")
out.update(model_c=dict(tau_ns=[float(tau_r * 1e3), float(err[1] * 1e3), float(t_lo * 1e3), float(t_hi * 1e3)], c_r=[float(c_r), float(err[0]), float(c_lo), float(c_hi)],
                        chi2_dof=float(chi2c / dof), chi2_dof_a=float(chi_a / (N - 3 * ns)), chi2_dof_b=float(chi_b / (N - 4 * ns)),
                        x0=[float(x) for x in x0f], R00=[float(x) for x in R00f], V_hold=[float(Vh), float(Vh_lo), float(Vh_hi)], P_hold_mW=float(P_hold),
                        t50_model_ns=[float(x * 1e3) for x in tm]))

# ---------------------------------------------------------------------------------------------
#  figure 3: relaxation curves with model (c), and t50 against the readout level
# ---------------------------------------------------------------------------------------------
fig, axs = plt.subplots(2, 1, figsize=(6.5, 6.9), gridspec_kw=dict(height_ratios=[1.2, 1], hspace=0.36))
ax = axs[0]
show = [(0.6, BLUE, "o"), (0.95, SKY, "s"), (1.5, GREEN, "^"), (1.85, ORANGE, "v"), (2.0, VERM, "D")]
xall = simulate(x0f, R00f, Vr, c_r, tau_r)
for lev, col, mk in show:
    k = int(np.argmin(np.abs(levels - lev)))
    t, y, s = data[k]
    tb = np.arange(0.035, 1.9, 0.03)                       # 30 ns bins for display
    yb = np.array([np.mean(y[(t >= a) & (t < a + 0.03)]) for a in tb[:-1]])
    ax.plot((tb[:-1] + 0.015) * 1e3, np.exp(yb) / 1e3, mk, color=col, ms=3.8, mfc="none", mew=1.0, label=f"{lev:.2f} V".replace("0 V", " V") if lev != 1.85 else "1.85 V")
    ax.plot((tg + 0.035) * 1e3, R00f[k] * np.exp(-xall[k]) / 1e3, "-", color=col, lw=1.7)
k = int(np.argmin(np.abs(levels - 2.0)))
t, y, s = data[k]
pa, _ = curve_fit(fa, t, y, p0=[y[-30:].mean(), 1.2, 0.5], sigma=s, bounds=([8, 0, 0.005], [12, 6, 5]))
ax.plot(t * 1e3, np.exp(fa(t, *pa)) / 1e3, "--", color=BLACK, lw=1.3, label="single exp., 2 V")
ax.set_yscale("log"); ax.set_ylim(5.5, 45); ax.set_xlim(0, 1900)
from matplotlib.ticker import NullFormatter
ax.yaxis.set_minor_formatter(NullFormatter())
ax.set_yticks([6, 10, 20, 30, 40]); ax.set_yticklabels(["6", "10", "20", "30", "40"])
ax.set_xlabel("time after the end of the pulse (ns)"); ax.set_ylabel(r"$R$ of device 2p2 (k$\Omega$)")
ax.legend(loc="lower right", title="readout level", ncol=2, columnspacing=0.9, handlelength=1.6)
ax.text(0.015, 0.96, "a", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top")

ax = axs[1]
ax.plot(tab[:, 0], tab[:, 1], "o", color=GREY, ms=5, mfc="none", mew=1.1, label=r"$t_{50}$ as in the report (raw)")
ax.errorbar(tab[:, 0], tab[:, 3], yerr=[tab[:, 3] - tab[:, 5], tab[:, 6] - tab[:, 3]], fmt="s", color=BLUE, ms=5, capsize=2.5, lw=1.0, label="parasitic removed")
vv = np.linspace(0.3, Vhe * 0.995, 200)
ax.plot(vv, 1e3 / frate(vv, k0e, Vhe), "-", color=BLACK, lw=1.8, label=r"rate $\propto 1-(V/V_h)^2$")
ax.axvline(Vhe, color=BLACK, ls=":", lw=1.2)
ax.text(Vhe + 0.04, 300, r"$V_h$ = %.2f V" % Vhe, color=BLACK, fontsize=12.5, va="center", ha="left")
vv = np.linspace(0.3, Vh * 0.999, 90)
ax.plot(vv, [t50_model(V) * 1e3 for V in vv], "--", color=VERM, lw=1.6, label="one-node model (c)")
ax.set_yscale("log"); ax.set_ylim(60, 4000); ax.set_xlim(0.3, 2.75)
ax.set_xlabel("readout level (V entered; the device sees twice this)"); ax.set_ylabel(r"recovery time $t_{50}$ (ns)")
ax.legend(loc="upper left", handlelength=1.6)
ax.text(0.965, 0.96, "b", transform=ax.transAxes, fontweight="bold", fontsize=14, va="top", ha="right")
save(fig, "G2b_fig3_relaxation")

with open(os.path.join(HERE, "results_03.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n  wrote", os.path.join(HERE, "results_03.json"))
