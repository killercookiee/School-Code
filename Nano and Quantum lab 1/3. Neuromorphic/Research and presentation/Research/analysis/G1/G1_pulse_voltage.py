"""
G1_pulse_voltage.py : how many volts did device R5C5 really get during its programming pulse?

Reads the raw shot files (READ ONLY) the same way as Lab Report/make_figures.py (read_pulse, zero level = mean
of the points before t = -0.15 us) and gives three estimates of the voltage on the device:
  A  generator scaling  : V_in(pulse) = entered x (measured/entered of the pre-pulse on CH2) x 1.005 (G2b)
  B  edge shape         : the rising edge of the clipped CH2 below the clip level, fitted with the
                          normalised edge of the unclipped shots of the same generator (supervisor's 2p2)
  C  transmitted CH1    : I = V_CH1/(eta Z0); V_dev = I R for R between the value during the pulse that G2b
                          fits and the low-voltage value of the same hour (heating only lowers R)
plus the load-setting test (HiZ versus 50 ohm) from the CH2 levels of all our shots.
Writes analysis/G1/G1_pulse_voltage.json and figures/G1/G1_pulse_voltage.png
"""
import glob
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
T4 = "/Users/killercookie/neuro_lab/neuromorph_phi/task_4_measurement"
SUP = "/Users/killercookie/neuro_lab/neuromorph_phi/teacher data/lab2"
FIG = os.path.normpath(os.path.join(HERE, "..", "..", "figures", "G1"))
Z0, ETA = 50.0, 0.983          # eta: G2b readout-level throughput 0.983(3)
R_LOW, ER_LOW = 62.1e3, 1.5e3  # G2b: low-voltage R of R5C5 in the same hour
R_PULSE, ER_PULSE = 54.5e3, 0.8e3   # G2b: R during the pulse (this uses estimate A, so C is not independent of it)


def read_pulse(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        L = f.read().split("\n")
    io = [i for i, l in enumerate(L) if l.startswith("oscilloscope data")][0]
    P = dict(m.split("=", 1) for m in (L[0] + "; " + L[io]).split("; ") if "=" in m)
    rows = [l.split("\t") for l in L[io + 2:] if l.count("\t") >= 2]
    d = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows])
    return P, d[:, 0], d[:, 1], d[:, 2]


def shot(path):
    P, t, c2, c1 = read_pulse(path)
    m0 = t < -0.15
    v2, v1 = c2 - c2[m0].mean(), c1 - c1[m0].mean()
    pre, pu, ro = (float(P[k]) for k in ("pre_pulse_amplitude_V", "pulse_amplitude_V", "after_pulse_amplitude_V"))
    npre, npu = int(P["pre_pulse_length_samples"]), int(P["pulse_length_samples"])
    ts = 1e6 / float(P["awg_sample_rate_Hz"])          # us per AWG sample
    # pre-pulse rising edge: CH2 crossing of half the pre-pulse (time zero of the program is near it)
    i = np.where((v2[:-1] < pre / 2) & (v2[1:] >= pre / 2) & (t[:-1] > -0.1))[0][0]
    t1 = t[i] + (pre / 2 - v2[i]) * (t[i + 1] - t[i]) / (v2[i + 1] - v2[i])
    t2 = t1 + npre * ts                                 # nominal start of the programming pulse (AWG clock)
    t3 = t2 + npu * ts
    clip_level = c2.max()
    return dict(P=P, t=t, c2=c2, v2=v2, v1=v1, entered=(pre, pu, ro), t1=t1, t2=t2, t3=t3, ts=ts,
                clip=float(P.get("ch2_clipped_fraction", 0.0)), clip_level=clip_level, z2=c2[m0].mean())


def plateau(S, a, b, ch="v2"):
    m = (S["t"] > a) & (S["t"] < b)
    return S[ch][m].mean(), S[ch][m].std() / np.sqrt(m.sum()), m.sum()


out = {}
print("1) load setting: CH2 (50 ohm terminated, direct from AWG CH2) against the entered levels")
rows = []
for f in sorted(glob.glob(os.path.join(T4, "*.txt"))) + sorted(glob.glob(os.path.join(SUP, "*.txt"))):
    S = shot(f)
    pre = S["entered"][0]
    Vpre, e, n = plateau(S, S["t1"] + 0.035, S["t2"] - 0.03)
    rows.append((os.path.basename(f), S["P"].get("awg_load_ohm"), pre, Vpre, Vpre / pre))
    print(f"   {os.path.basename(f)[:58]:58s} load={S['P'].get('awg_load_ohm')}  pre entered {pre:.2f} V,"
          f" CH2 {Vpre:.4f} V, ratio {Vpre/pre:.3f} (n={n})")
rat = np.array([r[4] for r in rows])
out["load_test"] = dict(n_shots=len(rows), ratio_mean=float(rat.mean()), ratio_min=float(rat.min()),
                        ratio_max=float(rat.max()), expected_50ohm=1.0, expected_HiZ=0.5)
print(f"   measured/entered on a 50 ohm load: {rat.min():.3f} ... {rat.max():.3f} (50 ohm setting: 1, HiZ setting: 0.5)")

# probe path: same pad (needles on one pad = short) gives CH1/CH2 = throughput, i.e. AWG CH1 behaves as AWG CH2
S = shot(os.path.join(T4, "task4_same_pad.txt"))
a1, _, _ = plateau(S, S["t1"] + 0.035, S["t2"] - 0.03, "v1"); a2, _, _ = plateau(S, S["t1"] + 0.035, S["t2"] - 0.03)
print(f"   same pad: CH1/CH2 on the pre-pulse = {a1/a2:.3f} (HiZ on AWG CH1 only would give 2.0 here, 0.5 the other way)")
out["same_pad_ratio"] = float(a1 / a2)

print("\n2) R5C5 shot")
R5 = shot(os.path.join(T4, "task4_vo2_r5c5_pulse.txt"))
pre, pu, ro = R5["entered"]
Vpre, eVpre, npre_ = plateau(R5, R5["t1"] + 0.035, R5["t2"] - 0.03)
clipped = R5["c2"] >= R5["c2"].max() - 1e-9
print(f"   CH2 range {R5['P']['ch2_range_V']} V; clip level (raw) {R5['clip_level']:.4f} V, zero {R5['z2']*1e3:.1f} mV,"
      f" {clipped.sum()} points clipped; pre-pulse CH2 {Vpre:.4f} +- {eVpre:.4f} V for {pre} V entered")
A = pu * Vpre / pre * 1.005
eA = 0.01 * A
print(f"   A: V_in = {pu} x {Vpre/pre:.4f} x 1.005 = {A:.3f} +- {eA:.3f} V")
out["clip"] = dict(level_V=float(R5["clip_level"]), n_points=int(clipped.sum()), ch2_range_V=float(R5["P"]["ch2_range_V"]))
out["A_generator"] = dict(V_in=float(A), eV_in=float(eA), pre_ratio=float(Vpre / pre))

# B: edge template from unclipped shots of the same generator (same 30 MSa/s, same program)
tmpl_t, tmpl_y = [], []
for f in sorted(glob.glob(os.path.join(SUP, "*.txt"))):
    S = shot(f)
    if S["clip"] > 0 or S["entered"][1] < 2.9:
        continue
    p0, _, _ = plateau(S, S["t1"] + 0.035, S["t2"] - 0.03)
    p1, _, _ = plateau(S, S["t2"] + 0.05, S["t3"] - 0.01)
    m = (S["t"] > S["t2"] - 0.03) & (S["t"] < S["t2"] + 0.08)
    tmpl_t += list(S["t"][m] - S["t2"]); tmpl_y += list((S["v2"][m] - p0) / (p1 - p0))
tmpl_t, tmpl_y = np.array(tmpl_t), np.array(tmpl_y)
o = np.argsort(tmpl_t); tmpl_t, tmpl_y = tmpl_t[o], tmpl_y[o]
# smooth template: bin to 2 ns
bins = np.arange(-0.03, 0.08, 0.002)
idx = np.digitize(tmpl_t, bins)
bt = np.array([tmpl_t[idx == k].mean() for k in range(1, len(bins)) if (idx == k).sum() > 0])
by = np.array([tmpl_y[idx == k].mean() for k in range(1, len(bins)) if (idx == k).sum() > 0])
f_edge = lambda x: np.interp(x, bt, by)
m_edge = (R5["t"] > R5["t2"] - 0.005) & (R5["t"] < R5["t2"] + 0.06) & (~clipped)
te = R5["t"][m_edge] - R5["t2"]
ye = R5["v2"][m_edge]
fe = f_edge(te)
use = fe > 0.1                                       # points that carry information on the step height
# v = Vpre + (V_in - Vpre) f  ->  least squares for V_in
Bs = Vpre + np.sum((ye[use] - Vpre) * fe[use]) / np.sum(fe[use] ** 2)
# timing uncertainty: shift the template by +-2 ns
alt = []
for dt in (-0.002, 0.002):
    g = f_edge(te - dt)
    u = g > 0.1
    alt.append(Vpre + np.sum((ye[u] - Vpre) * g[u]) / np.sum(g[u] ** 2))
print(f"   B: edge points below the clip used: {use.sum()} at t-t2 = {np.round(te[use]*1e3,1).tolist()} ns,"
      f" f = {np.round(fe[use],3).tolist()}, CH2 = {np.round(ye[use],3).tolist()} V")
print(f"      V_in from the edge = {Bs:.2f} V (template shifted by -+2 ns: {alt[0]:.2f}, {alt[1]:.2f} V)")
out["B_edge"] = dict(V_in=float(Bs), shifted=[float(x) for x in alt], n_points=int(use.sum()),
                     t_ns=[float(x) for x in te[use] * 1e3], f=[float(x) for x in fe[use]], ch2=[float(x) for x in ye[use]])

# C: CH1 during the pulse (last 200 ns of the pulse, where the overshoot after the edge has decayed)
m_pu = (R5["t"] > R5["t3"] - 0.22) & (R5["t"] < R5["t3"] - 0.02)
V1pu, eV1pu = R5["v1"][m_pu].mean(), R5["v1"][m_pu].std() / np.sqrt(m_pu.sum())
G2B = json.load(open(os.path.join(HERE, "..", "G2b", "results_01.json")))
V1par = G2B["r5c5_slope_parasitic"][0] * 1e-3          # G2b: resistive part of CH1, slow parasitic tail removed
for lab, V1 in (("raw", V1pu), ("parasitic removed (G2b)", V1par)):
    I = V1 / (ETA * Z0)
    print(f"   C ({lab}): CH1 = {V1*1e3:.3f} mV -> I = {I*1e3:.4f} mA; V_dev = I R: R_low {R_LOW/1e3:.1f}+{ER_LOW/1e3:.1f} kOhm"
          f" -> {I*R_LOW:.2f} (+1 s: {I*(R_LOW+ER_LOW):.2f}) V; R needed for estimate A: {(2*A - I*2*Z0)/I/1e3:.1f} kOhm")
I = V1par / (ETA * Z0)
VdevA = 2 * A - I * 2 * Z0                              # Kirchhoff: open-circuit 2 V_in minus the two 50 ohm drops
R_A = VdevA / I
ceil = 2 * 5.07 - I * 2 * Z0                            # largest level the generator gave into 50 ohm (G2b: 5.07 V)
clipV = 2 * (R5["clip_level"] - R5["z2"]) - I * 2 * Z0  # CH2 reached its clip level, so V_in >= clip level
upC = I * (R_LOW + ER_LOW)
print(f"   R5C5: estimate A on the device = 2 x {A:.3f} - I x 100 = {VdevA:.2f} +- {2*eA:.2f} V, which needs R = {R_A/1e3:.1f} kOhm"
      f" ({(1-R_A/R_LOW)*100:.0f} % below R_low)")
print(f"   hard bounds: lower (CH2 clipped at {R5['clip_level']-R5['z2']:.3f} V) {clipV:.2f} V; upper: generator 2 x 5.07 V -> {ceil:.2f} V,"
      f" CH1 with R <= R_low + 1 s -> {upC:.2f} V")
# C': the pulse level from CH1 and the pre-pulse ratio CH2/CH1 (assumes the same R in pre-pulse and pulse)
m_pre = (R5["t"] > R5["t1"] + 0.035) & (R5["t"] < R5["t2"] - 0.03)
V1pre, eV1pre = R5["v1"][m_pre].mean(), R5["v1"][m_pre].std() / np.sqrt(m_pre.sum())
Vin_C = Vpre * V1pu / V1pre
eVin_C = Vin_C * np.hypot(eV1pre / V1pre, eV1pu / V1pu)
print(f"   C': CH1 pre-pulse {V1pre*1e3:.3f} +- {eV1pre*1e3:.3f} mV (n={m_pre.sum()}); V_in = {Vpre:.4f} x {V1pu*1e3:.3f}/{V1pre*1e3:.3f}"
      f" = {Vin_C:.2f} +- {eVin_C:.2f} V -> on the device {2*Vin_C - I*2*Z0:.2f} V")
out["C_prime"] = dict(V1pre_mV=float(V1pre * 1e3), eV1pre_mV=float(eV1pre * 1e3), V_in=float(Vin_C), eV_in=float(eVin_C),
                      Vdev=float(2 * Vin_C - I * 2 * Z0))
out["C_ch1"] = dict(V1_raw_mV=float(V1pu * 1e3), eV1_mV=float(eV1pu * 1e3), V1_par_mV=float(V1par * 1e3), I_mA=float(I * 1e3),
                    Vdev_Rlow=float(I * R_LOW), Vdev_Rlow_plus1s=float(upC), R_needed_for_A=float(R_A))
out["device"] = dict(A=float(VdevA), eA=float(2 * eA), B_edge=float(2 * Bs - I * 2 * Z0), lower_clip=float(clipV),
                     upper_generator=float(ceil), upper_ch1=float(upC), HiZ_alternative=float(A - I * 2 * Z0))
json.dump(out, open(os.path.join(HERE, "G1_pulse_voltage.json"), "w"), indent=1)

# figure
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
m = (R5["t"] > -0.05) & (R5["t"] < 0.75)
ax[0].plot(R5["t"][m] * 1e3, R5["v2"][m], "o-", ms=3, lw=0.8, color="#000000", label="CH2 measured (clips)")
vin = R5["v2"].copy(); vin[clipped] = A
ax[0].plot(R5["t"][m] * 1e3, vin[m], ":", color="#0072B2", lw=1.4, label=f"plateau scaled from the pre-pulse: {A:.2f} V")
ax[0].axhline(R5["clip_level"] - R5["z2"], color="#777777", lw=0.6, ls="--")
ax[0].text(-40, R5["clip_level"] - R5["z2"] + 0.12, "clip level 2.56 V", fontsize=9, color="#777777")
ax[0].set_ylim(-0.2, 5.0); ax[0].set_xlabel("t (ns)"); ax[0].set_ylabel("reference CH2 (V)"); ax[0].legend(frameon=False, fontsize=9, loc="lower right", bbox_to_anchor=(1.0, 0.12))
ax[0].set_title("a) incident wave", loc="left", fontsize=11)
ax[1].plot(R5["t"][m] * 1e3, R5["v1"][m] * 1e3, "-", color="#000000", lw=0.8, label="CH1 measured")
ax[1].hlines(V1pu * 1e3, (R5["t3"] - 0.22) * 1e3, (R5["t3"] - 0.02) * 1e3, color="#E69F00", lw=2.5, label=f"last 200 ns: {V1pu*1e3:.2f} mV raw\n({V1par*1e3:.2f} mV resistive, G2b)")
ax[1].set_xlabel("t (ns)"); ax[1].set_ylabel("transmitted CH1 (mV)"); ax[1].legend(frameon=False, fontsize=9, loc="upper right")
ax[1].set_title("b) transmitted wave", loc="left", fontsize=11)
for a in ax:
    a.spines["top"].set_visible(False); a.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "G1_pulse_voltage.png"), dpi=200, bbox_inches="tight", facecolor="white")
print("saved", os.path.join(FIG, "G1_pulse_voltage.png"))
