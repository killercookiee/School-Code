"""
b4_delay_law.py : our three pulse outcomes on the lumped delay law t_d = tau ln[P/(P - P_th)]  (chapter B4)

Reads the raw oscilloscope files (READ ONLY) with the helpers of the G2b analysis (load_shot, parasitic
kernel, device_voltage) and recomputes the power in the device for
  - 2p2, 3 V and 4 V entered, 133 ns (no set): late part of the plateau, parasitic removed
  - 2p2, 5 V entered, 15 shots (set): plateau points before the drop, parasitic removed; also t_inc per shot
  - R5C5, 4.5 V entered (clipped reference), 333 ns (no set): I from CH1 (parasitic removed), V_dev = 2 V_in - 100 I
    with the delivered-voltage band of G1 (analysis/G1/G1_pulse_voltage.json): best, clip lower bound,
    CH1 upper bound, and the HiZ alternative (load setting not 50 ohm)
Then: (1) where the points fall for P_th = DC set power of R5C5, (2) which (tau, P_th) pairs fit all outcomes,
(3) literature points (Sood 2021 Eq. S16 numbers, Schmid 2024 numbers), (4) figure.
Writes analysis/B4/results_b4.json and figures/B4/B4_delay_law.png/.pdf
Run: /Users/killercookie/neuro_venv/bin/python b4_delay_law.py
"""
import json
import os
import re
import sys
from datetime import datetime

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G2B = os.path.normpath(os.path.join(HERE, "..", "G2b"))
G1J = os.path.normpath(os.path.join(HERE, "..", "G1", "G1_pulse_voltage.json"))
FIG = os.path.normpath(os.path.join(HERE, "..", "..", "figures", "B4"))
sys.path.insert(0, G2B)
from g2b_common import (T4, Z0, plt, read_pulse, R_of, load_shot, parasitic, device_voltage, sup_files,  # noqa: E402
                        BLACK, ORANGE, SKY, GREEN, BLUE, VERM, PURPLE, GREY)

r1 = json.load(open(os.path.join(G2B, "results_01.json")))
r2 = json.load(open(os.path.join(G2B, "results_02.json")))
r4 = json.load(open(os.path.join(G2B, "results_04.json")))
g1 = json.load(open(G1J))
out = {}

# ------------------------------------------------------------------------------------------------
print("0) load setting recorded in the raw headers and checked on CH2")
heads = [read_pulse(f)[0] for f in [os.path.join(T4, "task4_vo2_r5c5_pulse.txt")] + sup_files()]
loads = sorted(set(h.get("awg_load_ohm") for h in heads))
print(f"   awg_load_ohm in the headers: {loads};  G1: CH2/entered on the pre-pulses = {g1['load_test']['ratio_min']:.3f}"
      f"...{g1['load_test']['ratio_max']:.3f} over {g1['load_test']['n_shots']} shots (50 ohm setting: 1.0, HiZ: 0.5)")
out["load"] = dict(header=loads, ch2_ratio=[g1["load_test"]["ratio_min"], g1["load_test"]["ratio_max"]])

# ------------------------------------------------------------------------------------------------
print("\n1) powers from the raw files")
kpT = r2["fitT"]["kp"]                       # parasitic kernel of 2p2 from the joint G2b fit (model T)
kp55 = r1["kernels"]["R5C5"]["kp"]
fs = sup_files()
get = lambda key: [f for f in fs if key in f][0]


def late_power(S, kp, t_from):
    """mean device power on the programming plateau for t > t_from (us after the rising edge),
    parasitic removed; returns P (W), V_dev, I, R"""
    m = S["masks"][1] & (S["t"] > S["te"][1] + t_from)
    v1c = (S["v1"] - parasitic(S, kp))[m].mean()
    I = v1c / (S["eta"] * Z0)
    Vdev = 2 * S["V"][1] - 2 * Z0 * I
    return Vdev * I, Vdev, I, Vdev / I


res = {}
for lab, key in (("2p2 3V", "11_49_06"), ("2p2 4V", "11_49_46")):
    S = load_shot(get(key))
    P, V, I, R = late_power(S, kpT, 0.06)
    res[lab] = dict(P_mW=P * 1e3, V=V, R_k=R / 1e3, t_pulse_ns=S["n"][1] / 30e6 * 1e9)
    print(f"   {lab}: V_in {S['V'][1]:.3f} V (clip {S['clip']:.2f}), V_dev {V:.2f} V, R {R/1e3:.1f} kOhm, P {P*1e3:.2f} mW,"
          f" pulse {S['n'][1]/30e6*1e9:.0f} ns")

# 5 V shots: as G2b step 4 (plateau points before the drop, parasitic removed), plus the time stamp of each shot
R0_5 = r2["fitT"]["R0"][2]
five, seen = [], []
for f in fs:
    if float(read_pulse(f)[0]["pulse_amplitude_V"]) < 4.9:
        continue
    S = load_shot(f)
    if any(np.array_equal(S["c1"], q) for q in seen):
        continue
    seen.append(S["c1"]); five.append(S)
rows = []
for S in five:
    t, vin = S["t"], S["vin"]
    R = R_of(vin, S["v1"] - parasitic(S, kpT), S["eta"])
    pre, pu, ro = S["V"]
    lvl = pre + 0.1 * (pu - pre)
    i10 = np.where((vin[:-1] < lvl) & (vin[1:] >= lvl) & (t[:-1] > S["te"][1] - 0.06))[0][0]
    t10 = t[i10] + (lvl - vin[i10]) * (t[i10 + 1] - t[i10]) / (vin[i10 + 1] - vin[i10])
    idx = np.where(S["masks"][1])[0]
    raw = R_of(vin, S["v1"], S["eta"])
    idrop = idx[np.where(raw[idx] < 19e3)[0][0]]
    j = idx[np.where(R[idx] < R0_5 / 2)[0][0]]
    th = t[j - 1] + (np.log(R0_5 / 2) - np.log(R[j - 1])) * (t[j] - t[j - 1]) / (np.log(R[j]) - np.log(R[j - 1]))
    Rb = R[idx[idx < idrop - 1]].mean()
    V, I, P = device_voltage(pu, Rb)
    ts = datetime.strptime(S["P"]["measurement_time"].strip(), "%Y-%m-%d %H:%M:%S")
    rows.append((ts, (th - t10) * 1e3, P * 1e3, Rb / 1e3, V))
rows.sort()
tinc = np.array([r[1] for r in rows]); P5 = np.array([r[2] for r in rows]); Rb5 = np.array([r[3] for r in rows])
gaps = np.array([(rows[k][0] - rows[k - 1][0]).total_seconds() for k in range(1, len(rows))])
print(f"   2p2 5V: {len(rows)} shots; R before the drop {Rb5.mean():.1f} +- {Rb5.std(ddof=1):.1f} kOhm, P {P5.mean():.2f} +- {P5.std(ddof=1):.2f} mW,"
      f" t_inc {tinc.mean():.0f} +- {tinc.std(ddof=1):.0f} ns (G2b: 78 +- 3 ns, 3.80 mW)")
cc = np.corrcoef(np.log(gaps), tinc[1:])[0, 1]
print(f"   time since the previous shot: {gaps.min():.0f} ... {gaps.max():.0f} s; correlation of t_inc with ln(rest time): r = {cc:+.2f}"
      f" ({len(gaps)} pairs); first 5 V shot {tinc[0]:.0f} ns")
res["2p2 5V"] = dict(P_mW=float(P5.mean()), eP_mW=float(P5.std(ddof=1)), R_k=float(Rb5.mean()), t_inc_ns=float(tinc.mean()),
                     et_inc_ns=float(tinc.std(ddof=1)), t_flat_ns=r2["t_plateau_ns"], rest_s=[float(gaps.min()), float(gaps.max())],
                     r_tinc_lnrest=float(cc), t_inc_first_ns=float(tinc[0]))

# R5C5: current from CH1 (independent of the generator setting), voltage band from G1
S = load_shot(os.path.join(T4, "task4_vo2_r5c5_pulse.txt"))
P_, V_, I55, R_ = late_power(S, kp55, 0.13)
dev = g1["device"]
band = dict(best=dev["A"], lower_clip=dev["lower_clip"], upper_ch1=dev["upper_ch1"], HiZ=dev["HiZ_alternative"])
P55 = {k: v * I55 * 1e3 for k, v in band.items()}
print(f"   R5C5: I = {I55*1e3:.4f} mA from CH1 (last 200 ns, parasitic removed); this script's V_dev {V_:.2f} V (G1 best {dev['A']:.2f} V)")
for k in band:
    print(f"      V_dev {k:10s} {band[k]:5.2f} V -> P = {band[k]:.2f} V x {I55*1e3:.4f} mA = {P55[k]:.2f} mW")
res["R5C5"] = dict(I_mA=I55 * 1e3, V=band, P_mW=P55, t_pulse_ns=S["n"][1] / 30e6 * 1e9)
out["shots"] = res

# ------------------------------------------------------------------------------------------------
P_DC = r4["P_set_DC_mW"]
print(f"\n2) the law with P_th = DC set power of R5C5 = {P_DC:.3f} mW (G2b, first loop; four-loop mean 0.26 +- 0.02 mW)")
L = lambda r: np.log(r / (r - 1.0))            # t_d / tau for r = P/P_th > 1
pts = {"2p2 5V (set)": (res["2p2 5V"]["P_mW"], res["2p2 5V"]["t_inc_ns"], "=")}
pts["2p2 4V (no set)"] = (res["2p2 4V"]["P_mW"], res["2p2 4V"]["t_pulse_ns"], ">")
pts["2p2 3V (no set)"] = (res["2p2 3V"]["P_mW"], res["2p2 3V"]["t_pulse_ns"], ">")
pts["R5C5 (no set)"] = (P55["best"], res["R5C5"]["t_pulse_ns"], ">")
need = {}
for k, (P, t, rel) in pts.items():
    r = P / P_DC
    tau = t / L(r)
    need[k] = dict(ratio=r, td_over_tau=L(r), tau_ns=tau, rel=rel)
    print(f"   {k:16s}: P/P_th = {P:.2f}/{P_DC:.3f} = {r:5.2f}; t_d/tau = ln({r:.2f}/{r-1:.2f}) = {L(r):.3f};"
          f" tau {'=' if rel == '=' else '>'} {t:.0f} ns / {L(r):.3f} = {tau/1e3:.2f} us")
for k in ("lower_clip", "upper_ch1"):
    r = P55[k] / P_DC
    print(f"   R5C5 band {k}: P/P_th = {r:.2f}, needs tau > {333.3/L(r)/1e3:.2f} us")
out["dc_threshold"] = dict(P_th_mW=P_DC, points=need)

# ------------------------------------------------------------------------------------------------
print("\n3) which (P_th, tau) pairs fit the 2p2 pair (set at 5 V after t_inc, no set at 4 V within 133 ns)?")
P5m, P4m, P3m = res["2p2 5V"]["P_mW"], res["2p2 4V"]["P_mW"], res["2p2 3V"]["P_mW"]
grid = np.linspace(0.01, P5m - 1e-3, 4000)
fam = {}
for lab, td in (("t_inc (10 % of edge)", res["2p2 5V"]["t_inc_ns"]), ("flat top", r2["t_plateau_ns"][0])):
    tau = td / L(P5m / grid)
    ok4 = np.where(grid < P4m, tau * L(np.maximum(P4m / grid, 1 + 1e-12)) > 133.3, True)
    ok = grid[ok4]
    pmin = ok.min()
    tau_at = td / L(P5m / pmin)
    tau_hi = td / L(P5m / P4m)
    # R5C5 at the best power: excluded where it would set within 333 ns
    ok55 = np.where(ok < P55["best"], (td / L(P5m / ok)) * L(np.maximum(P55["best"] / ok, 1 + 1e-12)) > 333.3, True)
    p55min = ok[ok55].min()
    fam[lab] = dict(t_d_ns=td, P_th_min_mW=float(pmin), tau_max_ns=float(tau_at), tau_at_P4_ns=float(tau_hi),
                    P_th_min_with_R5C5_mW=float(p55min), tau_max_with_R5C5_ns=float(td / L(P5m / p55min)))
    print(f"   {lab} = {td:.0f} ns: 2p2 alone needs P_th >= {pmin:.2f} mW (= {pmin/P_DC:.1f} x DC) and then tau <= {tau_at:.0f} ns;"
          f" at P_th = P(4 V) = {P4m:.2f} mW tau = {tau_hi:.0f} ns.")
    print(f"      adding R5C5 (no set in 333 ns at {P55['best']:.2f} mW, assumed to share P_th and tau): P_th >= {p55min:.2f} mW, tau <= {td / L(P5m / p55min):.0f} ns")
out["family"] = fam

# ------------------------------------------------------------------------------------------------
print("\n4) literature points (numbers read in the PDFs)")
# Sood 2021, supplement p. 8 (PDF p. 20), Eq. S16 with h = 6000 W/m2K, Tc - Ts = 45 K, sigma = 170 S/m, Cv = 3.6 MJ/m3K,
# V = 5 V; Lz = 60 nm film, Ly = 20 um channel length (Methods p. 1 and Eq. S13 values, PDF pp. 13 and 19)
h, dT, sig, Cv, V, Lz, Ly = 6000.0, 45.0, 170.0, 3.6e6, 5.0, 60e-9, 20e-6
tau_s = Lz * Cv / h
inv = h * dT * Ly ** 2 / (sig * V ** 2 * Lz)
t_s = tau_s * np.log(1 / (1 - inv))
print(f"   Sood: tau = Lz Cv / h = {Lz:.0e} x {Cv:.1e} / {h:.0f} = {tau_s*1e6:.0f} us; P_th/P = h dT Ly^2/(sigma V^2 Lz) = {inv:.3f}"
      f" -> P/P_th = {1/inv:.2f}; t_inc = tau ln[1/(1 - {inv:.3f})] = {t_s*1e6:.1f} us (paper: ~20 us)")
# Schmid 2024: DC set near 550 mV with R_HRS ~ 30 kOhm (p. 3); at t_inc U ~ 2 V on the device, R = 15 kOhm by definition
# (p. 4, p. 6); Joule heat ~1 fJ (p. 6); t_inc 15-30 ps (p. 8)
PthS = 0.55 ** 2 / 30e3
P_lo = 1e-15 / 30e-12                      # 1 fJ of Joule heat spread over the longest t_inc
P_hi = 2.0 ** 2 / 15e3                     # U = 2 V on R = R_HRS/2 at t_inc
print(f"   Schmid: P_th(DC) ~ 0.55^2/30k = {PthS*1e6:.1f} uW; P at t_inc between 1 fJ/30 ps = {P_lo*1e6:.0f} uW and"
      f" (2 V)^2/15 kOhm = {P_hi*1e6:.0f} uW -> P/P_th = {P_lo/PthS:.1f} ... {P_hi/PthS:.0f}; t_inc 15-30 ps")
out["lit"] = dict(sood=dict(tau_us=tau_s * 1e6, ratio=1 / inv, t_inc_us=t_s * 1e6),
                  schmid=dict(P_th_uW=PthS * 1e6, ratio=[P_lo / PthS, P_hi / PthS], t_inc_ps=[15, 30]))

# ------------------------------------------------------------------------------------------------
plt.rcParams.update({"font.size": 14, "axes.labelsize": 15, "legend.fontsize": 11.5, "xtick.labelsize": 13, "ytick.labelsize": 13})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(14.5, 7.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
r = np.logspace(np.log10(1.003), np.log10(60), 400)
ax.fill_between(r, 0.1e-6 * L(r), 1e-6 * L(r), color=SKY, alpha=0.25, lw=0, label=r"lumped law, $\tau_{th}$ = 0.1$-$1 $\mu$s")
for tau, ls in ((0.1e-6, "-"), (0.3e-6, "--"), (1e-6, "-")):
    ax.plot(r, tau * L(r), ls, color=BLUE, lw=1.2)
    ax.text(42, tau * L(42) * 1.12, rf"{tau*1e6:g} $\mu$s", color=BLUE, fontsize=12, ha="center", va="bottom")
ax.plot(r, tau_s * L(r), ":", color=GREEN, lw=1.4)
ax.plot(r, 100e-12 * L(r), ":", color=PURPLE, lw=1.4)
ax.plot([1 / inv], [t_s], "s", color=GREEN, ms=9, label=rf"Sood 2021, Eq. S16 ($\tau$ = {tau_s*1e6:.0f} $\mu$s)")
ax.add_patch(plt.Rectangle((P_lo / PthS, 15e-12), P_hi / PthS - P_lo / PthS, 15e-12, color=PURPLE, alpha=0.35, lw=0))
ax.plot([], [], "s", color=PURPLE, alpha=0.5, ms=10, label=r"Schmid 2024 (dotted: $\tau$ = 100 ps)")
# our points, x = P / P_DC
x5 = P5m / P_DC
ax.errorbar([x5], [res["2p2 5V"]["t_inc_ns"] * 1e-9], yerr=[[(res["2p2 5V"]["t_inc_ns"] - r2["t_plateau_ns"][0]) * 1e-9], [3e-9]],
            xerr=[[res["2p2 5V"]["eP_mW"] / P_DC], [res["2p2 5V"]["eP_mW"] / P_DC]], fmt="o", color=VERM, ms=10, capsize=3,
            label="2p2, 10.1 V: set (bar down to flat-top delay)")
for lab, P, t, mk in (("2p2, 8.0 V: no set in 133 ns", P4m, 133.3e-9, "v"), ("2p2, 6.0 V: no set in 133 ns", P3m, 133.3e-9, "v")):
    ax.plot([P / P_DC], [t], "o", mfc="white", mec=VERM, mew=2, ms=10, label="2p2, 6.0 and 8.0 V: no set in 133 ns" if "8.0" in lab else None)
    ax.annotate("", xy=(P / P_DC, t * 4), xytext=(P / P_DC, t * 1.15), arrowprops=dict(arrowstyle="->", color=VERM, lw=1.8))
xb = P55["best"] / P_DC
ax.errorbar([xb], [333.3e-9], xerr=[[xb - P55["lower_clip"] / P_DC], [P55["upper_ch1"] / P_DC - xb]], fmt="D", mfc="white",
            mec=BLACK, mew=2, ms=10, ecolor=BLACK, capsize=4, label="R5C5, 9.05 V: no set in 333 ns (bar: G1 band)")
ax.annotate("", xy=(xb, 333.3e-9 * 4), xytext=(xb, 333.3e-9 * 1.15), arrowprops=dict(arrowstyle="->", color=BLACK, lw=1.8))
ax.plot([P55["HiZ"] / P_DC], [333.3e-9], "D", mfc="white", mec=GREY, ms=8, label="R5C5 if HiZ setting (excluded)")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(1, 60); ax.set_ylim(5e-12, 3e-4)
ax.set_xlabel(r"$P/P_{th}$  (ours: $P_{th}$ = DC set power of R5C5, 0.27 mW)")
ax.set_ylabel(r"delay $t_d$ (s)")
ax.set_title("a) the law with the DC threshold", loc="left", fontsize=14)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), fontsize=11, ncol=2)
ax.text(P3m / P_DC, 133.3e-9 * 0.62, "6.0 V", color=VERM, fontsize=11.5, ha="center", va="top")
ax.text(P4m / P_DC, 133.3e-9 * 0.62, "8.0 V", color=VERM, fontsize=11.5, ha="center", va="top")

# panel b: allowed (P_th, tau) for the 2p2 pair and R5C5
pp = np.linspace(0.02, P5m - 1e-3, 2000)
for lab, td, col, ls in (("2p2 set: t_inc = 78 ns", res["2p2 5V"]["t_inc_ns"], VERM, "-"), ("2p2 set: flat top 35 ns", r2["t_plateau_ns"][0], VERM, "--")):
    bx.plot(pp, td / L(P5m / pp), ls, color=col, lw=2, label=lab)
p4 = pp[pp < P4m - 1e-3]
bx.plot(p4, 133.3 / L(P4m / p4), color=ORANGE, lw=2, label="2p2 8.0 V no set: allowed above")
p55 = pp[pp < P55["best"] - 1e-3]
bx.plot(p55, 333.3 / L(P55["best"] / p55), color=BLACK, lw=2, label="R5C5 9.05 V no set: allowed above")
bx.axvline(P_DC, color=GREY, ls=":", lw=1.5); bx.text(P_DC * 1.05, 2.2e4, "DC set power\nof R5C5", color=GREY, fontsize=11.5, va="top")
bx.axhspan(1, 40, color=GREEN, alpha=0.15, lw=0); bx.text(0.035, 5, r"G2b: HRS heating $\tau$ < 40 ns", color=GREEN, fontsize=11.5)
bx.axvspan(P4m, P5m, color=VERM, alpha=0.08, lw=0); bx.text((P4m * P5m) ** 0.5, 2.2e4, "pulsed\nthreshold\nof 2p2", color=VERM, fontsize=11.5, ha="center", va="top")
bx.set_xscale("log"); bx.set_yscale("log"); bx.set_xlim(0.03, 4.5); bx.set_ylim(3, 3e4)
bx.set_xlabel(r"assumed threshold power $P_{th}$ (mW)")
bx.set_ylabel(r"$\tau_{th}$ (ns)")
bx.set_title(r"b) which ($P_{th}$, $\tau_{th}$) fit the outcomes?", loc="left", fontsize=14)
bx.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), fontsize=11, ncol=1)
fig.tight_layout()
os.makedirs(FIG, exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(FIG, f"B4_delay_law.{ext}"), dpi=200, facecolor="white")
print("\nsaved", os.path.join(FIG, "B4_delay_law.png"))


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return float(o)
    return o


json.dump(clean(out), open(os.path.join(HERE, "results_b4.json"), "w"), indent=1)
