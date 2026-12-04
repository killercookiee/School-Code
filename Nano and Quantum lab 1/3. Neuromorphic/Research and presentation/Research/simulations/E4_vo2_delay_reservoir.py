"""E4 toy model: a single VO2-like nonlinear node with delayed feedback used as a reservoir (Appeltant 2011 scheme).

Node: T dx/dt = -x + f(s), f = steep sigmoid (stand-in for the insulator-metal switch), T = device relaxation
(t50 = 0.12 us measured on device 2p2 at low readout). Input u(k) is held for tau = N*theta and multiplied by a
random binary mask (virtual nodes). Within one theta the drive s is constant, so x is integrated exactly.
Task: NARMA-10 one-step target, ridge readout. Toy only: not a device model.
Run: /Users/killercookie/neuro_venv/bin/python E4_vo2_delay_reservoir.py <out.png>
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)
T = 0.12e-6           # node time constant (s), our t50
N = 50                # virtual nodes
L = 3000                # input samples
WASH, NTRAIN = 200, 2000


def narma10(u):
    y = np.zeros_like(u)
    for k in range(9, len(u) - 1):
        y[k + 1] = 0.3 * y[k] + 0.05 * y[k] * y[k - 9:k + 1].sum() + 1.5 * u[k - 9] * u[k] + 0.1
    return y


u = rng.uniform(0, 0.5, L)
y = np.roll(narma10(u), -1)  # target for state k is y(k+1), which depends on u(k)...u(k-9)
mask = rng.choice([-1.0, 1.0], N)


W = 0.25  # width of the switching sigmoid (sets the slope at threshold)


def f(s):  # switching nonlinearity, threshold at s = 0.5
    return 1.0 / (1.0 + np.exp(-(s - 0.5) / W))


ETA, GAMMA, BIAS = 1.0, 0.1, 0.0   # best of a 36-point grid at theta/T = 0.2 (run with argument "grid")


def run(theta, eta=None, gamma=None):
    eta = ETA if eta is None else eta
    gamma = GAMMA if gamma is None else gamma
    a = np.exp(-theta / T)
    X = np.zeros((L, N))
    x = 0.0
    prev = np.zeros(N)
    for k in range(L):
        for i in range(N):
            s = eta * prev[i] + gamma * mask[i] * u[k] + BIAS
            fs = f(s)
            x = fs + (x - fs) * a
            X[k, i] = x
        prev = X[k].copy()
    return X


def nrmse(X, y):
    Xb = np.hstack([X, np.ones((len(X), 1))])
    tr = slice(WASH, WASH + NTRAIN)
    te = slice(WASH + NTRAIN, L - 1)
    A = Xb[tr]
    w = np.linalg.solve(A.T @ A + 1e-6 * np.eye(A.shape[1]), A.T @ y[tr])
    p = Xb[te] @ w
    return np.sqrt(np.mean((p - y[te]) ** 2) / np.var(y[te]))


if len(sys.argv) > 2 and sys.argv[2] == "grid":
    for W_ in (0.15, 0.25, 0.4):
        W = W_
        for e_ in (0.7, 0.9, 1.0, 1.1):
            for g_ in (0.1, 0.3, 0.6):
                ETA, GAMMA = e_, g_
                print(W, e_, g_, round(nrmse(run(0.2 * T), y), 3), flush=True)
    sys.exit()

# linear baseline: readout on the last 10 inputs (shift register)
Xlin = np.column_stack([np.roll(u, d) for d in range(10)])
base = nrmse(Xlin, y)
ratios = [0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 5.0]
res = []
for r in ratios:
    e = nrmse(run(r * T), y)
    res.append(e)
    print(f"theta/T={r:4.2f} theta={r*T*1e9:6.1f} ns  input period tau={N*r*T*1e6:5.2f} us  NRMSE={e:.3f}")
print(f"linear shift-register baseline NRMSE={base:.3f}")

fig, ax = plt.subplots(figsize=(6.0, 3.6))
ax.semilogx(ratios, res, "o-", color="#1F4E79", label="toy VO$_2$ delay reservoir, $N=50$")
ax.axhline(base, color="#B03A2E", ls="--", label="linear readout on last 10 inputs")
ax.axvspan(33e-9 / T * 0.98, 33e-9 / T * 1.02, color="#C8741A", alpha=0.6)
ax.text(33e-9 / T * 1.06, 0.665, "one AWG sample\n(33 ns)", color="#C8741A", fontsize=8, va="top")
top = ax.secondary_xaxis("top", functions=(lambda r: r * T * 1e9, lambda t: t / (T * 1e9)))
top.set_xlabel(r"virtual-node spacing $\theta$ (ns) for $T=0.12\,\mu$s")
ax.set_xlabel(r"$\theta/T$")
ax.set_ylabel("NARMA-10 test NRMSE")
ax.legend(fontsize=8, loc="upper center")
ax.grid(alpha=0.3, which="both")
fig.tight_layout()
import os  # default output: the chapter's figure (path relative to this script, not the working directory)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "E4", "toy_delay_reservoir.png"), dpi=200)
