"""
g2a_05_checks.py : independent checks added by the chapter checker (25 Nov 2026).

  1. Field (Zener-like) term without the current-offset correction: fit the raw up-sweep current at low bias as
     I = a + V/R0 + c V^2 + k_h V^3/R0^2 (a free absorbs the offset; the cubic is the measured heating term,
     k_h = -dlnR/dP of g2a_02). A term R = R0 exp(-V/Vc) gives c = 1/(R0 Vc).
  2. Fit-free bound from the 1 V check of g2a_02: whatever part of the drop between the R0 window (mean bias
     about 0.3 V) and 1.0 V is not heating, at most all of it is field.
  3. Sensitivity of the exponent alpha of -ln(R/R0) = (V/Vc)^alpha to the choice of R0.
  4. The pulse cross-check of the chapter (caution box): reference level against entered amplitude (factor of two of
     the 50 Ohm source) and the time-constant bound for an average over the plateau.
Reads raw data only (through g2a_common) and results/thermometer.json; writes results/checks.json.
"""
import numpy as np

import g2a_common as c
from g2a_common import I0

th = c.load_result("thermometer")
kh = th["k_r5c5_per_W"]                      # -dlnR/dP (1/W), fit below 0.8 P_set
loops = c.r5c5_loops()
out = {}

print("CHECKER: FIELD TERM WITHOUT OFFSET CORRECTION (cycles 1-3, raw current)")
fb = {}
for vmax in (0.5, 0.7, 1.0):
    cs, ss, R0s = [], [], []
    for L in loops[1:]:
        d = L["d"]
        k = np.arange(len(d)) <= L["i_set"]
        V, I = d[k, 4], d[k, 5]
        m = (V < vmax) & (d[k, 1] >= 0)
        R0 = 52e3
        for _ in range(6):
            yy = I[m] - kh * V[m] ** 3 / R0 ** 2
            A = np.vstack([np.ones(m.sum()), V[m], V[m] ** 2]).T
            p, *_ = np.linalg.lstsq(A, yy, rcond=None)
            R0 = 1.0 / p[1]
        r = yy - A @ p
        cov = np.linalg.inv(A.T @ A) * np.sum(r ** 2) / (len(r) - 3)
        cs.append(p[2]); ss.append(np.sqrt(cov[2, 2])); R0s.append(R0)
    cs, ss = np.array(cs), np.array(ss)
    w = 1 / ss ** 2
    cm, se = float(np.sum(cs * w) / np.sum(w)), float(1 / np.sqrt(np.sum(w)))
    R0b = float(np.mean(R0s))
    up = max(cm, 0.0) + 1.645 * se
    fb[str(vmax)] = dict(c=cm, s_c=se, Vc_best=(1 / (R0b * cm) if cm > 0 else None), Vc_min95=1 / (R0b * up),
                         c_expected_Vc9=1 / (R0b * 9.0), offsets_uA=None)
    print(f"  V < {vmax} V: c = {cm*1e6:.2f} +- {se*1e6:.2f} uA/V^2 (Vc = 9 V would give {1/(R0b*9)*1e6:.2f});"
          f" best Vc = {(1/(R0b*cm)) if cm > 0 else float('nan'):.0f} V; one-sided 95 % limit Vc > {1/(R0b*up):.0f} V")
out["field_offset_free"] = fb

ck = th["check_1V"]
drop_hi = ck["drop_mean"] + 2 * ck["drop_std"]
Vbar = 0.30                                   # mean bias of the R0 window 0.10-0.50 V
Vc_free = (1.0 - Vbar) / -np.log(1 - drop_hi)
out["field_fit_free_1V"] = dict(drop=ck["drop_mean"], s=ck["drop_std"], drop_upper=drop_hi, Vc_min=float(Vc_free))
print(f"  fit-free: drop at 1.0 V = {ck['drop_mean']*100:.1f} +- {ck['drop_std']*100:.1f} %; even if all of it (+2 s.d.)"
      f" were field: Vc > {Vc_free:.0f} V")
Ec = 9.0 / 99.5e-9
out["Leff_min_nm"] = dict(fit_free=float(Vc_free / Ec * 1e9), offset_free_0p7=float(fb["0.7"]["Vc_min95"] / Ec * 1e9))
print(f"  with E_c = 9 V/99.5 nm of Posa 2023: effective length > {Vc_free/Ec*1e9:.0f} nm (fit free),"
      f" > {fb['0.7']['Vc_min95']/Ec*1e9:.0f} nm (offset-free fit to 0.7 V)")

print("CHECKER: EXPONENT ALPHA AGAINST THE R0 DEFINITION (0.5-1.2 V, per cycle)")
al = {}
for lab, lo, hi, f in (("0.10-0.50", 0.10, 0.50, 1.0), ("0.10-0.30", 0.10, 0.30, 1.0), ("0.05-0.25", 0.05, 0.25, 1.0),
                       ("0.10-0.50 x0.998", 0.10, 0.50, 0.998), ("0.10-0.50 x1.002", 0.10, 0.50, 1.002)):
    vals = []
    for L in loops[1:]:
        d = L["d"]
        k = np.arange(len(d)) <= L["i_set"]
        V, I = d[k, 4], d[k, 5] - I0
        R = V / I
        R0 = np.median(R[(V > lo) & (V < hi)]) * f
        m = (V >= 0.5) & (V <= 1.2)
        yy = -np.log(R[m] / R0)
        ok = yy > 0
        vals.append(float(np.polyfit(np.log(V[m][ok]), np.log(yy[ok]), 1)[0]))
    al[lab] = vals
    print(f"  R0 = median {lab}: alpha = " + ", ".join(f"{v:.2f}" for v in vals))
allv = np.concatenate([np.array(v) for v in al.values()])
out["alpha_sensitivity"] = dict(per_definition=al, min=float(allv.min()), max=float(allv.max()))
print(f"  range over definitions and cycles: {allv.min():.1f} .. {allv.max():.1f}")

print("CHECKER: PULSE CROSS-CHECK")
def scope(rel):
    L = open(f"{c.DATA}/{rel}").read().splitlines()
    i = [k for k, l in enumerate(L) if l.startswith("scope_time_us")][0]
    d = np.array([[float(x) for x in l.split("\t")[:3]] for l in L[i + 1:] if l.strip()])
    hdr = dict(kv.strip().split("=", 1) for kv in L[0].split(";") if "=" in kv)
    return d, hdr
d, hdr = scope("task_4_measurement/task4_vo2_r2c5_pulse.txt")
plat = float(np.median(np.sort(d[:, 1])[-15:]))
print(f"  R2C5 (CH2 not clipped): entered {hdr['pulse_amplitude_V']} V, reference plateau {plat:.3f} V -> the entered"
      f" amplitude is the level into 50 Ohm; the open-circuit EMF is twice it, so a 51 kOhm device sees"
      f" 2 V_in R/(2 Z0 + R) = {2*4.5*51e3/(100+51e3):.2f} V for 4.5 V entered")
Vdev = 2 * 4.5 * 51e3 / (100 + 51e3)
Pp = Vdev ** 2 / 51e3
Rth = th["summary"]["Rth_mean"]                # K/W
dT_inf = Rth * Pp
dT_max = 0.04 / 0.0318                       # 4 % resolution of R during / dlnR/dT
tp = 333e-9
tau_end = tp * dT_inf / dT_max               # if R 'during' were the end value
tau_avg = tp * dT_inf / (2 * dT_max)         # R 'during' is a plateau average: mean of a linear rise = half the end
out["pulse"] = dict(ref_plateau_r2c5=plat, V_device=Vdev, P=Pp, dT_inf=dT_inf, dT_max=dT_max,
                    tau_min_end=tau_end, tau_min_avg=tau_avg, C_min_avg=tau_avg / Rth)
print(f"  R5C5: V = {Vdev:.2f} V, P = {Pp*1e3:.2f} mW, steady rise {dT_inf:.0f} K at the DC Rth, observed < {dT_max:.1f} K;"
      f" tau > {tau_end*1e6:.0f} us (end value) or > {tau_avg*1e6:.0f} us (plateau average), C > {tau_avg/Rth*1e9:.2f} nJ/K")
c.dump("checks", out)
