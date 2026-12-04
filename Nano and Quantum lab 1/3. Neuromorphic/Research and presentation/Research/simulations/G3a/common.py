"""Shared settings of the G3a run scripts: paths, plot style, the calibrated device parameters."""
import os
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = "/Users/killercookie/neuro_ws/Research/figures/G3a"
os.makedirs(FIG, exist_ok=True)
RESULTS = os.path.join(HERE, "results")
os.makedirs(RESULTS, exist_ok=True)

# colour-blind-safe set (Okabe-Ito), always combined with different line styles / markers
BLACK, ORANGE, SKY, GREEN, YELLOW, BLUE, VERMIL, PURPLE = (
    "#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7")

plt.rcParams.update({
    "font.size": 12, "axes.labelsize": 12, "legend.fontsize": 10.5, "xtick.labelsize": 11,
    "ytick.labelsize": 11, "axes.linewidth": 0.8, "lines.linewidth": 1.6, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.facecolor": "white", "axes.grid": True, "grid.color": "#e0e0e0",
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.04, "mathtext.fontset": "dejavusans",
})


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIG, f"{name}.{ext}"), dpi=200)
    plt.close(fig)
    print("  saved", os.path.join(FIG, name + ".pdf"))


def dump(name, obj):
    def conv(o):
        if isinstance(o, (np.floating, np.integer)):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
        return str(o)
    with open(os.path.join(RESULTS, name + ".json"), "w") as f:
        json.dump(obj, f, indent=1, default=conv)


def load(name):
    with open(os.path.join(RESULTS, name + ".json")) as f:
        return json.load(f)


def staircase(v_list, hold):
    """V0(t) as the staircase of the myDAQ sweep (one value per hold time)"""
    v = np.asarray(v_list, float)
    return lambda t: v[min(int(t // hold), len(v) - 1)]


def sweep_points(out, n_steps, hold, j=None):
    """last recorded point of every staircase step (the value the DC program would have saved)"""
    t = out["t"]
    idx = [int(np.searchsorted(t, (k + 1) * hold - 1e-12) - 1) for k in range(n_steps)]
    sel = lambda a: a[idx] if j is None else a[idx, j]
    return {k: sel(out[k]) for k in ("V", "Is", "T", "s")}
