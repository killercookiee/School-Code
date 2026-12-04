"""
vo2dev.py : shared device model and plotting style for the G3c simulations
(spiking neurons built from the VO2 nanogap device R5C5).

Everything that is MEASURED comes from the student's raw data (read only):
    /Users/killercookie/neuro_lab/neuromorph_phi/task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt
and from the lab report (pair 11, Nov 2026).  Everything else is an ASSUMPTION and is marked as such.

Device model (quasi-static threshold switch, "two-state" model):
  * insulating state (HRS): I = i_hrs(V), the measured up-branch of R5C5, fitted with
        i_hrs(V) = V / R0 * exp((|V|/V1)^p)
    (R0 ~ 49 kOhm at low bias, chord resistance ~30 kOhm just before the set).  The device is taken as
    symmetric in polarity (VO2 nanogap devices switch in both polarities: Posa et al. 2023).
  * the device sets (HRS -> LRS) when |V| reaches V_set (measured 2.79 +- 0.09 V, mean +- SD of 4 loops).
  * metallic state (LRS): the measured LRS is a VOLTAGE CLAMP (V stays at 0.23-0.30 V while I runs from
    0.67 to 1.7 mA).  We model it as V = V_H + r_on * I with V_H = 0.23 V and choose r_on so that the
    device leaves the LRS exactly at the measured reset point (V_reset = 0.29 V, I_hold = 0.67 mA):
        r_on = (V_reset - V_H) / I_hold = 90 Ohm.
    It lies between the 60 Ohm of the fully metallic film (Task 3, whole circuit) and 450 Ohm (largest
    LRS chord resistance).  ASSUMPTION: the clamp holds at the mA currents of a capacitor discharge,
    which were never measured (myDAQ limit 2 mA).
  * the device resets (LRS -> HRS) when |I| falls below I_hold = 0.67 mA (equivalently |V| < V_reset).
  * switching is instantaneous; after a reset the device is given a dead time T_TH = 0.12 us (relaxation
    t50 of the supervisor's device 2p2, NOT measured on R5C5) during which the node is held at V_reset.
"""
import os
import numpy as np
from scipy.optimize import curve_fit
from scipy.integrate import quad

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.abspath(os.path.join(HERE, "..", "..", "figures", "G3c"))
DATA = "/Users/killercookie/neuro_lab/neuromorph_phi/task_2_measurement"
os.makedirs(FIG, exist_ok=True)

# ---------------- measured values (lab report, Table of set/reset points) ----------------
VSET_LOOPS = np.array([2.896, 2.797, 2.775, 2.673])      # V, last point before the set, 4 loops
ISET_LOOPS = np.array([0.094, 0.094, 0.095, 0.086]) * 1e-3  # A, current just before the set
VRESET_LOOPS = np.array([0.302, 0.300, 0.248, 0.297])    # V
VSET = VSET_LOOPS.mean()            # 2.785 V
VSET_SD = VSET_LOOPS.std(ddof=1)    # 0.093 V (dominated by a monotonic drift, see chapter)
VRESET = 0.29                       # V
I_HOLD = 0.67e-3                    # A, current just before the reset (median of 4 loops)
V_H = 0.23                          # V, LRS clamp voltage (lowest LRS bias seen)
R_ON = (VRESET - V_H) / I_HOLD      # Ohm, = 90 Ohm (derived, see docstring)
T_TH = 0.12e-6                      # s, thermal relaxation dead time (device 2p2: ASSUMPTION for R5C5)
R_CONST = 40e3                      # Ohm, the "about 40 kOhm" constant leak of the simple LIF picture
I0_OFFSET = -0.33e-6                # A, current offset of the set-up (lab report)


def _split_cycles():
    d = np.loadtxt(os.path.join(DATA, "task_2_switch_sweep_r5c5_3cyc.txt"), comments="#", skiprows=3)
    zero = np.where(d[:, 1] == 0)[0]
    b = sorted(set([zero[0]] + [z for z in zero[1:] if z - 1 not in zero] + [len(d)]))
    return d, [(a, c) for a, c in zip(b[:-1], b[1:]) if c - a > 50]


def hrs_branches():
    """list of (V, I) arrays: the insulating up-branch of each of the 3 cycles, offset corrected."""
    d, cyc = _split_cycles()
    out = []
    for a, c in cyc:
        x = d[a:c + 1]
        s = np.where(np.abs(np.diff(x[:, 5])) > 1.5e-4)[0][0]     # last point before the set
        out.append((x[:s + 1, 4], x[:s + 1, 5] - I0_OFFSET))
    return out


def _f(V, R0, V1, p):
    return V / R0 * np.exp((V / V1) ** p)


def fit_hrs():
    """fit of the pooled 3 cycles; returns (params, per-cycle params array)"""
    br = hrs_branches()
    per = []
    for V, I in br:
        m = V > 0.05
        per.append(curve_fit(_f, V[m], I[m], p0=[49e3, 3.2, 5.5])[0])
    V = np.concatenate([b[0] for b in br]); I = np.concatenate([b[1] for b in br])
    m = V > 0.05
    p = curve_fit(_f, V[m], I[m], p0=[49e3, 3.2, 5.5])[0]
    return p, np.array(per)


HRS_P, HRS_PER = fit_hrs()


def i_hrs(V, p=None):
    """insulating-state current (A) at bias V (V), symmetric in polarity.
    Above the measured range (V > 2.80 V) this is an EXTRAPOLATION of the fit."""
    p = HRS_P if p is None else p
    V = np.asarray(V, float)
    return np.sign(V) * _f(np.abs(V), *p)


# ---------------- single-device leaky integrate-and-fire neuron ----------------
# Node equation in the insulating state:  C dV/dt = I_in - V/R_par - i_hrs(V)
#   current-source drive: R_par = inf ;  bench drive V0 through R_S:  I_in = V0/R_S, R_par = R_S
def t_charge(I_in, C, vset=VSET, vstart=VRESET, R_par=np.inf, leak="meas"):
    """time (s) to charge from vstart to vset; np.inf when the node never reaches vset."""
    g = 0.0 if np.isinf(R_par) else 1.0 / R_par
    if leak == "const":
        geff = g + 1.0 / R_CONST
        vinf = I_in / geff
        if vinf <= vset:
            return np.inf
        return C / geff * np.log((vinf - vstart) / (vinf - vset))
    vv = np.linspace(vstart, vset, 400)
    if np.any(I_in - g * vv - i_hrs(vv) <= 0):
        return np.inf
    return quad(lambda v: C / (I_in - g * v - i_hrs(v)), vstart, vset, limit=200)[0]


def t_discharge(I_in, C, vset=VSET, R_par=np.inf, r_on=R_ON):
    """time (s) for the LRS to discharge the node from vset to the reset; np.inf = latch-up
    (the source alone holds the device above I_hold: 'excitation block')."""
    g = 0.0 if np.isinf(R_par) else 1.0 / R_par
    gt = g + 1.0 / r_on
    vinf = (I_in + V_H / r_on) / gt               # where the node would settle in the LRS
    v_end = V_H + r_on * I_HOLD                   # = VRESET for the default r_on
    if vinf >= v_end:
        return np.inf
    return C / gt * np.log((vset - vinf) / (v_end - vinf))


def isi(I_in, C, vset=VSET, R_par=np.inf, leak="meas", dead=T_TH):
    tc = t_charge(I_in, C, vset, R_par=R_par, leak=leak)
    td = t_discharge(I_in, C, vset, R_par=R_par)
    return tc + td + dead


def energy_per_spike(I_in, C, vset=VSET, R_par=np.inf, V0=None):
    """energy (J) drawn from the source in one firing cycle, and the capacitor part C(Vset^2-Vreset^2)/2.
    Current-source drive: E = I_in * int V dt ; voltage drive: E = V0 * int I dt."""
    g = 0.0 if np.isinf(R_par) else 1.0 / R_par
    src = (lambda v: I_in * v) if V0 is None else (lambda v: V0 * (I_in - g * v))
    # charging: dt = C dv / I_net
    e1 = quad(lambda v: src(v) * C / (I_in - g * v - i_hrs(v)), VRESET, vset, limit=200)[0]
    # discharging: integrate in time
    td = t_discharge(I_in, C, vset, R_par=R_par)
    gt = g + 1.0 / R_ON
    vinf = (I_in + V_H / R_ON) / gt
    t = np.linspace(0, td, 2000)
    v = vinf + (vset - vinf) * np.exp(-t * gt / C)
    e2 = np.trapezoid(src(v), t)
    e3 = src(VRESET) * T_TH
    return e1 + e2 + e3, 0.5 * C * (vset ** 2 - VRESET ** 2)


# ---------------- plotting style ----------------
# Okabe-Ito colour-blind-safe set
C_BLUE, C_ORANGE, C_GREEN, C_VERM, C_PURPLE, C_SKY, C_YEL, C_GREY = (
    "#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#666666")

plt.rcParams.update({
    "font.size": 14, "axes.labelsize": 14, "legend.fontsize": 13.5, "xtick.labelsize": 13.5,
    "ytick.labelsize": 13.5, "axes.linewidth": 0.8, "lines.linewidth": 1.6, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.facecolor": "white", "axes.grid": True, "grid.color": "#e3e3e3",
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.bbox": "tight", "savefig.dpi": 200, "mathtext.fontset": "dejavusans",
})


def panel(ax, letter):
    ax.text(-0.2, 1.02, letter, transform=ax.transAxes, fontsize=15, fontweight="bold", va="bottom")


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIG, f"{name}.{ext}"))
    plt.close(fig)
    print("  saved", os.path.join(FIG, name + ".pdf/.png"))


def grid_2_1(height=7.0):
    """8-in wide figure: two panels on top, one wide panel below (fonts >= 11 pt at 16.4 cm width)"""
    fig = plt.figure(figsize=(8.0, height))
    gs = fig.add_gridspec(2, 2)
    return fig, [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])]
