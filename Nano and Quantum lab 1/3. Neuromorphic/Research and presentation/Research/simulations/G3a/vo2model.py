"""
vo2model.py  --  compact electro-thermal model of the VO2 nanogap device R5C5 (topic G3a).

Importable by other simulation scripts:

    import sys; sys.path.insert(0, "/Users/killercookie/neuro_ws/Research/simulations/G3a")
    import vo2model as vm
    rt  = vm.fit_rt()                         # fit of the measured R(T) branches (Task 3)
    dev = vm.Device(rt, mode="filament", Rth=vm.RTH_BRIEF, tau_th=1e-6)
    out = vm.simulate(dev, V0=4.0, RS=10e3, C=1e-9, t_end=200e-6)

Physics (all assumptions are stated here and in the chapter G3a):

* Thermal node:  Cth dT/dt = P_hot - (T - T0)/Rth ,  tau_th = Rth*Cth.
* Insulating conduction:  R_I(T) = A exp(Ea / kB T)  (Arrhenius fit to the HEATING branch of the measured
  R(T), 25-55 C), optionally times a field factor exp(-V/Vc) (Posa et al. 2023 use this "Zener" form).
* mode "thermal" (variant A, single node, no filament):
      ln R = (1-x) ln R_I(T) + x ln R_M ,   x = metallic fraction.
  Hysteresis rule ("play operator"): x is clipped into [x_heat(T), x_cool(T)], two logistic curves fitted
  to the heating and the cooling branch.  x stays constant inside the loop, follows the heating branch when
  T rises past it and the cooling branch when T falls below it.
* mode "filament" (variant B): R_I(T) in parallel with a filament that behaves as a constant-voltage element
      I_fil = max(V - Vh, 0) / Ron
  The filament switches ON when T reaches T_on (heating-branch T_IMT) and OFF when T falls below T_off
  (cooling-branch T_IMT).  Vh, Ron come from the measured LRS branch of Task 2.
* Circuit: source V0 -- series RS -- node V; capacitor C (+ parasitic Cp) and the device from node to ground.

Integrator: exponential (exact for frozen device conductance and frozen power) fixed-step scheme, vectorised
over parameter arrays, unconditionally stable; convergence is checked in run_checks.py by halving dt.
"""
import os
import numpy as np

KB = 8.617333e-5                     # Boltzmann constant (eV/K)
DATA = "/Users/killercookie/neuro_lab/neuromorph_phi"
I0_OFFSET = -0.33e-6                 # current offset of the set-up (A), from the lab report
RS_DC = 2170.0                       # series resistor of Tasks 1-3 (Ohm)
T0_ROOM = 22.0                       # stage / room temperature (C) assumed for Task 2

# measured DC switching numbers of R5C5 (lab report, mean of 4 loops)
VSET_MEAS, VRESET_MEAS = 2.79, 0.29          # V
ISET_MEAS, IRESET_MEAS = 0.092e-3, 0.67e-3   # A
PSET_MEAS = VSET_MEAS * ISET_MEAS            # W  (0.26 mW)
TIMT_HEAT, TIMT_COOL = 60.7, 58.1            # C  (R crossing 1 kOhm, report)
# Rth by the rule of the brief: P_set heats from T0 to T_IMT(heating)
RTH_BRIEF = (TIMT_HEAT - T0_ROOM) / 0.27e-3  # K/W  (= 143 K/mW)


# ------------------------------------------------------------------------------------------------
#  data
# ------------------------------------------------------------------------------------------------
def load_iv(rel):
    """columns: t, V_set, V_AI0, V_AI1, V_bias, I  (C# control program format)"""
    return np.loadtxt(os.path.join(DATA, rel), comments="#", skiprows=3)


def load_rt():
    """Task 3 R(T) run of R5C5 -> (T, R, heating_mask) with offset-corrected R (as in make_figures.py)"""
    rows = []
    with open(os.path.join(DATA, "task_3_measurement/task_3_r5c5_RT.txt")) as f:
        for ln in f:
            if ln[0] in "#t":
                continue
            p = ln.split("\t")
            rows.append([float(x) for x in p[:11]])
    d = np.array(rows)
    T = d[:, 5]
    R = d[:, 8] / (d[:, 9] - I0_OFFSET)
    Ts = np.convolve(T, np.ones(9) / 9, mode="same")
    imax = int(np.argmax(Ts[5:-5]) + 5)          # heating / cooling separated at the T maximum
    heat = np.arange(len(T)) <= imax
    return T, R, heat


def binned(T, R, width=0.5):
    """median of log10 R in temperature bins"""
    bins = np.arange(np.floor(T.min()), np.ceil(T.max()) + width, width)
    idx = np.digitize(T, bins)
    Tb = np.array([np.median(T[idx == k]) for k in np.unique(idx)])
    Lb = np.array([np.median(np.log10(R[idx == k])) for k in np.unique(idx)])
    o = np.argsort(Tb)
    return Tb[o], Lb[o]


def lrs_branch(path="task_2_measurement/task_2_switch_sweep_r5c5.txt"):
    """(V_bias, I) of the LRS points of the first loop (I > 0.3 mA)"""
    d = load_iv(path)
    m = d[:, 5] > 3e-4
    return d[m, 4], d[m, 5]


# ------------------------------------------------------------------------------------------------
#  fit of R(T)
# ------------------------------------------------------------------------------------------------
def logistic(T, Tc, w):
    return 1.0 / (1.0 + np.exp(-(T - Tc) / w))


def fit_rt():
    """Fit R(T): Arrhenius insulating branch, metallic plateau, logistic transition on each branch.
    Returns a dict of parameters with 1-sigma errors (from the covariance of least squares)."""
    from scipy.optimize import curve_fit
    T, R, heat = load_rt()
    out = {}
    # insulating branch (heating, 25-55 C)
    m = heat & (T > 25) & (T < 55)
    Tk = T[m] + 273.15
    A = np.vstack([np.ones_like(Tk), 1 / (KB * Tk)]).T
    p, res, *_ = np.linalg.lstsq(A, np.log(R[m]), rcond=None)
    r = np.log(R[m]) - A @ p
    cov = (r @ r) / (len(r) - 2) * np.linalg.inv(A.T @ A)
    out["lnA"], out["Ea"], out["Ea_err"] = p[0], p[1], np.sqrt(cov[1, 1])
    out["rms_ins"] = r.std()
    # metallic resistance: median above 63 C
    out["RM"] = float(np.median(R[T > 63.0]))
    lnRI = lambda TC: out["lnA"] + out["Ea"] / (KB * (TC + 273.15))
    for lab, msk in (("heat", heat & (T > 50)), ("cool", (~heat) & (T > 50))):
        TT, LL = binned(T[msk], R[msk])
        lnR = LL * np.log(10)
        f = lambda TC, Tc, w: (1 - logistic(TC, Tc, w)) * lnRI(TC) + logistic(TC, Tc, w) * np.log(out["RM"])
        po, pc = curve_fit(f, TT, lnR, p0=(60.0, 0.7))
        out[f"Tc_{lab}"], out[f"w_{lab}"] = po
        out[f"Tc_{lab}_err"], out[f"w_{lab}_err"] = np.sqrt(np.diag(pc))
        out[f"rms_{lab}"] = float(np.std(lnR - f(TT, *po)))
    return out


def R_ins(rt, TC):
    return np.exp(rt["lnA"] + rt["Ea"] / (KB * (np.asarray(TC) + 273.15)))


def alpha_ins(rt, TC):
    """a = -d ln R_I / dT (1/K): sets the thermal-runaway temperature rise 1/a"""
    Tk = np.asarray(TC) + 273.15
    return rt["Ea"] / (KB * Tk ** 2)


def fit_lrs():
    """V = Vh + Ron*I on the measured LRS branch (first loop): returns Vh, Ron with errors"""
    V, I = lrs_branch()
    A = np.vstack([np.ones_like(I), I]).T
    p = np.linalg.lstsq(A, V, rcond=None)[0]
    r = V - A @ p
    cov = (r @ r) / (len(r) - 2) * np.linalg.inv(A.T @ A)
    return dict(Vh=p[0], Vh_err=np.sqrt(cov[0, 0]), Ron=p[1], Ron_err=np.sqrt(cov[1, 1]), rms=r.std(),
                Vmin=V.min(), Vmax=V.max())


def fit_hrs():
    """ln R_HRS(V) = c0 + c1 V + c2 V^2, fitted to the up-sweep HRS points (V_bias > 0.1 V, I < 0.3 mA) of
    all four loops of R5C5 (Task 2).  This is the measured, quasi-static HRS including its self-heating and
    any field effect; it replaces the thermal HRS in the 'measured-HRS' variant."""
    V, R = [], []
    for f in ("task_2_switch_sweep_r5c5.txt", "task_2_switch_sweep_r5c5_3cyc.txt"):
        d = load_iv("task_2_measurement/" + f)
        rising = np.r_[True, np.diff(d[:, 1]) > 0]
        m = rising & (d[:, 5] < 3e-4) & (d[:, 4] > 0.1)
        V.append(d[m, 4]); R.append(d[m, 4] / (d[m, 5] - I0_OFFSET))
    V, R = np.concatenate(V), np.concatenate(R)
    c = np.polyfit(V, np.log(R), 2)
    r = np.log(R) - np.polyval(c, V)
    return dict(c=c, rms=float(r.std()), n=len(V), R_at_set=float(np.exp(np.polyval(c, VSET_MEAS))))


# ------------------------------------------------------------------------------------------------
#  device
# ------------------------------------------------------------------------------------------------
class Device:
    """Parameters of the electro-thermal model. Every field is a scalar or a numpy array (broadcast)."""

    def __init__(self, rt, mode="filament", Rth=RTH_BRIEF, tau_th=1e-6, T0=T0_ROOM,
                 Vh=0.27, Ron=20.0, Vc=None, T_on=None, T_off=None, scale=1.0, Rth_on=None, V_th=None, hrs=None):
        self.rt, self.mode, self.scale = rt, mode, scale
        self.hrs = hrs       # None: thermal Arrhenius HRS; dict from fit_hrs(): measured quasi-static HRS
        self._T_kick = None
        self.V_th = V_th     # optional voltage threshold for the set (filament mode): ON if V >= V_th
        self.Rth, self.tau_th, self.T0 = Rth, tau_th, T0
        self.Rth_on = Rth if Rth_on is None else Rth_on     # thermal resistance in the LRS (filament mode)
        self.Vh, self.Ron, self.Vc = Vh, Ron, Vc
        self.T_on = rt["Tc_heat"] if T_on is None else T_on
        self.T_off = rt["Tc_cool"] if T_off is None else T_off

    # conductance of the insulating path (with the optional field factor), at voltage V and temperature T
    def G_ins(self, V, T):
        if self.hrs is not None:
            Vc = np.clip(np.abs(V), 0.0, VSET_MEAS + 0.1)
            return np.exp(-np.polyval(self.hrs["c"], Vc))
        g = 1.0 / (self.scale * R_ins(self.rt, np.minimum(T, 90.0)))
        if self.Vc is not None:
            g = g * np.exp(np.abs(V) / self.Vc)
        return g

    def x_bounds(self, T):
        rt = self.rt
        a = logistic(T, rt["Tc_heat"], rt["w_heat"])
        b = logistic(T, rt["Tc_cool"], rt["w_cool"])
        return np.minimum(a, b), np.maximum(a, b)

    def linear(self, V, T, s):
        """device current written as I = G*V - J around the present state (exact for each regime)"""
        if self.mode == "thermal":
            lnR = (1 - s) * np.log(self.scale * R_ins(self.rt, np.minimum(T, 90.0))) + s * np.log(self.rt["RM"])
            G = np.exp(-lnR)
            if self.Vc is not None:
                G = G * np.exp(np.abs(V) * (1 - s) / self.Vc)
            return G, np.zeros_like(G)
        G = self.G_ins(V, T)
        on = (s > 0.5) & (V > self.Vh)
        G = G + np.where(on, 1.0 / self.Ron, 0.0)
        J = np.where(on, self.Vh / self.Ron, 0.0)
        return G, J

    def rth(self, s):
        """thermal resistance of the heated volume: Rth in the HRS, Rth_on when the filament is on"""
        if self.mode == "thermal":
            return self.Rth
        return np.where(s > 0.5, self.Rth_on, self.Rth)

    def update_state(self, T, s, V=None):
        if self.mode == "thermal":
            lo, hi = self.x_bounds(T)
            return np.clip(s, lo, hi)
        s = np.where(T >= self.T_on, 1.0, s)
        if self.V_th is not None and V is not None:
            # voltage-triggered set: the switched volume is taken to start at T_on (its heat capacity is tiny:
            # Schmid et al. 2024 find ~fJ set energies), so it is not reset in the same step
            newly = (V >= self.V_th) & (s < 0.5)
            s = np.where(newly, 1.0, s)
            T = np.where(newly, np.maximum(T, self.T_on), T)
            self._T_kick = T
        return np.where(T < self.T_off, 0.0, s)


# ------------------------------------------------------------------------------------------------
#  integrator
# ------------------------------------------------------------------------------------------------
def simulate(dev, V0, RS, C, t_end, dt=None, Cp=0.0, V0_of_t=None, record_every=1, T_stage=None,
             n_rec=None):
    """Integrate the circuit + thermal node.  Scalars or broadcastable arrays for V0, RS, C, and the device
    parameters.  Returns dict with t (1d), V, I (device current), Is (source current), T, s (2d: time x set).
    V0_of_t(t) overrides V0 (slow sweeps).  T_stage overrides dev.T0 (sensor use)."""
    T0 = dev.T0 if T_stage is None else T_stage
    shape = np.broadcast(np.asarray(V0), np.asarray(RS), np.asarray(C), np.asarray(dev.tau_th),
                         np.asarray(dev.Rth), np.asarray(T0), np.asarray(dev.Vh)).shape
    Ctot = np.broadcast_to(np.asarray(C, float) + Cp, shape)
    tau_th = np.broadcast_to(np.asarray(dev.tau_th, float), shape)
    RSb = np.broadcast_to(np.asarray(RS, float), shape)
    if dt is None:
        dt = float(min(np.min(tau_th) / 40.0, np.min(RSb * Ctot) / 300.0))
    n = int(np.ceil(t_end / dt))
    V = np.zeros(shape); T = np.zeros(shape) + T0; s = np.zeros(shape)
    rec = max(1, record_every)
    nrec = n // rec + 1
    out = {k: np.zeros((nrec,) + shape) for k in ("V", "I", "Is", "T", "s")}
    tr = np.zeros(nrec)
    k = 0
    for i in range(n + 1):
        t = i * dt
        v0 = V0_of_t(t) if V0_of_t is not None else V0
        G, J = dev.linear(V, T, s)
        gt = 1.0 / RSb + G
        Vinf = (v0 / RSb + J) / gt
        tau_e = Ctot / gt
        Vn = Vinf + (V - Vinf) * np.exp(-dt / np.maximum(tau_e, 1e-30))
        # device current and heating at the midpoint voltage (second order in dt)
        Vm = 0.5 * (V + Vn)
        G, J = dev.linear(Vm, T, s)
        I = G * Vm - J
        P = Vm * I
        Tinf = T0 + dev.rth(s) * P
        T = Tinf + (T - Tinf) * np.exp(-dt / tau_th)
        s = dev.update_state(T, s, Vn)
        if dev.V_th is not None:
            T = dev._T_kick
        V = Vn
        if i % rec == 0:
            out["V"][k], out["I"][k], out["Is"][k], out["T"][k], out["s"][k] = V, I, (v0 - V) / RSb, T, s
            tr[k] = t
            k += 1
    out = {kk: vv[:k] for kk, vv in out.items()}
    out["t"] = tr[:k]
    out["dt"] = dt
    return out


def periods(t, s, skip=2):
    """oscillation period from the set events (s crossing 0.5 upwards); returns (mean period, std, n, idx).
    t: 1d time, s: 1d state."""
    up = np.where((s[:-1] < 0.5) & (s[1:] >= 0.5))[0]
    if len(up) < skip + 2:
        return np.nan, np.nan, len(up), up
    tt = t[up[skip:]]
    d = np.diff(tt)
    return d.mean(), d.std(), len(d), up


def analytic_period(V0, RS, C, Vset=VSET_MEAS, Vreset=VRESET_MEAS):
    """RS*C*ln((V0-Vreset)/(V0-Vset)): charging time only (no HRS leakage, no discharge, no thermal delay)"""
    V0 = np.asarray(V0, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(V0 > Vset, RS * C * np.log((V0 - Vreset) / (V0 - Vset)), np.nan)


def analytic_window(RS, Vset=VSET_MEAS, Vreset=VRESET_MEAS, Iset=ISET_MEAS, Ireset=IRESET_MEAS):
    """load-line conditions of the lab report: Vset + Iset*RS < V0 < Vreset + Ireset*RS"""
    RS = np.asarray(RS, float)
    return Vset + Iset * RS, Vreset + Ireset * RS


def simulate_adaptive(dev, V0, RS, C, t_end, Cp=0.0, T_stage=None, dV_max=0.01, dT_max=0.25,
                      dt_min=None, dt_max=None, max_steps=400000):
    """Same scheme as simulate(), with a global adaptive step: each step is limited so that no element changes
    its node voltage by more than dV_max (V) or its temperature by more than dT_max (K).  Needed for the
    large capacitors (periods up to ms with a 0.1 us thermal time).  Returns the same dict; t is non-uniform.
    Element arrays share one time axis (the smallest step of all elements is used)."""
    T0 = dev.T0 if T_stage is None else T_stage
    shape = np.broadcast(np.asarray(V0), np.asarray(RS), np.asarray(C), np.asarray(dev.tau_th),
                         np.asarray(dev.Rth), np.asarray(T0), np.asarray(dev.Vh)).shape
    Ctot = np.broadcast_to(np.asarray(C, float) + Cp, shape)
    tau_th = np.broadcast_to(np.asarray(dev.tau_th, float), shape)
    RSb = np.broadcast_to(np.asarray(RS, float), shape)
    V0b = np.broadcast_to(np.asarray(V0, float), shape)
    T0b = np.broadcast_to(np.asarray(T0, float), shape)
    if dt_min is None:
        dt_min = float(np.min(tau_th)) / 400.0
    if dt_max is None:
        dt_max = float(np.min(RSb * Ctot)) / 20.0
    V = np.zeros(shape); T = np.zeros(shape) + T0b; s = np.zeros(shape)
    rec = {k: [] for k in ("V", "I", "Is", "T", "s")}
    tr = []
    t = 0.0
    n = 0
    while t < t_end and n < max_steps:
        G, J = dev.linear(V, T, s)
        gt = 1.0 / RSb + G
        Vinf = (V0b / RSb + J) / gt
        tau_e = Ctot / gt
        I0 = G * V - J
        Tinf0 = T0b + dev.rth(s) * V * I0
        dVdt = np.max(np.abs(Vinf - V) / tau_e)
        # temperature step: dT_max (K), relaxed to 2 % of the overheating when the device is far above T0
        dT_lim = np.maximum(dT_max, 0.02 * np.abs(T - T0b))
        dt_T = np.min(dT_lim * tau_th / np.maximum(np.abs(Tinf0 - T), 1e-30))
        dt = min(dt_max, dV_max / max(dVdt, 1e-30), dt_T)
        dt = max(dt, dt_min)
        Vn = Vinf + (V - Vinf) * np.exp(-dt / tau_e)
        Vm = 0.5 * (V + Vn)
        G, J = dev.linear(Vm, T, s)
        I = G * Vm - J
        Tinf = T0b + dev.rth(s) * Vm * I
        T = Tinf + (T - Tinf) * np.exp(-dt / tau_th)
        s = dev.update_state(T, s, Vn)
        if dev.V_th is not None:
            T = dev._T_kick
        V = Vn
        t += dt
        n += 1
        tr.append(t)
        rec["V"].append(V); rec["I"].append(I); rec["Is"].append((V0b - V) / RSb); rec["T"].append(T); rec["s"].append(s)
    out = {k: np.array(v) for k, v in rec.items()}
    out["t"] = np.array(tr)
    out["steps"] = n
    return out


def osc_metrics(out, j=None, V0=None, skip=2):
    """frequency (from the set events), its period-to-period scatter, and energies per period, for element j
    of a vectorised run.  E_dev: energy dissipated in the device per period; E_src: energy drawn from the
    source per period (needs V0)."""
    t = out["t"]
    g = (lambda k: out[k]) if j is None else (lambda k: out[k][:, j])
    s, V, I, Is = g("s"), g("V"), g("I"), g("Is")
    up = np.where((s[:-1] < 0.5) & (s[1:] >= 0.5))[0]
    dn = np.where((s[:-1] >= 0.5) & (s[1:] < 0.5))[0]
    if len(up) < skip + 3 or len(dn) < skip + 2:
        return dict(osc=False, f=np.nan, f_sd=np.nan, n=len(up), E_src=np.nan, E_dev=np.nan, duty_lrs=np.nan)
    per = np.diff(t[up[skip:]])
    a, b = up[skip], up[-1]
    seg = slice(a, b + 1)
    trap = getattr(np, "trapezoid", None) or np.trapz
    E_dev = trap((V * I)[seg], t[seg]) / len(per)
    E_src = (V0 * trap(Is[seg], t[seg]) / len(per)) if V0 is not None else np.nan
    return dict(osc=True, f=1.0 / per.mean(), f_sd=per.std() / per.mean() ** 2, n=len(per), E_dev=E_dev,
                E_src=E_src, duty_lrs=float(trap((s > 0.5)[seg].astype(float), t[seg]) / (t[b] - t[a])),
                Imax=float(I[seg].max()), Vmax=float(V[seg].max()), Vmin=float(V[seg].min()))
