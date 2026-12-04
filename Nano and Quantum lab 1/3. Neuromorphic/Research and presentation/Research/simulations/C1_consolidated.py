"""
C1_consolidated.py : one frequency estimate for the Task-5 oscillator (RS = 10 kOhm, C = 1 nF, V0 = 4 V)
from the estimates of chapters C1, C2, C4, E1, G3a, G3b, G3c, plus the corrections for the manual's
bench topology (AWG with 50 Ohm source, 50 Ohm shunt in series with the device, Fig. III.5.1 of the
manual).  All device numbers are the measured R5C5 values of the lab report; nothing else is fitted.
Output: printed arithmetic (C1_consolidated_output.txt) and figures/C1/C1_consolidated.png
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures", "C1")

VSET, VRESET, ISET, IRESET = 2.79, 0.29, 0.09e-3, 0.67e-3
RS, C, E = 10e3, 1e-9, 4.0
Z0 = 50.0


def period(E, RS, C, Rh, Rl, vset=VSET, vreset=VRESET, rsrc=0.0, rshunt=0.0, cp=0.0):
    """two-state Thevenin period.  Device branch = device + shunt; the set/reset thresholds are DEVICE
    voltages, converted to node voltages through the divider device/(device+shunt)."""
    Rt = RS + rsrc
    Ct = C + cp
    # charging, HRS
    Rb = Rh + rshunt
    vth = E * Rb / (Rb + Rt)
    rth = Rb * Rt / (Rb + Rt)
    v_set_node = vset * Rb / Rh
    v_res_node = vreset * (Rl + rshunt) / Rl
    if vth <= v_set_node:
        return np.inf, np.nan, np.nan
    tch = rth * Ct * np.log((vth - v_res_node) / (vth - v_set_node))
    # discharging, LRS
    Rb2 = Rl + rshunt
    vthl = E * Rb2 / (Rb2 + Rt)
    rthl = Rb2 * Rt / (Rb2 + Rt)
    if vthl >= v_res_node:          # LRS is a stable state: stuck
        return np.inf, tch, np.inf
    tdis = rthl * Ct * np.log((v_set_node - vthl) / (v_res_node - vthl))
    return tch + tdis, tch, tdis


def f_khz(*a, **k):
    T = period(*a, **k)[0]
    return 0.0 if not np.isfinite(T) else 1e-3 / T


print("== 1. Ideal formula of the report (open-circuit HRS, no discharge time)")
T = RS * C * np.log((E - VRESET) / (E - VSET))
print(f"T = 10 us * ln({E - VRESET:.2f}/{E - VSET:.2f}) = {T*1e6:.2f} us -> f = {1e-3/T:.0f} kHz")

print("\n== 2. Thevenin two-state model, Rl = 0.3 kOhm, no bench parasitics")
for Rh in (31e3, 40e3, 52e3):
    Tt, tch, tdis = period(E, RS, C, Rh, 300)
    vth = E * Rh / (Rh + RS)
    print(f"Rh = {Rh/1e3:.0f} k: Vth = {vth:.3f} V, Rth = {Rh*RS/(Rh+RS)/1e3:.2f} k, "
          f"tch = {tch*1e6:.2f} us, tdis = {tdis*1e6:.2f} us, f = {1e-3/Tt:.1f} kHz")

print("\n== 3. Vset drift (loops 2.90 -> 2.67 V), Rh = 31 / 40 / 52 kOhm")
for vs in (2.67, 2.79, 2.90):
    print(f"Vset = {vs:.2f} V: " + ", ".join(f"{f_khz(E, RS, C, Rh, 300, vset=vs):.1f}"
                                          for Rh in (31e3, 40e3, 52e3)) + " kHz")
fa, fb = f_khz(E, RS, C, 40e3, 300, vset=2.70), f_khz(E, RS, C, 40e3, 300, vset=2.88)
print(f"Rh = 40 k, Vset = 2.79 +- 0.09 V: {fb:.1f} .. {fa:.1f} kHz")
# logarithmic sensitivity at Rh = 40 k
d = 0.01
s = (np.log(period(E, RS, C, 40e3, 300, vset=VSET + d)[0]) - np.log(period(E, RS, C, 40e3, 300, vset=VSET - d)[0])) \
    / (np.log(VSET + d) - np.log(VSET - d))
print(f"d ln T / d ln Vset at Rh = 40 k: {s:.2f}")

print("\n== 4. Bench topology of the manual (Fig. III.5.1): 50 Ohm AWG source, 50 Ohm shunt")
f0 = f_khz(E, RS, C, 40e3, 300)
f1 = f_khz(E, RS, C, 40e3, 300, rsrc=Z0, rshunt=Z0)
print(f"Rh = 40 k: without {f0:.2f} kHz, with source + shunt {f1:.2f} kHz ({100*(f1/f0-1):+.1f} %)")
f2 = f_khz(E, RS, C, 40e3, 300, rsrc=Z0, rshunt=Z0, cp=100e-12)
print(f"plus Cp = 100 pF (G3a's cable assumption): {f2:.2f} kHz ({100*(f2/f0-1):+.1f} %)")

print("\n== 5. AWG amplitude convention: entered amplitude refers to a 50 Ohm load (awg_load_ohm=50)")
print("   EMF = 2 x entered.  Window (load line, report Eq.): Vset + Iset*Rt < EMF < Vreset + Ireset*Rt")
Rt = RS + Z0
lo = VSET + ISET * Rt
hi = VRESET + IRESET * (Rt) + IRESET * Z0   # shunt also carries Ireset
print(f"   Rt = RS + 50 = {Rt/1e3:.2f} k: {VSET} + 0.09 mA*{Rt/1e3:.2f} k = {lo:.2f} V  <  EMF  <  "
      f"{VRESET} + 0.67 mA*({Rt/1e3:.2f}+0.05) k = {hi:.2f} V")
print(f"   entered amplitude window: {lo/2:.2f} .. {hi/2:.2f} V")
for ent in (2.0, 4.0):
    emf = 2 * ent
    ilrs = (emf - VRESET) / (Rt + Z0)
    print(f"   entered {ent} V -> EMF {emf} V; LRS current (EMF-Vreset)/(Rt+50) = {ilrs*1e3:.2f} mA "
          f"({'> Ireset: stuck in LRS' if ilrs > IRESET else '< Ireset: resets'}); "
          f"ohmic-LRS model (0.3 k, NOT the measured clamp) would give f = {f_khz(emf, RS, C, 40e3, 300, rsrc=Z0, rshunt=Z0):.1f} kHz")

print("\n== 6. Expected CH1 signal (50 Ohm shunt carries the DEVICE current only)")
print(f"   just before set: Iset*50 = {ISET*Z0*1e3:.1f} mV")
for Rl, lab in ((300, 'ohmic 0.30 k'), (130, 'ohmic 0.13 k'), (450, 'ohmic 0.45 k')):
    ip = VSET / (Rl + Z0)
    print(f"   spike peak, {lab}: {VSET}/({Rl}+50) = {ip*1e3:.1f} mA -> {ip*Z0:.2f} V on CH1; "
          f"decay time (Rl+50)C = {(Rl+Z0)*C*1e6:.2f} us")
ip = (VSET - 0.23) / (90 + Z0)
print(f"   spike peak, clamp 0.23 V + 90 Ohm (G3c): {ip*1e3:.1f} mA -> {ip*Z0:.2f} V on CH1")

# ---------------------------------------------------------------- figure
est = [  # label, central, low, high, marker note
    ("Report (ideal formula)", 89, None, None),
    ("C1: Thevenin, $R_\\mathrm{HRS}$ 31-52 k$\\Omega$", 54, 51, 67),
    ("C2: Thevenin, $R_\\mathrm{HRS}$ 31 k$\\Omega$..$\\infty$", 51.6, 51, 83),
    ("C4: Thevenin, 40 k$\\Omega$", 61, None, None),
    ("E1: Thevenin, 31-52 k$\\Omega$, $R_\\mathrm{LRS}$ range", 62, 50, 69),
    ("G3b: circuit sim., 40 k$\\Omega$ (31-52)", 60.5, 52, 67),
    ("G3c: measured leak, $V_\\mathrm{set}$ drift", 60, 45, 70),
    ("G3a: electro-thermal, +100 pF, fast $\\tau_\\mathrm{th}$", 53, 43, 63),
    ("G3a: slow $\\tau_\\mathrm{th}$ = 10 $\\mu$s", 27, 25, 29),
]
# consolidated centre: mean of the seven cable-free, fast-reset estimates
# (C1 54, C2 51.6, C4 61, E1 62, G3b 60.5, G3c 60, G3a 53 rescaled from C+Cp = 1.1 nF to 1 nF)
cfree = np.array([54, 51.6, 61, 62, 60.5, 60, 53 * 1.1])
F_CONS = cfree.mean()
print(f"\n== 7. consolidated centre: mean of {[float(x) for x in np.round(cfree,1)]} = {F_CONS:.1f} kHz, "
      f"SD {cfree.std(ddof=1):.1f} kHz")
fig, ax = plt.subplots(figsize=(7.2, 3.6))
y = np.arange(len(est))[::-1]
ax.axvspan(45, 70, color="#cfe0f3", zorder=0)
ax.axvline(F_CONS, color="#2a6fb5", lw=1.5, zorder=1)
ax.axvline(100, color="#888888", lw=1.2, ls="--", zorder=1)
ax.text(99.2, y[-1] - 0.35, "report: 'order of\n100 kHz'", fontsize=7.5, color="#555555", va="bottom", ha="right")
ax.text(F_CONS + 0.6, y[0] + 0.55, f"consolidated {F_CONS:.0f} kHz (45-70)", fontsize=7.5, color="#2a6fb5", va="bottom")
for yi, (lab, c, lo, hi) in zip(y, est):
    if lo is not None:
        ax.plot([lo, hi], [yi, yi], color="#333333", lw=2, solid_capstyle="round", zorder=2)
    ax.plot(c, yi, "o", ms=8, color="#333333", mec="white", mew=1.5, zorder=3)
ax.set_yticks(y)
ax.set_yticklabels([e[0] for e in est], fontsize=8)
ax.set_xlabel("predicted frequency at $R_S$ = 10 k$\\Omega$, $C$ = 1 nF, $V_0$ = 4 V EMF (kHz)")
ax.set_xlim(0, 115)
ax.set_ylim(-0.7, len(est) + 0.2)
ax.grid(axis="x", color="#e5e5e5", lw=0.8)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "C1_consolidated.png"), dpi=200)
print("\nfigure written: figures/C1/C1_consolidated.png")
