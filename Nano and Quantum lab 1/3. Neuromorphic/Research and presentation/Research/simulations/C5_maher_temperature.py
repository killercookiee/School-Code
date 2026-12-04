"""C5: operating temperature of Maher et al., Nat. Commun. 15, 3334 (2024).

Plots Table S1 of their Supplementary Information (two crossbar VO2 oscillators,
active area 100 x 50 x 60 nm^3, measured 220-320 K) and puts our device R5C5
(DC I(V), 5 Nov 2026, room temperature; the R(T) run of 12 Nov started at
24.93 C = 298.1 K on the PT1000 beside the chip) next to it.

Values typed from SI Table S1 (p. 3 of maher2024cmos_si.pdf).
Run: $PY Research/simulations/C5_maher_temperature.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

T = [220, 240, 260, 280, 300]          # K; at 320 K no oscillation (Table S1, Fig. S3b)
VTL = [0.46, 0.45, 0.40, 0.34, 0.29]   # V
VTH = [2.60, 2.15, 1.80, 1.44, 1.12]   # V
f_nat = [2.90, 3.35, 4.05, 4.40, 4.90]  # kHz
f_cpl = [2.75, 3.20, 3.90, 4.07, 4.75]  # kHz
ncyc = [5, 5, 7, 3, 5]

T_ours = 273.15 + 24.93                 # K (start of our R(T) run)
Vset, dVset = 2.79, 0.09
Vreset, dVreset = 0.29, 0.03

for t, h, l in zip(T, VTH, VTL):
    print(f"{t} K: window VTH-VTL = {h - l:.2f} V")
print(f"R5C5: window = {Vset - Vreset:.2f} V; Vset/VTH(300K) = {Vset / VTH[-1]:.2f}")
print(f"VTH 220->300 K: {VTH[0]}->{VTH[-1]} V, slope {(VTH[-1]-VTH[0])/80*1000:.1f} mV/K")

fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.2))
a = ax[0]
a.plot(T, VTH, "o-", color="#c0392b", label=r"$V_{TH}$ (set), Maher SI")
a.plot(T, VTL, "s-", color="#2471a3", label=r"$V_{TL}$ (reset), Maher SI")
a.axvspan(310, 325, color="0.85")
a.text(317.5, 1.6, "320 K:\nno\noscillation", ha="center", va="center", fontsize=7)
a.errorbar([T_ours], [Vset], yerr=[dVset], fmt="*", ms=11, color="#c0392b", mec="k",
           label=r"our R5C5 $V_{set}$")
a.errorbar([T_ours], [Vreset], yerr=[dVreset], fmt="*", ms=11, color="#2471a3", mec="k",
           label=r"our R5C5 $V_{reset}$")
a.set_xlabel("ambient (stage) temperature (K)")
a.set_ylabel("threshold voltage (V)")
a.set_xlim(212, 326)
a.set_ylim(0, 3.1)
a.legend(fontsize=6.5, loc="lower left", bbox_to_anchor=(0.0, 0.17))
a.set_title("(a) thresholds", fontsize=9)

b = ax[1]
b.plot(T, f_nat, "o-", color="#7d3c98", label="uncoupled")
b.plot(T, f_cpl, "s--", color="#117a65", label=r"coupled, $C_c$ = 0.68 nF")
for t, f, n in zip(T, f_cpl, ncyc):
    b.annotate(f"{n}", (t, f), textcoords="offset points", xytext=(0, -11), ha="center", fontsize=7)
b.set_xlabel("ambient (stage) temperature (K)")
b.set_ylabel("oscillation frequency (kHz)")
b.set_xlim(212, 308)
b.set_ylim(2.5, 5.1)
b.legend(fontsize=7, loc="upper left")
b.set_title("(b) frequency; numbers = cycles to lock", fontsize=9)
fig.tight_layout()
import os  # path relative to this script's folder, so it runs from any working directory
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "C5", "own_maher_temperature.png")
fig.savefig(out, dpi=200)
print("saved", out)
