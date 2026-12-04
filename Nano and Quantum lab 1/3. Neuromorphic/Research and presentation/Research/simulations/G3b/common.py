"""Shared settings for the G3b simulations (paths, plot style, device parameters).

Every script in this folder imports this module; it resolves all paths from its own location,
so the scripts can be run from any working directory.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent.parent                     # .../Research
FIGDIR = RESEARCH / "figures" / "G3b"
FIGDIR.mkdir(parents=True, exist_ok=True)
RESULTS = HERE / "results"
RESULTS.mkdir(exist_ok=True)

# Okabe-Ito colour-blind-safe palette
OI = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000"]

# ---- device / circuit parameters of our R5C5 device (lab report, Task 2 and Task 5) -----------
DEV = dict(
    V_set=2.79,      # V, set voltage across the device (mean of 4 loops)
    V_reset=0.29,    # V, reset voltage
    R_HRS=40e3,      # Ohm, insulating state near the set point (52 kOhm at 0 V, 31 kOhm at V_set)
    R_LRS=0.3e3,     # Ohm, metallic state (0.13-0.45 kOhm measured)
    R_S=10e3,        # Ohm, series resistor of the planned oscillator
    C=1e-9,          # F, parallel capacitor
    V0=4.0,          # V, supply
    tau_sw=20e-9,    # s, assumed finite switching time of the idealised switch
)


def style():
    plt.rcParams.update({
        "font.size": 12, "axes.labelsize": 12, "xtick.labelsize": 11, "ytick.labelsize": 11,
        "legend.fontsize": 11, "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 1.6, "pdf.fonttype": 42,
    })


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(FIGDIR / f"{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("wrote", FIGDIR / f"{name}.pdf")
