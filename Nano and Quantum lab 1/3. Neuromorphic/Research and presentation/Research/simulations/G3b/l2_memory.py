"""Level 2, program (c): a 25-oscillator associative memory (oscillatory Hopfield network).

Three 5x5 binary patterns xi^mu (+-1) are stored with the Hebbian rule W = (1/N) sum_mu xi xi^T,
W_ii = 0. Oscillator model (attractive J = +W, second-harmonic injection binarises the phases):
    dphi_i/dtau = -sum_j W_ij sin(phi_i - phi_j) - ks(f) sin(2 phi_i) + sigma(f) xi
    ks: 0 -> 0.2 linearly over f in [0, 0.5], then constant; sigma: 0.1 -> 0 over f in [0, 0.5]; tau_end = 60
Input: a stored pattern with m randomly flipped pixels, written as phases 0 / pi plus Gaussian
phase noise of 0.5 rad (the input is not perfectly binary). Recall = binarised output equal to the
stored pattern or to its inverse (the global phase is arbitrary, so -xi is the same memory).
Baseline: discrete Hopfield network with the same W, asynchronous updates to a fixed point.
200 trials per flip count (pattern chosen at random). Runtime: about 15 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import OI, style, save, RESULTS
from phase_model import integrate, wilson

P = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#.."],
    "L": ["#....", "#....", "#....", "#....", "#####"],
    "X": ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
}
names = list(P)
xi = np.array([[1.0 if c == "#" else -1.0 for row in P[k] for c in row] for k in names])
N = xi.shape[1]
W = xi.T @ xi / N
np.fill_diagonal(W, 0)
overlaps = (xi @ xi.T) / N
print("pattern overlaps:\n", np.round(overlaps, 2))
rng = np.random.default_rng(7)
FLIPS = list(range(0, 11))
NTR = 200


def recalled(s, mu):
    return np.all(s == xi[mu], -1) | np.all(s == -xi[mu], -1)


def hopfield(s, rng):
    s = s.copy()
    for _ in range(20):
        changed = False
        for i in rng.permutation(N):
            h = W[i] @ s
            new = 1.0 if h > 0 else (-1.0 if h < 0 else s[i])
            if new != s[i]:
                s[i] = new
                changed = True
        if not changed:
            break
    return s


res = dict(overlaps=overlaps.tolist(), flips=FLIPS, osc=[], hop=[], stable_patterns=[])
for mu in range(3):
    res["stable_patterns"].append(bool(np.all(np.sign(W @ xi[mu]) == xi[mu])))
example = None
for m in FLIPS:
    mus = rng.integers(0, 3, NTR)
    s_in = xi[mus].copy()
    for t in range(NTR):
        s_in[t, rng.choice(N, m, replace=False)] *= -1
    phi0 = np.where(s_in > 0, 0.0, np.pi) + 0.5 * rng.standard_normal(s_in.shape)
    phi = integrate(phi0, W, 60.0, dt=0.05, ks=lambda f: 0.2 * min(1, f / 0.5),
                    sigma=lambda f: 0.1 * max(0, 1 - f / 0.5), rng=rng)
    s_out = np.sign(np.cos(phi))
    ok_o = recalled(s_out, mus)
    ok_h = np.array([recalled(hopfield(s_in[t], rng), mus[t]) for t in range(NTR)])
    res["osc"].append([float(ok_o.mean())] + list(wilson(int(ok_o.sum()), NTR)))
    res["hop"].append([float(ok_h.mean())] + list(wilson(int(ok_h.sum()), NTR)))
    print(f"{m} flips: oscillator {ok_o.mean():.3f}  Hopfield {ok_h.mean():.3f}")
    if m == 5:
        t = int(np.nonzero(ok_o)[0][0])
        example = (s_in[t], s_out[t], int(mus[t]))
json.dump(res, open(RESULTS / "l2_memory.json", "w"), indent=1)

from matplotlib.colors import ListedColormap
CM = ListedColormap(["#E8E8E8", OI[0]])   # -1 light grey, +1 blue
style()
fig = plt.figure(figsize=(7.4, 3.6))
gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 1, 0.9, 3.4], hspace=0.45, wspace=0.12)
for k in range(3):
    ax = fig.add_subplot(gs[0, k])
    ax.imshow(xi[k].reshape(5, 5), cmap=CM, vmin=-1, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
    ax.set_title(f"stored {names[k]}", fontsize=11)
s_in, s_out, mu = example
for k, (img, lab) in enumerate(((s_in, "input, 5 flips"), (s_out * np.sign(s_out @ xi[mu]), "output"))):
    ax = fig.add_subplot(gs[1, k])
    ax.imshow(img.reshape(5, 5), cmap=CM, vmin=-1, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
    ax.set_title(lab, fontsize=11)
ax = fig.add_subplot(gs[:, 4])
o = np.array(res["osc"]); h = np.array(res["hop"])
ax.errorbar(FLIPS, o[:, 0], yerr=[o[:, 0] - o[:, 1], o[:, 2] - o[:, 0]], fmt="o-", color=OI[0], capsize=3,
            label="oscillators")
ax.errorbar(FLIPS, h[:, 0], yerr=[h[:, 0] - h[:, 1], h[:, 2] - h[:, 0]], fmt="s--", color=OI[1], capsize=3,
            label="discrete Hopfield")
ax.set_xlabel("flipped pixels (of 25)")
ax.set_xticks([0, 2, 4, 6, 8, 10])
ax.set_ylabel("recall probability")
ax.set_ylim(0, 1.05)
ax.legend(frameon=False, fontsize=10)
save(fig, "G3b_memory")
