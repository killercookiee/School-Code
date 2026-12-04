"""X2: uncertainty budgets of the lab results, redone from the raw data (read only).

Usage:  $PY x2_budgets.py   (writes x2_results.json and two figures into Research/figures/X2/)
Every printed number is quoted in sections/X2_uncertainty_budgets.tex.
Instrument specifications (with source):
  myDAQ AI: 16 bit, +-10 V range, absolute accuracy at full scale 22.8 mV typ / 38.9 mV max    [ni2019mydaq Table 1]
  myDAQ DMM 2 kOhm range: resolution 1 Ohm, +-(0.8 % of reading + 3 Ohm), lead resistance excluded [ni2019mydaq Table 7]
  Pt1000, IEC 60751: A = 3.9083e-3, B = -5.775e-7; class B +-(0.3 + 0.005|t|) C                [tisbaa275rtd]
  OWON XDS3102A: 12 bit, 100 MHz, rise <= 3.5 ns, DC gain accuracy 1.5 % (>= 5 mV/div)            [owon2023xds3000]
  SDG1000X: 150 MSa/s, 14 bit, arbitrary jitter 6.7 ns pk-pk                                     [siglent2017sdg1000x]
  1 % chip resistor 0805: TCR +-100 ppm/K                                                       [yageo2022rcl]
  Type A / B, rectangular u = a/sqrt(3), relative uncertainty of s ~ 1/sqrt(2(n-1))             [jcgm2008gum 4.2, 4.3.7, 4.3.2]
"""
import glob
import json
import os

import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = "/Users/killercookie/neuro_lab/neuromorph_phi"
OUT = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(OUT, "..", "..", "figures", "X2")
RS, uRS = 2170.0, 5.0
Z0 = 50.0
R = {}


def load_iv(rel):
    return np.loadtxt(os.path.join(DATA, rel), comments="#", skiprows=3)


def linfit(V, I):
    A = np.vstack([V, np.ones_like(V)]).T
    p, *_ = np.linalg.lstsq(A, I, rcond=None)
    r = I - A @ p
    cov = (r @ r) / (len(V) - 2) * np.linalg.inv(A.T @ A)
    return 1 / p[0], np.sqrt(cov[0, 0]) / p[0] ** 2, p[1], r.std()


def read_pulse(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        L = f.read().split("\n")
    io = [i for i, l in enumerate(L) if l.startswith("oscilloscope data")][0]
    P = dict(m.split("=", 1) for m in (L[0] + "; " + L[io]).split("; ") if "=" in m)
    rows = [l.split("\t") for l in L[io + 2:] if l.count("\t") >= 2]
    d = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows])
    return P, d[:, 0], d[:, 1], d[:, 2]


def Rof(v2, v1, eta):
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * Z0 * (eta * v2 / v1 - 1)


def smooth(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def rect(a):          # half-width a of a rectangular distribution -> standard uncertainty
    return a / np.sqrt(3)


# ------------------------------------------------------------------ (1)+(2) reference resistor, DC
print("\n(2) SMD resistor, DC")
fits = []
for f in ("task_1_measurement/task_1_sweep.txt", "task_1_measurement/task_1_sweep2.txt"):
    d = load_iv(f)
    Rf, dRf, I0, rms = linfit(d[:, 4], d[:, 5])
    # ratio form: R/RS = V_bias / V_AI1 (slope of V_bias against V_AI1)
    k = np.polyfit(d[:, 3], d[:, 4], 1)[0]
    fits.append((Rf, dRf, I0, rms, k))
    print(f"  fit R = {Rf:.2f} +- {dRf:.2f} Ohm, I0 = {I0*1e6:.3f} uA, rms {rms*1e6:.3f} uA; R/RS = {k:.5f}")
Rdc = np.mean([f[0] for f in fits]); ratio = np.mean([f[4] for f in fits])
u_fit = max(abs(fits[0][0] - fits[1][0]) / 2, max(f[1] for f in fits))
u_RS = Rdc * uRS / RS
# gain mismatch of AI0 and AI1: R = RS[(g0/g1)(V0/V1) - 1] -> dR/R = (V0/V1)/(V0/V1 - 1) * d(g0/g1)
V0V1 = (Rdc + RS) / RS
amp = V0V1 / (V0V1 - 1)
fs_max = 38.9e-3 / 10          # max absolute error at full scale, 10 V range, as a relative bound
u_g_each = rect(fs_max)
u_gratio = np.sqrt(2) * u_g_each
u_gain = Rdc * amp * u_gratio
# TCR: 100 ppm/K on RS and on the SMD; lab temperature unknown within +-3 K of the meter reading
u_tcr = Rdc * np.sqrt(2) * rect(100e-6 * 3)
uc = np.sqrt(u_fit ** 2 + u_RS ** 2 + u_gain ** 2 + u_tcr ** 2)
print(f"  R = {Rdc:.1f} Ohm; R/RS = {ratio:.4f} (needs no RS); amplification of gain mismatch {amp:.2f}")
print(f"  u: fit {u_fit:.1f}, RS {u_RS:.1f}, gain mismatch (worst case, independent channels) {u_gain:.1f}, TCR {u_tcr:.1f}"
      f" -> uc = {uc:.1f} Ohm")
for urs_rel in (0.005, 0.01):
    print(f"  if the handheld meter is good to {urs_rel*100:.1f} % (u = {rect(urs_rel)*100:.2f} %): u(R) from RS = {Rdc*rect(urs_rel):.0f} Ohm")
print(f"  if RS = 2.000 kOhm (nominal): R = {ratio*2000:.0f} Ohm; if the SMD = 4.700 kOhm: RS = {4700/ratio:.0f} Ohm")
print(f"  RS measured / nominal = {RS/2000:.4f}; SMD (DC) / nominal = {Rdc/4700:.4f}; SMD (meter) / nominal = {5200/4700:.4f}")
R["dc"] = dict(R=Rdc, ratio=ratio, u_fit=u_fit, u_RS=u_RS, u_gain=u_gain, u_tcr=u_tcr, uc=uc, amp=amp,
               R_if_RS2000=ratio * 2000, RS_if_4700=4700 / ratio)

# ------------------------------------------------------------------ (3) V_set, V_reset
print("\n(3) V_set, V_reset (values of Appendix B of the report; re-derived by make_figures.py)")
vs = np.array([2.896, 2.797, 2.775, 2.673]); vr = np.array([0.302, 0.300, 0.248, 0.297])
steps = np.array([0.05, 0.02, 0.02, 0.02])           # drive step of each loop
for name, v in (("V_set", vs), ("V_reset", vr)):
    m, s = v.mean(), v.std(ddof=1); se = s / np.sqrt(len(v))
    print(f"  {name}: mean {m:.3f}, s {s:.3f} (rel. u(s) ~ {1/np.sqrt(2*(len(v)-1))*100:.0f} % -> s = {s:.3f} +- {s/np.sqrt(2*(len(v)-1)):.3f}),"
          f" SE {se:.3f}, 95 % CI of mean (t, 3 dof) +-{stats.t.ppf(0.975, 3)*se:.3f}; median {np.median(v):.3f}")
x = np.arange(4)
lr = stats.linregress(x, vs)
tau = stats.kendalltau(x, vs)
print(f"  drift of V_set: slope {lr.slope*1e3:.0f} +- {lr.stderr*1e3:.0f} mV/loop, p = {lr.pvalue:.3f} (2 dof);"
      f" residual s.d. {np.sqrt(np.sum((vs-(lr.intercept+lr.slope*x))**2)/2)*1e3:.0f} mV; strictly falling: chance 1/24 = {1/24:.3f}")
lr3 = stats.linregress(np.arange(3), vs[1:])
print(f"  the three cycles alone (same step 0.02 V, same file): slope {lr3.slope*1e3:.0f} +- {lr3.stderr*1e3:.0f} mV/cycle, p = {lr3.pvalue:.2f}")
# resolution: V_bias step = V_drive step * R/(R+RS) with R ~ 31 kOhm at the set
bstep = steps * 31e3 / (31e3 + RS)
u_res = bstep / np.sqrt(12)
print(f"  bias step at the set: {bstep.round(3).tolist()} V; reading the last point before the jump biases V_set low by half a step"
      f" (mean bias {np.mean(bstep)/2*1e3:.0f} mV); u(step) = {u_res.round(4).tolist()}")
u_mean_res = np.sqrt(np.sum(u_res ** 2)) / 4
# myDAQ accuracy of V_bias at the set: AI0 ~ 3.0 V, AI1 ~ 0.2 V; gain bound 0.39 % per channel
u_daq_set = np.hypot(3.0 * u_g_each, 0.2 * u_g_each)
u_daq_reset = np.hypot(1.74 * u_g_each, 1.45 * u_g_each)
print(f"  myDAQ worst-case gain terms: V_set {u_daq_set*1e3:.1f} mV, V_reset {u_daq_reset*1e3:.1f} mV (largely common to both channels)")
vr3 = vr[[0, 1, 3]]
print(f"  V_reset without cycle 2: {vr3.mean():.3f} +- {vr3.std(ddof=1):.3f} V")
R["vset"] = dict(mean=vs.mean(), s=vs.std(ddof=1), se=vs.std(ddof=1) / 2, slope=lr.slope, slope_err=lr.stderr, p=lr.pvalue,
                 p3=lr3.pvalue, bstep=bstep.tolist(), u_daq=u_daq_set)
R["vreset"] = dict(mean=vr.mean(), s=vr.std(ddof=1), median=float(np.median(vr)), mean3=vr3.mean(), s3=vr3.std(ddof=1), u_daq=u_daq_reset)

# ------------------------------------------------------------------ (4)-(6) R(T)
print("\n(4)-(6) R(T)")
rows = []
with open(os.path.join(DATA, "task_3_measurement/task_3_r5c5_RT.txt")) as f:
    for ln in f:
        if ln[0] in "#t":
            continue
        p = ln.split("\t")
        rows.append([float(v) for v in p[:11]] + [p[11].strip() == "cool"])
d = np.array(rows)
t, Rpt, T = d[:, 0], d[:, 4], d[:, 5]
I0 = -0.33e-6
Rs_ = d[:, 8] / (d[:, 9] - I0)
print(f"  Pt1000 readings: distinct steps {np.unique(np.round(np.diff(np.unique(Rpt)), 3))[:4]} Ohm -> resolution {1/3.851:.2f} K")
A, B = 3.9083e-3, -5.775e-7


def T_cvd(Rp):
    return (-A + np.sqrt(A * A - 4 * B * (1 - Rp / 1000))) / (2 * B)


T_C = T_cvd(Rpt)
Tsm = smooth(T, 9)
imax = int(np.argmax(Tsm[5:-5]) + 5)
heat, cool = np.arange(len(d)) <= imax, np.arange(len(d)) > imax


def crossing(Tx, logR, lvl):
    k = np.where((logR[:-1] - lvl) * (logR[1:] - lvl) <= 0)[0][0]
    return Tx[k] + (lvl - logR[k]) * (Tx[k + 1] - Tx[k]) / (logR[k + 1] - logR[k])


def timms(Tarr, Rarr, binw=0.5, lvl=3.0):
    out = {}
    for lab, m in (("heat", heat), ("cool", cool)):
        bins = np.arange(np.floor(Tarr[m].min()), np.ceil(Tarr[m].max()) + binw, binw)
        idx = np.digitize(Tarr[m], bins)
        Tb = np.array([np.median(Tarr[m][idx == k]) for k in np.unique(idx)])
        Lb = np.array([np.median(np.log10(Rarr[m][idx == k])) for k in np.unique(idx)])
        o = np.argsort(Tb); Tb, Lb = Tb[o], Lb[o]
        out[lab] = (crossing(Tb, Lb, lvl), Tb[np.argmin(np.gradient(Lb, Tb))])
    return out


base = timms(T, Rs_)
cvd = timms(T_C, Rs_)
print(f"  T_IMT (1 kOhm): heating {base['heat'][0]:.2f}, cooling {base['cool'][0]:.2f}; steepest {base['heat'][1]:.2f} / {base['cool'][1]:.2f}")
print(f"  with IEC 60751 (CVD) instead of the linear formula: {cvd['heat'][0]:.2f} / {cvd['cool'][0]:.2f}"
      f" (shift {cvd['heat'][0]-base['heat'][0]:+.2f} / {cvd['cool'][0]-base['cool'][0]:+.2f} K)")
for bw in (0.25, 1.0):
    o = timms(T, Rs_, binw=bw)
    print(f"  bin width {bw}: {o['heat'][0]:.2f} / {o['cool'][0]:.2f}")
for off in (0.125, 0.25, 0.375):
    o = timms(T + off, Rs_)
    print(f"  bin grid shifted by {off} K: {o['heat'][0]-off:.2f} / {o['cool'][0]-off:.2f}")
print(f"  linear-formula error at 60 / 58 C: {(1000*(A*60+B*3600))/3.851-60:+.3f} / {(1000*(A*58+B*58**2))/3.851-58:+.3f} K")
for lvl, lab in ((np.log10(3e3), "3 kOhm"), (np.log10(300), "300 Ohm")):
    o = timms(T, Rs_, lvl=lvl)
    print(f"  crossing of {lab}: {o['heat'][0]:.2f} / {o['cool'][0]:.2f}")
# DMM accuracy, at the transition
Rpt60 = 1000 + 3.851 * base['heat'][0]
slope = 1000 * (A + 2 * B * 60)
a_dmm = 0.008 * Rpt60 + 3
print(f"  DMM: R_PT = {Rpt60:.1f} Ohm, bound +-{a_dmm:.1f} Ohm = +-{a_dmm/slope:.2f} K (local slope {slope:.3f} Ohm/K); u = {rect(a_dmm/slope):.2f} K")
a_dmm_gain = 0.008 * Rpt60 / slope; a_dmm_off = 3 / slope
a_cls = 0.3 + 0.005 * 60
print(f"  class B tolerance at 60 C: +-{a_cls:.2f} K; u = {rect(a_cls):.2f} K")
# ramp near the transition
for lab, m in (("heat", heat), ("cool", cool)):
    Tc = base[lab][0]
    q = m & (np.abs(T - Tc) < 3)
    r = np.polyfit(t[q], T[q], 1)[0]
    R[f"rate_{lab}"] = r
    print(f"  ramp within +-3 K of T_IMT on {lab}ing: {r*60:+.2f} K/min ({r:+.3f} K/s), {q.sum()} points")
rh, rc = R["rate_heat"], abs(R["rate_cool"])
hyst = base['heat'][0] - base['cool'][0]
tau_max = hyst / (rh + rc)
print(f"  hysteresis {hyst:.2f} K -> sensor-device lag tau <= {tau_max:.0f} s (if the whole hysteresis were lag);"
      f" centre shift from unequal rates tau*(rh-rc)/2 <= {tau_max*(rh-rc)/2:+.2f} K")
dt = np.median(np.diff(t))
print(f"  time per point {dt:.2f} s -> {rh*dt:.2f} K per point at the heating rate")
# ln R(T) hysteresis vs R crossing level
# metallic state
met = T > 62.5
Vb, Ia = d[met, 8], d[met, 9]
Rm = Vb / (Ia - I0)
print(f"  metallic: V_bias = {Vb.mean()*1e3:.2f} mV, I = {Ia.mean()*1e3:.4f} mA, R = {np.median(Rm):.1f} Ohm (spread {Rm.std():.1f})")
for dv in (0.25e-3, 0.7e-3):
    print(f"     a V_bias offset of {dv*1e3:.2f} mV would change it by {dv/Ia.mean():.1f} Ohm ({dv/Vb.mean()*100:.0f} %)")
R["rt"] = dict(Th=base['heat'][0], Tc=base['cool'][0], Tsh=base['heat'][1], Tsc=base['cool'][1],
               cvd_h=cvd['heat'][0], cvd_c=cvd['cool'][0], dmm_K=a_dmm / slope, dmm_gain_K=a_dmm_gain, dmm_off_K=a_dmm_off,
               cls_K=a_cls, tau_max=tau_max, hyst=hyst, Vb_met=Vb.mean(), I_met=Ia.mean(), R_met=float(np.median(Rm)))

# ------------------------------------------------------------------ (7) pulsed SMD
print("\n(7) pulsed SMD resistor")
P, tt, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement/task4_same_pad.txt"))
z = tt < -0.15
v2, v1 = c2 - c2[z].mean(), c1 - c1[z].mean()
m = (tt >= 0.25) & (tt <= 2.05); n = m.sum()
eta = v1[m].mean() / v2[m].mean()
eta_stat = eta * np.hypot(c1[m].std() / np.sqrt(n) / v1[m].mean(), c2[m].std() / np.sqrt(n) / v2[m].mean())
step_sp = np.min(np.diff(np.unique(c1)))
eta_q = eta * np.hypot(rect(step_sp / 2) / v1[m].mean(), rect(step_sp / 2) / v2[m].mean())
mp = (tt >= 0.03) & (tt <= 0.12)
eta_pre = v1[mp].mean() / v2[mp].mean()
print(f"  same pad (both 4 V range): readout V2 {v2[m].mean()*1e3:.1f} mV, eta = {eta:.4f} +- {eta_stat:.4f} (stat), step {step_sp*1e3:.2f} mV;"
      f" pre-pulse eta {eta_pre:.4f}")
P, tt, c2, c1 = read_pulse(os.path.join(DATA, "task_4_measurement/task4_opposite_pad_proper_setup.txt"))
z = tt < -0.15; nz = z.sum()
z2, z1 = c2[z].mean(), c1[z].mean()
v2, v1 = c2 - z2, c1 - z1
m = (tt >= 0.25) & (tt <= 2.05); n = m.sum()
V2, V1 = v2[m].mean(), v1[m].mean()
s1, s2 = c1[m].std(), c2[m].std()
st1, st2 = np.min(np.diff(np.unique(c1))), np.min(np.diff(np.unique(c2)))
Rp = Rof(V2, V1, 0.98)
K = Rp + 2 * Z0
print(f"  zero CH2 {z2*1e3:.3f} mV, CH1 {z1*1e3:.4f} mV ({nz} points); V2 {V2*1e3:.2f} mV, V1 {V1*1e3:.4f} mV; steps {st2*1e3:.3f} / {st1*1e3:.4f} mV;"
      f" noise {s2*1e3:.2f} / {s1*1e3:.3f} mV; R = {Rp:.0f} Ohm")
terms = {}
terms["eta (0.98 +- 0.01, as quoted)"] = K * 0.01 / 0.98
terms["CH1 noise, mean of plateau"] = K * s1 / np.sqrt(n) / V1
terms["CH2 noise, mean of plateau"] = K * s2 / np.sqrt(n) / V2
terms["CH1 quantisation (averaged, 1 step rect.)"] = K * rect(st1 / 2) / V1     # conservative: no dithering assumed
terms["CH1 zero level (stat. of pre-trigger mean)"] = K * c1[z].std() / np.sqrt(nz) / V1
terms["CH2 zero level (stat.)"] = K * c2[z].std() / np.sqrt(nz) / V2
terms["zero drift (pre- vs post-sequence baseline)"] = 8.0 / np.sqrt(3)   # from x2_extra.py: 5041 vs 5033 Ohm
terms["CH1 gain 10 mV/div vs 500 mV/div (1.5 % each, rect.)"] = K * np.sqrt(2) * rect(0.015)
terms["terminators (+-2 %, half absorbed by eta)"] = K * rect(0.01)
for k, v in terms.items():
    print(f"     {k:52s} {v:6.0f} Ohm")
uc7 = np.sqrt(sum(v ** 2 for v in terms.values()))
noz = Rof(c2[m].mean(), c1[m].mean(), 0.98)
print(f"  combined u = {uc7:.0f} Ohm; without the zero correction R = {noz:.0f} Ohm (CH1 zero {z1*1e3:.3f} mV = {z1/V1*100:.1f} % of V1)")
diff = Rdc - Rp
print(f"  DC - pulsed = {diff:.0f} Ohm = {diff/Rdc*100:.1f} %; z = {diff/np.hypot(uc7, uc):.2f} with these budgets"
      f" (report: 0.06 kOhm -> z = {diff/np.hypot(60, 10):.1f})")
# a resistance-independent cross-check: compare with RS-free ratio
print(f"  pulsed R / DC ratio-only value with RS = 2000: {Rp/(ratio*2000):.3f}")
R["pulsed"] = dict(eta=eta, eta_stat=eta_stat, eta_pre=eta_pre, R=Rp, terms=terms, uc=uc7, noz=noz, z1=z1, V1=V1, diff=diff,
                   zscore=diff / np.hypot(uc7, uc))

# ------------------------------------------------------------------ (8)-(9) supervisor's data
print("\n(8)-(9) supervisor's data (device 2p2)")
files = sorted(glob.glob(os.path.join(DATA, "**", "chip4_2p2_*.txt"), recursive=True))
get = lambda key: [f for f in files if key in f][0]
P, tt, c2, c1 = read_pulse(get("11_52_29"))
eta2 = float(P["analysis_throughput"])
z = tt < -0.15
v2, v1 = c2 - c2[z].mean(), c1 - c1[z].mean()
flat = np.where(v2 > 0.97 * np.max(v2))[0]
rise = np.where(v2 > 0.5 * np.max(v2))[0][0]
q = (tt >= tt[rise] - 0.03) & (tt <= tt[flat[-1]] + 0.02)
Rq = Rof(v2[q], v1[q], eta2)
print(f"  5 V shot: half-height of CH2 at {tt[rise]*1e3:.0f} ns, plateau (97 %) {tt[flat[0]]*1e3:.0f}-{tt[flat[-1]]*1e3:.0f} ns")
for ti, vi2, ri in zip(tt[q], v2[q], Rq):
    print(f"     t = {ti*1e3:6.0f} ns  V_IN = {vi2:6.3f} V  R = {ri/1e3:7.1f} kOhm")
R["set"] = dict(t=(tt[q] * 1e3).tolist(), R=(Rq / 1e3).tolist(), t_half=tt[rise] * 1e3, t_flat0=tt[flat[0]] * 1e3)

sel = [f for f in files if ("ToProcess" in f or "bestdata" in f)]
shots = {}
for f in sel:
    P, tt, c2, c1 = read_pulse(f)
    if float(P["ch1_range_V"]) < 0.16:
        continue
    shots[float(P["after_pulse_amplitude_V"])] = (P, tt, c2, c1)


def t50(P, tt, c2, c1, k=5, uselog=True, frac=0.5, interp=False):
    eta = float(P["analysis_throughput"])
    z = tt < -0.15
    v2, v1 = c2 - c2[z].mean(), c1 - c1[z].mean()
    pa, ro = float(P["pulse_amplitude_V"]), float(P["after_pulse_amplitude_V"])
    hi = np.where(v2 > (pa + ro) / 2)[0]
    if interp:   # interpolated half-height crossing of the falling edge
        i = hi[-1]
        lvl = (pa + ro) / 2
        t_end = tt[i] + (v2[i] - lvl) / (v2[i] - v2[i + 1]) * (tt[i + 1] - tt[i])
    else:
        t_end = tt[hi[-1]]
    t_stop = t_end + 2.0 - 0.08
    Rr_all = Rof(smooth(v2, k), smooth(v1, k), eta) if k > 1 else Rof(v2, v1, eta)
    m = (tt > t_end + 0.03) & (tt < t_stop)
    tr, Rr = tt[m] - t_end, Rr_all[m]
    Rend = np.median(Rr[tr > tr[-1] - 0.4])
    imin = int(np.argmin(Rr[:40])); Rmin = Rr[imin]
    f = (lambda x: np.log10(x)) if uselog else (lambda x: x)
    L0, L1 = f(Rmin), f(Rend)
    with np.errstate(invalid="ignore"):
        kk = np.where((f(Rr) >= L0 + frac * (L1 - L0)) & (np.arange(len(Rr)) > imin))[0]
    return tr[kk[0]] * 1e3


levels = sorted(shots)
tab = []
for ro in levels:
    a = shots[ro]
    tab.append((ro, t50(*a), t50(*a, uselog=False), t50(*a, k=3), t50(*a, k=7), t50(*a, k=1), t50(*a, interp=True), t50(*a, frac=0.9)))
tab = np.array(tab)
print("  readout | t50 log,k5 | linear R | k3 | k7 | no avg | interp. edge | t90 (ns)")
for r in tab:
    print("   " + " | ".join(f"{v:.2f}" if i == 0 else f"{v:.0f}" for i, v in enumerate(r)))
lo = tab[:, 0] <= 1.0
for j, lab in ((1, "log, 50 ns avg (report)"), (2, "linear R"), (3, "30 ns avg"), (4, "70 ns avg"), (5, "no avg"), (6, "interp. edge")):
    print(f"  t50 (readout <= 1.0 V, n = {lo.sum()}), {lab}: {tab[lo, j].mean():.0f} +- {tab[lo, j].std(ddof=1):.0f} ns")
lr8 = stats.linregress(tab[lo, 0], tab[lo, 1])
print(f"  trend of t50 with readout level within <= 1.0 V: {lr8.slope:.0f} +- {lr8.stderr:.0f} ns/V, p = {lr8.pvalue:.2f}")
hi2 = tab[:, 0] >= 1.95
print(f"  2.0 V readout: {tab[hi2, 1:].round(0).tolist()}")
R["t50"] = dict(table=tab.tolist(), mean=tab[lo, 1].mean(), s=tab[lo, 1].std(ddof=1), n=int(lo.sum()),
                lin=tab[lo, 2].mean(), k3=tab[lo, 3].mean(), k7=tab[lo, 4].mean(), k1=tab[lo, 5].mean(), interp=tab[lo, 6].mean(),
                trend=lr8.slope, trend_err=lr8.stderr, trend_p=lr8.pvalue)

with open(os.path.join(OUT, "x2_results.json"), "w") as f:
    json.dump(R, f, indent=1, default=float)

# ------------------------------------------------------------------ figures
plt.rcParams.update({"font.size": 9, "font.family": "serif", "mathtext.fontset": "cm", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": "#dddddd", "grid.linewidth": 0.5})
# Fig 1: temperature budget at T_IMT (heating), standard uncertainties
labels = ["myDAQ DMM (0.8 % + 3 Ohm)", "binning grid", "Pt1000 class B (assumed)", "definition (1 k vs slope)",
          "sensor lag (one branch)", "2-wire leads", "1 Ohm digit", "CVD residual (after corr.)"]
vals = [rect(a_dmm / slope), 0.10, rect(a_cls), abs(base['heat'][0] - base['heat'][1]) / np.sqrt(12),
        rect(tau_max * rh), rect(0.26) / 2, 0.26 / np.sqrt(12), 0.02]
tot = np.sqrt(np.sum(np.square(vals)))
R["Tbudget"] = dict(zip([l.replace("\n", " ") for l in labels], vals)); R["Tbudget"]["combined"] = tot
fig, ax = plt.subplots(figsize=(6.3, 2.6))
o = np.argsort(vals)[::-1]
ax.barh(np.arange(len(vals)), np.array(vals)[o], color="#2a78d6")
ax.set_yticks(np.arange(len(vals))); ax.set_yticklabels(np.array(labels)[o], fontsize=8); ax.invert_yaxis()
ax.axvline(tot, color="#e34948", ls="--", lw=1); ax.text(tot + 0.03, len(vals) - 1.2, f"combined\n$u_c$ = {tot:.1f} K", color="#e34948", fontsize=8)
ax.set_xlabel(r"standard uncertainty of $T_\mathrm{IMT}$ (K)")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "x2_T_budget.png"), dpi=200); plt.close(fig)
with open(os.path.join(OUT, "x2_results.json"), "w") as f:
    json.dump(R, f, indent=1, default=float)

# Fig 2: V_set per loop with step bars, and pulsed R budget
fig, axs = plt.subplots(1, 2, figsize=(6.3, 2.3), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax = axs[0]
ax.errorbar(np.arange(1, 5), vs, yerr=[np.zeros(4), bstep], fmt="o", zorder=5, color="#2a78d6", capsize=3, label="last point before set\n(bar: one bias step)")
xx = np.linspace(1, 4, 10)
ax.plot(xx, lr.intercept + lr.slope * (xx - 1), "--", color="#7a7975", lw=1, label=f"linear trend {lr.slope*1e3:.0f} mV/loop")
ax.axhspan(vs.mean() - vs.std(ddof=1), vs.mean() + vs.std(ddof=1), color="#eda100", alpha=0.2, lw=0, label="mean $\\pm$ s.d.")
ax.set_xticks([1, 2, 3, 4]); ax.set_xticklabels(["first", "c1", "c2", "c3"]); ax.set_ylabel(r"$V_\mathrm{set}$ (V)")
ax.set_ylim(2.3, 3.0); ax.legend(fontsize=6, loc="lower left", ncol=1); ax.set_title("a)", loc="left", fontweight="bold")
ax = axs[1]
tk = list(terms.keys()); tv = np.array([terms[k] for k in tk])
o = np.argsort(tv)[::-1]
short = {"eta (0.98 +- 0.01, as quoted)": r"throughput $\eta$", "CH1 noise, mean of plateau": "CH1 noise",
         "CH2 noise, mean of plateau": "CH2 noise", "CH1 quantisation (averaged, 1 step rect.)": "CH1 quantisation",
         "CH1 zero level (stat. of pre-trigger mean)": "CH1 zero level", "CH2 zero level (stat.)": "CH2 zero level",
         "CH1 gain 10 mV/div vs 500 mV/div (1.5 % each, rect.)": "CH1 gain, two ranges", "terminators (+-2 %, half absorbed by eta)": "terminators (assumed)",
         "zero drift (pre- vs post-sequence baseline)": "zero drift"}
ax.barh(np.arange(len(tv)), tv[o], color="#1baf7a")
ax.set_yticks(np.arange(len(tv))); ax.set_yticklabels([short[tk[i]] for i in o], fontsize=7.5); ax.invert_yaxis()
ax.axvline(uc7, color="#e34948", ls="--", lw=1); ax.text(uc7 + 2, len(tv) - 1.5, f"$u_c$ = {uc7:.0f} $\\Omega$", color="#e34948", fontsize=8)
ax.set_xlabel(r"standard uncertainty of pulsed $R$ ($\Omega$)"); ax.set_title("b)", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig(os.path.join(FIG, "x2_vset_pulsed.png"), dpi=200); plt.close(fig)
print(f"\nT budget: {R['Tbudget']}")
