# B1: Arrhenius analysis of the insulating heating branch of R5C5 (task 3), own work.
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
F = "/Users/killercookie/neuro_lab/neuromorph_phi/task_3_measurement/task_3_r5c5_RT.txt"
kB = 8.617333e-5
rows = []
for ln in open(F):
    if ln[0] in "#t": continue
    p = ln.split("\t"); rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
d = np.array(rows); T = d[:, 5]; I0 = -0.33e-6
R = d[:, 8] / (d[:, 9] - I0)
cool = d[:, 11].astype(bool)
Tmax_i = np.argmax(T)
heat = np.arange(len(d)) <= Tmax_i
# two-point estimate (numbers of LAB_CONTEXT)
T1, T2, R1, R2 = 33 + 273.15, 55 + 273.15, 41.8e3, 19.9e3
Ea2 = kB * np.log(R1 / R2) / (1 / T1 - 1 / T2)
print(f"two-point Ea = {Ea2:.3f} eV  (Eg = 2Ea = {2*Ea2:.3f} eV)")
res = {}
for lo, hi in ((30, 50), (30, 55), (35, 55), (28, 45)):
    m = heat & (T > lo) & (T < hi)
    x = 1 / (T[m] + 273.15); y = np.log(R[m])
    (a, b), cov = np.polyfit(x, y, 1, cov=True)
    res[(lo, hi)] = (a * kB, np.sqrt(cov[0, 0]) * kB, m.sum())
    print(f"fit {lo}-{hi} C heating: Ea = {a*kB:.3f} +- {np.sqrt(cov[0,0])*kB:.3f} eV ({m.sum()} pts)")
m = heat & (T > 30) & (T < 50)
x = 1 / (T[m] + 273.15); a, b = np.polyfit(x, np.log(R[m]), 1)
mc = cool & (T > 30) & (T < 50)
if mc.sum() > 5:
    ac, bc = np.polyfit(1 / (T[mc] + 273.15), np.log(R[mc]), 1); print(f"cooling 30-50 C: Ea = {ac*kB:.3f} eV")
fig, ax = plt.subplots(figsize=(5.2, 3.4))
ax.semilogy(1000 / (T[heat] + 273.15), R[heat], "o", ms=2.5, mfc="none", color="#B03A2E", label="heating")
ax.semilogy(1000 / (T[cool] + 273.15), R[cool], "s", ms=2.5, mfc="none", color="#1F4E79", label="cooling")
xx = np.linspace(1 / (50 + 273.15), 1 / (25 + 273.15), 50)
ax.semilogy(1000 * xx, np.exp(a * xx + b), "k-", lw=1.2, label=f"fit 30-50 C: $E_a$ = {a*kB:.2f} eV")
ax.semilogy([1000 / T1, 1000 / T2], [R1, R2], "D", color="#C8741A", ms=6, label=f"two points: $E_a$ = {Ea2:.2f} eV")
ax.set_xlabel(r"$1000/T$ (K$^{-1}$)"); ax.set_ylabel(r"$R$ ($\Omega$)")
sec = ax.secondary_xaxis("top", functions=(lambda u: 1000 / np.maximum(u, 1e-3) - 273.15, lambda c: 1000 / (c + 273.15)))
sec.set_xlabel(r"$T$ ($^\circ$C)")
ax.legend(fontsize=7, loc="lower right"); ax.grid(alpha=0.3, which="both", lw=0.4)
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/B1/B1_arrhenius_r5c5.png", dpi=200)
