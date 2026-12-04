"""G1: T_IMT of device R5C5 from the student's R(T) run, defined two ways (1 kOhm crossing, max |dlogR/dT|)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
F = "/Users/killercookie/neuro_lab/neuromorph_phi/task_3_measurement/task_3_r5c5_RT.txt"
OUT = "/Users/killercookie/neuro_ws/Research/figures/G1/G1_rt_definitions.png"
rows = []
for ln in open(F):
    if ln[0] in "#t":
        continue
    p = ln.split("\t")
    rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
d = np.array(rows)
T = d[:, 5]; R = d[:, 8] / (d[:, 9] + 0.33e-6); imax = int(np.argmax(np.convolve(T, np.ones(9)/9, "same")[5:-5]) + 5); cool = np.arange(len(d)) > imax
res = {}
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
for br, m, c in (("heating", ~cool, "#B03A2E"), ("cooling", cool, "#1F4E79")):
    t, r = T[m], R[m]
    o = np.argsort(t); t, r = t[o], r[o]
    ok = r > 0; t, r = t[ok], r[ok]
    # bin to 0.5 C to tame noise, then numerical derivative
    bins = np.arange(np.floor(t.min()), np.ceil(t.max()) + 0.5, 0.5)
    idx = np.digitize(t, bins)
    tb = np.array([np.median(t[idx == k]) for k in np.unique(idx)])
    lb = np.array([np.median(np.log10(r[idx == k])) for k in np.unique(idx)])
    g = np.gradient(lb, tb)
    k = int(np.argmin(g)); tmax = tb[k]
    # 1 kOhm crossing (interpolated in log R)
    j = np.where(np.diff(np.sign(lb - 3.0)) != 0)[0][0]
    tcross = tb[j] + (3.0 - lb[j]) * (tb[j + 1] - tb[j]) / (lb[j + 1] - lb[j])
    res[br] = (tcross, tmax, g[k])
    a1.semilogy(t, r, ".", ms=2, color=c, label=br)
    a2.plot(tb, -g, "-", color=c, lw=1.2, label=f"{br}: max at {tmax:.1f} °C")
    a1.axvline(tcross, color=c, ls=":", lw=0.8)
a1.axhline(1e3, color="grey", ls="--", lw=0.6)
a1.set_xlabel("T (°C, PT-1000 beside the chip)"); a1.set_ylabel("R (Ohm)"); a1.legend(fontsize=7)
a2.set_xlabel("T (°C)"); a2.set_ylabel("-d log10 R / dT (1/K)"); a2.legend(fontsize=7)
for a in (a1, a2):
    a.set_xlim(40, 66)
fig.tight_layout(); fig.savefig(OUT, dpi=200)
for br, (tc, tm, g) in res.items():
    print(f"{br}: 1kOhm crossing {tc:.2f} C, max slope at {tm:.2f} C (slope {g:.2f} decades/K)")
h, c = res["heating"], res["cooling"]
print(f"hysteresis: crossing {h[0]-c[0]:.2f} K, slope {h[1]-c[1]:.2f} K; midpoints {0.5*(h[0]+c[0]):.2f} / {0.5*(h[1]+c[1]):.2f} C")
