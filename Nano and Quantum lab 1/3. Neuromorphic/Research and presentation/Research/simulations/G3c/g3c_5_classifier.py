"""
READ ME FIRST (for the student): a small classifier whose neurons are our VO2 device.
Each hidden neuron is a 1 nF capacitor parallel to one R5C5 device, fed with a current I. The capacitor charges,
C dV/dt = I - I_leak(V), where I_leak is the MEASURED insulating branch of R5C5 (Task 2, a fit of I = V/R0 exp((V/V1)^p)).
When V reaches V_set = 2.79 V the device turns metallic and empties C to V_reset = 0.29 V (a "spike"); below the
holding current 0.67 mA it turns insulating again. So the firing rate f(I) is zero below ~92 uA and rises to ~200 kHz.
The two inputs x of a point are turned into 40 input currents by fixed random weights; the 40 spike counts in 200 us
are the features, and a linear read-out trained by ridge regression decides the class (two interleaved "moons").
Noise: in the "3 %" and "10 %" cases every cycle draws its own V_set from a normal distribution.
Things to try: N (neurons) and TW (counting window) at the top; C; the noise levels 0.03 / 0.10 in the main loop;
the current mapping in currents() (0.35 mA offset, 0.25 mA span); the moons noise 0.15.
Caveat: a toy; the read-out is trained in software; the 3 % threshold spread is really a drift over 4 loops.

g3c_5_classifier.py : end-to-end sample program - a small spiking classifier whose hidden neurons are the
one-switch VO2 LIF neurons of g3c_1_lif.py (C = 1 nF, measured leak, R5C5 parameters).

Task: "two moons" (2 classes, 2-D, Gaussian noise 0.15), generated here; 400 training / 400 test points.
Network (an "extreme learning machine", the simplest trainable spiking read-out):
  x (2 inputs) --fixed random synapse weights--> input currents I_j of N = 40 VO2 neurons
  I_j = I_mid + I_span * (w_j . x + b_j), clipped to 0 ... 0.8 mA (non-negative current source)
  neuron output = spike count in a window T_w = 200 us (rate code)
  read-out: linear weights trained by ridge regression on the ideal rates; class = argmax
  (a winner-take-all between the two output units).
Cases tested (read-out always trained on the IDEAL analytic rates, then tested on):
  ideal  : analytic rate f(I) from the f-I curve
  count  : spike count in T_w, deterministic threshold (rate quantised to integer counts)
  3 %    : spike count with V_set drawn from N(2.79 V, 3 %) in every cycle (assumed i.i.d., see chapter)
  10 %   : same with 10 % (the device-to-device scale of Yi et al. 2018)
Baseline: the same ridge read-out on the raw inputs (linear classifier).
Mean +- SD over 10 seeds (new data, new random weights).  Fixed seeds; about 30 s.
Writes: figures/G3c/G3c_classifier.{pdf,png}
"""
import numpy as np
import matplotlib.pyplot as plt
import vo2dev as m

C, TW, N = 1e-9, 200e-6, 40
I_GRID = np.linspace(0, 0.8e-3, 321)
VS_GRID = np.linspace(m.VSET - 0.35, m.VSET + 0.35, 57)
# ISI table: ISI(I, V_set) (inf = never fires)
ISI_TAB = np.array([[m.isi(i, C, vset=v) for v in VS_GRID] for i in I_GRID])
RATE_IDEAL = np.array([1 / m.isi(i, C) for i in I_GRID])
print("f-I table done: rate range 0 ... %.0f kHz" % (RATE_IDEAL.max() / 1e3))


def moons(n, rng, noise=0.15):
    k = n // 2
    t1, t2 = rng.uniform(0, np.pi, k), rng.uniform(0, np.pi, n - k)
    x = np.r_[np.c_[np.cos(t1), np.sin(t1)], np.c_[1 - np.cos(t2), 0.5 - np.sin(t2)]]
    y = np.r_[np.zeros(k, int), np.ones(n - k, int)]
    return x + rng.normal(0, noise, x.shape), y


def currents(x, W, b):
    return np.clip(0.35e-3 + 0.25e-3 * (x @ W + b), 0, 0.8e-3)


def rate_ideal(I):
    return np.interp(I, I_GRID, RATE_IDEAL)


def count(I, rng, sigma):
    """spike count in TW; each cycle draws its own V_set (sigma in V; 0 = deterministic)"""
    out = np.zeros(I.shape)
    flat_I, res = I.ravel(), out.ravel()
    ii = np.clip(np.searchsorted(I_GRID, flat_I), 1, len(I_GRID) - 1)
    for n, (i_idx, Iv) in enumerate(zip(ii, flat_I)):
        row = ISI_TAB[i_idx]                    # ISI vs V_set at the nearest grid current (above)
        if sigma == 0:
            isi = np.interp(m.VSET, VS_GRID, row)
            res[n] = np.floor(TW / isi) if np.isfinite(isi) else 0
            continue
        vs = rng.normal(m.VSET, sigma, 120)
        isis = np.interp(vs, VS_GRID, np.where(np.isfinite(row), row, 1e3))
        res[n] = np.sum(np.cumsum(isis) <= TW)
    return out


def ridge(F, y, lam=1e-2):
    F1 = np.c_[F, np.ones(len(F))]
    Y = np.eye(2)[y]
    return np.linalg.solve(F1.T @ F1 + lam * np.eye(F1.shape[1]), F1.T @ Y)


def predict(F, Wo):
    return np.argmax(np.c_[F, np.ones(len(F))] @ Wo, axis=1)


acc = {k: [] for k in ("linear", "ideal", "count", "3 %", "10 %")}
for seed in range(10):
    rng = np.random.default_rng(1000 + seed)
    xtr, ytr = moons(400, rng); xte, yte = moons(400, rng)
    W = rng.normal(0, 1.5, (2, N)); b = rng.normal(0, 1.0, N)
    Itr, Ite = currents(xtr, W, b), currents(xte, W, b)
    scale = TW                                    # rates -> expected counts, so all cases share one read-out
    Ftr = rate_ideal(Itr) * scale
    Wo = ridge(Ftr, ytr)
    acc["ideal"].append(np.mean(predict(rate_ideal(Ite) * scale, Wo) == yte))
    acc["count"].append(np.mean(predict(count(Ite, rng, 0), Wo) == yte))
    acc["3 %"].append(np.mean(predict(count(Ite, rng, 0.03 * m.VSET), Wo) == yte))
    acc["10 %"].append(np.mean(predict(count(Ite, rng, 0.10 * m.VSET), Wo) == yte))
    Wl = ridge(xtr, ytr)
    acc["linear"].append(np.mean(predict(xte, Wl) == yte))
    if seed == 0:
        keep = (xtr, ytr, W, b, Wo)
for k, v in acc.items():
    print("accuracy %-7s: %.3f +- %.3f (mean +- SD, 10 seeds)" % (k, np.mean(v), np.std(v, ddof=1)))

# ---------------- figure ----------------
xtr, ytr, W, b, Wo = keep
gx, gy = np.meshgrid(np.linspace(-1.6, 2.6, 220), np.linspace(-1.2, 1.7, 160))
G = np.c_[gx.ravel(), gy.ravel()]
Z = predict(rate_ideal(currents(G, W, b)) * TW, Wo).reshape(gx.shape)
fig, ax = plt.subplots(1, 2, figsize=(8.0, 3.9), gridspec_kw=dict(width_ratios=[1.3, 1]))
ax[0].contourf(gx, gy, Z, levels=[-0.5, 0.5, 1.5], colors=["#cfe3f3", "#fbe1c8"])
ax[0].contour(gx, gy, Z, levels=[0.5], colors="k", linewidths=1.2)
ax[0].plot(*xtr[ytr == 0].T, "o", ms=3, mfc="none", color=m.C_BLUE, label="class A")
ax[0].plot(*xtr[ytr == 1].T, "^", ms=3, mfc="none", color=m.C_VERM, label="class B")
ax[0].set_xlabel("Input $x_1$ (arb. units)"); ax[0].set_ylabel("Input $x_2$ (arb. units)")
ax[0].legend(loc="lower left", frameon=True, framealpha=0.9, facecolor="white", edgecolor="none")
names = list(acc)
mu = [np.mean(acc[k]) for k in names]; sd = [np.std(acc[k], ddof=1) for k in names]
cols = [m.C_GREY, "k", m.C_BLUE, m.C_GREEN, m.C_PURPLE]
ax[1].bar(range(len(names)), mu, yerr=sd, color=cols, capsize=4, width=0.65)
ax[1].set_xticks(range(len(names)))
ax[1].set_xticklabels(["lin.", "ideal", "count", "3%", "10%"], fontsize=12)
ax[1].set_ylim(0.70, 1.06); ax[1].set_ylabel("Test accuracy")
for i, v in enumerate(mu):
    ax[1].text(i, 0.71, "%.2f" % v, ha="center", va="bottom", fontsize=10, color="white")
for a, l in zip(ax, "ab"):
    m.panel(a, l)
fig.tight_layout(w_pad=1.5)
m.save(fig, "G3c_classifier")
