"""
G2a_common.py : shared loaders, constants and plot style for the G2a re-analysis of the DC data of
device R5C5 (Tasks 2 and 3 of the lab).  Imported by the g2a_0*.py scripts; runs from any folder.

Raw data are read only from /Users/killercookie/neuro_lab/neuromorph_phi/ (never written).
Figures go to Research/figures/G2a/ as PDF and PNG, numbers to Research/analysis/G2a/results/*.json.
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "/Users/killercookie/neuro_lab/neuromorph_phi"
FIGS = os.path.normpath(os.path.join(HERE, "..", "..", "figures", "G2a"))
RES = os.path.join(HERE, "results")
os.makedirs(FIGS, exist_ok=True)
os.makedirs(RES, exist_ok=True)

RS = 2170.0            # series resistor (Ohm), handheld multimeter, +- 5 Ohm
I0 = -0.33e-6          # current offset of the set-up (zero offset of AI1 / RS), from the report's linear fits
SI0 = 0.05e-6          # its uncertainty (scatter between the fits: -0.25 ... -0.36 uA)
KB = 8.617333e-5       # Boltzmann constant (eV/K)
T0C = 273.15

# colour-blind-safe set (Okabe-Ito)
BLUE, ORANGE, GREEN, RED, PURPLE, SKY, BLACK, GREY = (
    "#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#000000", "#7a7a7a")

# Figures are drawn 6.9 in wide and included at the text width (6.46 in): a 12 pt font is 11.2 pt on the page.
W = 6.9
plt.rcParams.update({
    "font.size": 12, "axes.labelsize": 12, "legend.fontsize": 12,
    "xtick.labelsize": 12, "ytick.labelsize": 12, "font.family": "sans-serif",
    "axes.linewidth": 0.8, "lines.linewidth": 1.6, "lines.markersize": 3.5,
    "axes.grid": True, "grid.color": "#e2e2e2", "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "legend.handlelength": 1.4, "legend.labelspacing": 0.25, "legend.borderaxespad": 0.2,
    "legend.handletextpad": 0.4,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
})


def tag(ax, letter, x=-0.02, y=1.04):
    ax.text(x, y, letter, transform=ax.transAxes, fontsize=14, fontweight="bold", ha="right", va="bottom")


def save(fig, name):
    """write <name>.pdf and <name>.png into Research/figures/G2a/"""
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIGS, f"{name}.{ext}"), dpi=200)
    plt.close(fig)
    print("  saved figures/G2a/" + name + ".pdf/.png")


def dump(name, obj):
    with open(os.path.join(RES, name + ".json"), "w") as f:
        json.dump(obj, f, indent=1, default=float)
    print("  wrote results/" + name + ".json")


def load_result(name):
    with open(os.path.join(RES, name + ".json")) as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------------
#  loaders
# ------------------------------------------------------------------------------------------------
def load_iv(rel):
    """columns: t, V_set, V_AI0, V_AI1, V_bias, I   (file of the C# control program)"""
    return np.loadtxt(os.path.join(DATA, rel), comments="#", skiprows=3)


def load_rt():
    """R(T) run of Task 3.  Returns dict with t (s), T (C), Vb (V), I (A, raw), R (Ohm, offset corrected),
    cool (bool flag written by the program), heat/coolm (bool masks split at the temperature maximum)."""
    rows = []
    with open(os.path.join(DATA, "task_3_measurement/task_3_r5c5_RT.txt")) as f:
        for ln in f:
            if ln[0] in "#t":
                continue
            p = ln.split("\t")
            rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
    d = np.array(rows)
    t, T, Vb, I = d[:, 0], d[:, 5], d[:, 8], d[:, 9]
    R = Vb / (I - I0)
    k = 9
    Ts = np.convolve(T, np.ones(k) / k, mode="same")
    imax = int(np.argmax(Ts[5:-5]) + 5)
    idx = np.arange(len(d))
    return dict(t=t, T=T, Vb=Vb, I=I, R=R, flag=d[:, 11].astype(bool), heat=idx <= imax, cool=idx > imax,
                imax=imax, Vpel=d[:, 2])


def find_jumps(I, thr):
    return [i for i in range(len(I) - 1) if abs(I[i + 1] - I[i]) > thr]


def r5c5_loops():
    """The four switching loops of R5C5 (first loop + three cycles).
    Each loop: dict(name, d (raw array), i_set, i_res) with i_set = index of the last point before the set
    jump and i_res = index of the last full LRS point before the reset jump."""
    out = []
    d = load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    j = find_jumps(d[:, 5], 2e-4)
    out.append(dict(name="first loop", d=d, i_set=j[0], i_res=j[1]))
    d3 = load_iv("task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt")
    zero = np.where(d3[:, 1] == 0)[0]
    bounds = sorted(set([zero[0]] + [z for z in zero[1:] if z - 1 not in zero] + [len(d3)]))
    cyc = [(a, b) for a, b in zip(bounds[:-1], bounds[1:]) if b - a > 50]
    for n, (a, b) in enumerate(cyc):
        c = d3[a:b + 1] if b < len(d3) else d3[a:b]
        j = find_jumps(c[:, 5], 1.5e-4)
        s, r = j[0], j[-1]
        if c[r, 4] < 0.1:       # point averaged across the reset transition (cycle 2): last full LRS point
            r -= 1
        out.append(dict(name=f"cycle {n + 1}", d=c, i_set=s, i_res=r))
    return out


def hrs_up(loop, vmin=0.25):
    """HRS points of the up-sweep of one loop (V_bias > vmin, up to and including the last point before set).
    Returns V_bias, I (offset corrected), R, P."""
    d = loop["d"]
    k = np.arange(len(d)) <= loop["i_set"]
    V, I = d[k, 4], d[k, 5] - I0
    m = V > vmin
    V, I = V[m], I[m]
    return V, I, V / I, V * I


def linfit(x, y, w=None):
    """straight line y = a + b x by (weighted) least squares; returns a, b, sa, sb, cov_ab, rms, chi2/dof.
    Uncertainties are scaled with the scatter of the residuals (no a-priori errors)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    w = np.ones_like(x) if w is None else np.asarray(w, float)
    A = np.vstack([np.ones_like(x), x]).T * np.sqrt(w)[:, None]
    p, *_ = np.linalg.lstsq(A, y * np.sqrt(w), rcond=None)
    r = y - (p[0] + p[1] * x)
    dof = len(x) - 2
    s2 = np.sum(w * r ** 2) / dof
    cov = s2 * np.linalg.inv(A.T @ A)
    return p[0], p[1], np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1]), cov[0, 1], np.sqrt(np.mean(r ** 2)), s2
