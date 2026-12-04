"""
g2b_common.py : shared helpers of the G2b analysis (pulsed data of the VO2 lab).

Reads the files of the relaxation-time measurement program (READ ONLY raw data),
subtracts zero levels, computes R(t) with uncertainty bands, and holds the plot style.
Runs from any folder: every path is absolute or relative to this file.
"""
import glob
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "/Users/killercookie/neuro_lab/neuromorph_phi"
T4 = os.path.join(DATA, "task_4_measurement")
SUP = os.path.join(DATA, "teacher data", "lab2")
FIG = os.path.normpath(os.path.join(HERE, "..", "..", "figures", "G2b"))
os.makedirs(FIG, exist_ok=True)

Z0 = 50.0            # wave impedance, source and load resistance (Ohm)
PULSE_GAIN = 1.005   # measured (pulse level / entered) / (pre-pulse level / entered) of the unclipped shots

# Okabe-Ito colour-blind-safe set
BLACK, ORANGE, SKY, GREEN, YELLOW, BLUE, VERM, PURPLE = (
    "#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7")
GREY = "#777777"

plt.rcParams.update({
    "font.size": 12.5, "axes.labelsize": 13.5, "legend.fontsize": 12.5,
    "xtick.labelsize": 12.5, "ytick.labelsize": 12.5,
    "font.family": "sans-serif", "mathtext.fontset": "dejavusans",
    "axes.linewidth": 0.8, "lines.linewidth": 1.6, "lines.markersize": 5,
    "axes.grid": True, "grid.color": "#dddddd", "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "figure.dpi": 100, "savefig.dpi": 200,
})


def save(fig, name):
    """write <name>.pdf and <name>.png into Research/figures/G2b/"""
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIG, f"{name}.{ext}"))
    plt.close(fig)
    print("  saved", os.path.join(FIG, name + ".pdf/.png"))


def read_pulse(path):
    """parameters (dict of strings), t (us), CH2 = reference (V), CH1 = transmitted (V)"""
    with open(path, encoding="utf-8", errors="replace") as f:
        L = f.read().split("\n")
    io = [i for i, l in enumerate(L) if l.startswith("oscilloscope data")][0]
    P = dict(m.split("=", 1) for m in (L[0] + "; " + L[io]).split("; ") if "=" in m)
    P["_columns"] = L[io + 1]
    rows = [l.split("\t") for l in L[io + 2:] if l.count("\t") >= 2]
    d = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows])
    return P, d[:, 0], d[:, 1], d[:, 2]


def sup_files():
    return sorted(glob.glob(os.path.join(SUP, "chip4_2p2_*.txt")))


def zero_levels(t, c2, c1, t_before=-0.15):
    """zero level of each channel from the points before the trigger:
    returns mean, standard error of the mean and single-point standard deviation for CH2 and CH1"""
    m = t < t_before
    n = m.sum()
    return dict(z2=c2[m].mean(), z1=c1[m].mean(), s2=c2[m].std(ddof=1), s1=c1[m].std(ddof=1),
                e2=c2[m].std(ddof=1) / np.sqrt(n), e1=c1[m].std(ddof=1) / np.sqrt(n), n=n)


def R_of(v2, v1, eta):
    """R = 2 Z0 (eta V_in / V_trans - 1)"""
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * Z0 * (eta * np.asarray(v2, float) / np.asarray(v1, float) - 1)


def sigma_R(R, v2, v1, s2, s1, eta, s_eta):
    """Gaussian propagation: sigma_R = (R + 2 Z0) sqrt((s1/v1)^2 + (s2/v2)^2 + (s_eta/eta)^2)"""
    return (np.asarray(R) + 2 * Z0) * np.sqrt((s1 / np.asarray(v1)) ** 2 + (s2 / np.asarray(v2)) ** 2 + (s_eta / eta) ** 2)


def smooth(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def device_voltage(Vin_50, R):
    """Voltage on a series device R between a 50-ohm source and a 50-ohm load.
    Vin_50 is the amplitude the generator delivers into a matched 50-ohm load (what CH2 shows),
    so the open-circuit source voltage is 2 Vin_50 and I = 2 Vin_50 / (R + 2 Z0)."""
    R = np.asarray(R, float)
    I = 2 * np.asarray(Vin_50, float) / (R + 2 * Z0)
    return I * R, I, I * I * R        # V_dev, I, P_dev


# ----------------------------------------------------------------------------------------------
#  one shot = pre-pulse (readout 1), programming pulse, after-pulse (readout 2)
# ----------------------------------------------------------------------------------------------
def _cross(t, v, lvl, rising, after):
    if rising:
        i = np.where((v[:-1] < lvl) & (v[1:] >= lvl) & (t[:-1] > after))[0][0]
    else:
        i = np.where((v[:-1] > lvl) & (v[1:] <= lvl) & (t[:-1] > after))[0][0]
    return t[i] + (lvl - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])


def load_shot(path, guard=0.035):
    """Read a three-level shot.  Returns a dict with the zero-subtracted traces, the three edge times
    (mid-level crossings of CH2: 0->pre t1, pre->pulse t2, pulse->readout t3), the end of the readout t4,
    the measured input levels and the masks of the three plateaus (guard = time skipped after an edge).
    A clipped CH2 plateau is replaced by the entered amplitude times the measured/entered ratio of the
    pre-pulse of the same shot times PULSE_GAIN (in the unclipped shots the pulse level reads 0.3-0.7 %
    more than the pre-pulse, relative to the entered values; see g2b_01, step 3)."""
    P, t, c2, c1 = read_pulse(path)
    z = zero_levels(t, c2, c1)
    v2, v1 = c2 - z["z2"], c1 - z["z1"]
    pre, pu, ro = (float(P[k]) for k in ("pre_pulse_amplitude_V", "pulse_amplitude_V", "after_pulse_amplitude_V"))
    npre, npu, nro = (int(P[k]) for k in ("pre_pulse_length_samples", "pulse_length_samples", "after_pulse_length_samples"))
    t1 = _cross(t, v2, pre / 2, True, -1.0)
    t2 = _cross(t, v2, (pre + pu) / 2, True, t1 + 0.03)
    t3 = _cross(t, v2, (pu + ro) / 2, False, t2 + 0.02)
    t4 = t3 + nro / 30.0
    m_pre = (t > t1 + guard) & (t < t2 - 0.02)
    m_pu = (t > t2 + guard) & (t < t3 - 0.02)
    m_ro = (t > t3 + guard) & (t < t4 - 0.03)
    clip = float(P["ch2_clipped_fraction"])
    Vpre, Vro = v2[m_pre].mean(), v2[m_ro].mean()
    scale = Vpre / pre * PULSE_GAIN
    Vpu = pu * scale if clip > 0 else v2[m_pu].mean()
    vin = v2.copy()                                   # reference with the clipped plateau repaired
    if clip > 0:
        vin[c2 >= c2.max() - 1e-9] = Vpu
    late = t > t4 + 0.6                               # baseline long after the sequence
    return dict(path=path, name=os.path.basename(path), P=P, t=t, c2=c2, c1=c1, v2=v2, v1=v1, vin=vin, z=z,
                eta=float(P["analysis_throughput"]), entered=(pre, pu, ro), n=(npre, npu, nro),
                te=np.array([t1, t2, t3]), t4=t4, V=np.array([Vpre, Vpu, Vro]), scale=scale, clip=clip,
                masks=(m_pre, m_pu, m_ro), z1_shift=c1[late].mean() - z["z1"], z2_shift=c2[late].mean() - z["z2"],
                step1=np.min(np.diff(np.unique(c1))), step2=np.min(np.diff(np.unique(c2))))


# ----------------------------------------------------------------------------------------------
#  linear parasitic response of the chip (displacement current through the pads and the substrate)
# ----------------------------------------------------------------------------------------------
def kernel(kp, x):
    """step response of the parasitic path in mV of CH1 per volt of input step; x = time after the edge (us)"""
    a1, tau1, a2, tau2 = kp
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    ok = x > 0
    out[ok] = a1 * np.exp(-x[ok] / tau1) + a2 * np.exp(-x[ok] / tau2)
    return out


def parasitic(S, kp, tt=None):
    """parasitic CH1 signal (V) of shot S: sum over the three edges of (input step) x kernel"""
    tt = S["t"] if tt is None else tt
    dV = np.array([S["V"][0], S["V"][1] - S["V"][0], S["V"][2] - S["V"][1]])
    return sum(d * kernel(kp, tt - e) for d, e in zip(dV, S["te"])) * 1e-3


def fit_kernel(shots, kp0=(0.9, 0.03, 0.2, 0.3)):
    """Joint least-squares fit of CH1 on the three plateaus of several non-switching shots:
        CH1(t) = g_segment * V_segment + sum_edges dV * kernel(t - t_edge)
    g (mV/V) is free for every plateau of every shot (so a voltage-dependent resistance is allowed),
    the kernel (a1, tau1, a2, tau2) is shared.  Returns kp, its errors, and per shot the plateau
    resistances with their statistical errors (from the covariance, scaled with the residual rms)."""
    from scipy.optimize import least_squares
    data = []
    for S in shots:
        m = S["masks"][0] | S["masks"][1] | S["masks"][2]
        seg = np.where(S["masks"][0][m], 0, np.where(S["masks"][1][m], 1, 2))
        data.append((S["t"][m], S["v1"][m] * 1e3, seg, S["V"][seg]))
    ns = len(shots)

    def resid(p):
        kp = p[3 * ns:]
        out = []
        for k, (S, (tt, y, seg, Vs)) in enumerate(zip(shots, data)):
            g = p[3 * k:3 * k + 3][seg]
            out.append(g * Vs + parasitic(S, kp, tt) * 1e3 - y)
        return np.concatenate(out)

    p0 = []
    for S, (tt, y, seg, Vs) in zip(shots, data):
        p0 += [y[seg == j].mean() / S["V"][j] for j in range(3)]
    p0 += list(kp0)
    lo = [0] * (3 * ns) + [0, 0.005, 0, 0.08]
    hi = [np.inf] * (3 * ns) + [20, 0.08, 5, 3.0]
    r = least_squares(resid, p0, bounds=(lo, hi))
    dof = len(r.fun) - len(r.x)
    rms = np.sqrt(np.sum(r.fun ** 2) / dof)
    cov = np.linalg.pinv(r.jac.T @ r.jac) * rms ** 2
    err = np.sqrt(np.diag(cov))
    res = []
    for k, S in enumerate(shots):
        g, eg = r.x[3 * k:3 * k + 3], err[3 * k:3 * k + 3]
        R = 2 * Z0 * (S["eta"] * 1e3 / g - 1)
        res.append(dict(g=g, eg=eg, R=R, eR=(R + 2 * Z0) * eg / g))
    return r.x[3 * ns:], err[3 * ns:], res, rms


# ----------------------------------------------------------------------------------------------
#  lumped self-heating model in the variable x = (T - T0)/T1 = ln(R0/R)
#     tau dx/dt = -x + c P(t),   P = (2 V_in)^2 R / (R + 2 Z0)^2,   R = R0 exp(-x)
#  (C_th dT/dt = P - (T - T0)/R_th with the exponential thermometer R = R0 exp(-(T - T0)/T1);
#   c = R_th / T1 in 1/mW, tau = R_th C_th)
# ----------------------------------------------------------------------------------------------
def thermal_x(vin, R0, c, tau, dt, x0=0.0, x_max=6.0):
    """vin: array (..., nt) of the input level (V into 50 ohm) on a regular time grid with step dt (us);
    R0: cold resistance (ohm), scalar or array matching the leading axes.  Exponential integrator.
    Returns x with the shape of vin.  x is capped at x_max (far beyond the transition)."""
    vin = np.asarray(vin, float)
    x = np.zeros_like(vin)
    xn = np.zeros(vin.shape[:-1]) + x0
    f = np.exp(-dt / tau)
    R0 = np.asarray(R0, float)
    for n in range(vin.shape[-1]):
        x[..., n] = xn
        R = R0 * np.exp(-xn)
        Pm = (2 * vin[..., n]) ** 2 * R / (R + 2 * Z0) ** 2 * 1e3          # mW
        xn = np.minimum(xn * f + c * Pm * (1 - f), x_max)
    return x
