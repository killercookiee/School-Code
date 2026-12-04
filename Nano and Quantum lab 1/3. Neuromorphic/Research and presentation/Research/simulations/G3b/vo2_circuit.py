"""Level 1: circuit-level model of coupled VO2 relaxation oscillators (idealised switch).

Each oscillator: supply V0 -- series resistor R_S -- node i -- [VO2 device || C] -- ground.
The device is an idealised hysteretic switch:
    latch m_i -> 1 when v_i > V_set,i ;  m_i -> 0 when v_i < V_reset
    state s_i relaxes to m_i with the switching time tau_sw (exact exponential update)
    conductance g_i = s_i / R_LRS + (1 - s_i) / R_HRS        (linear mix of the two conductances)
Node equation (capacitive coupling Cc between coupled nodes, Laplacian L of the coupling graph):
    (C*1 + Cc*L) dv/dt = (V0 - v)/R_S - g v - (1/Rc) L v
Resistive coupling uses Rc (finite) and Cc = 0; capacitive coupling uses Cc > 0 and Rc = inf.
The simulation runs a batch of B independent circuits at once (one per parameter set).
Assumptions are stated in the chapter (Section "Level 1").
"""
import numpy as np
from common import DEV


def simulate(L, Cc, Rc, Vset, t_end, dt=4e-9, jitter=0.0, seed=0, v_init=None, record=False,
             rec_every=10, p=DEV):
    """Integrate a batch of coupled oscillators.

    L      : (N,N) graph Laplacian of the coupling (same for all batch members)
    Cc     : (B,) coupling capacitance per batch member (F), 0 for none
    Rc     : (B,) coupling resistance (Ohm), np.inf for none
    Vset   : (B,N) set voltage of every oscillator (static mismatch goes here)
    jitter : relative s.d. of V_set redrawn at every set event (cycle-to-cycle spread)
    Returns list of set-event times per (b, i) and optionally recorded traces.
    """
    rng = np.random.default_rng(seed)
    Vset = np.array(Vset, float)
    B, N = Vset.shape
    Vset_mean = Vset.copy()
    Cc = np.asarray(Cc, float).reshape(B)
    Rc = np.asarray(Rc, float).reshape(B)
    # constant capacitance matrices -> invert once
    M = p["C"] * np.eye(N)[None] + Cc[:, None, None] * L[None]
    Minv = np.linalg.inv(M)
    Gc = np.where(np.isfinite(Rc), 1.0 / Rc, 0.0)
    if v_init is None:
        v = rng.uniform(p["V_reset"], 0.9 * p["V_set"], size=(B, N))
    else:
        v = np.array(v_init, float).copy()
    m = np.zeros((B, N))
    s = np.zeros((B, N))
    a = 1.0 - np.exp(-dt / p["tau_sw"])
    nsteps = int(round(t_end / dt))
    events = [[[] for _ in range(N)] for _ in range(B)]
    trace_t, trace_v, trace_i = [], [], []
    gH, gL = 1.0 / p["R_HRS"], 1.0 / p["R_LRS"]
    for k in range(nsteps):
        g = s * gL + (1.0 - s) * gH
        I = (p["V0"] - v) / p["R_S"] - g * v - Gc[:, None] * (v @ L.T)
        dv = np.einsum("bij,bj->bi", Minv, I)
        v = v + dt * dv
        # hysteretic latch
        up = (m == 0) & (v > Vset)
        dn = (m == 1) & (v < p["V_reset"])
        if up.any():
            bb, ii = np.nonzero(up)
            t = (k + 1) * dt
            for b, i in zip(bb, ii):
                events[b][i].append(t)
            m[up] = 1.0
            if jitter > 0:
                Vset[up] = Vset_mean[up] * (1.0 + jitter * rng.standard_normal(up.sum()))
        if dn.any():
            m[dn] = 0.0
        s = s + (m - s) * a
        if record and k % rec_every == 0:
            trace_t.append(k * dt)
            trace_v.append(v.copy())
            trace_i.append((g * v).copy())
    out = {"events": [[np.array(e) for e in row] for row in events]}
    if record:
        out["t"] = np.array(trace_t)
        out["v"] = np.array(trace_v)
        out["i_dev"] = np.array(trace_i)
    return out


def period_analytic(Vset, p=DEV, R_HRS=None):
    """Charge (HRS) + discharge (LRS) time of a single oscillator, exponential RC segments."""
    RH = p["R_HRS"] if R_HRS is None else R_HRS
    out = []
    for RD, v_from, v_to in ((RH, p["V_reset"], Vset), (p["R_LRS"], Vset, p["V_reset"])):
        Vth = p["V0"] * RD / (p["R_S"] + RD)
        Rth = p["R_S"] * RD / (p["R_S"] + RD)
        out.append(Rth * p["C"] * np.log((Vth - v_from) / (Vth - v_to)))
    return out[0] + out[1], out[0], out[1]


def phase_lag(ev1, ev2, n_last=30):
    """Phase of oscillator 2 relative to 1 (cycles, in [0,1)) for the last n_last events of 2.

    For each set event of osc 2, phase = (t2 - previous t1) / (local period of osc 1).
    Returns (phases array, f1, f2) where f are the mean frequencies over the same window.
    """
    if len(ev1) < n_last + 2 or len(ev2) < n_last + 2:
        return np.array([]), np.nan, np.nan
    t_lo = max(ev1[-n_last - 1], ev2[-n_last - 1])
    e1 = ev1[ev1 >= t_lo - 2 * np.diff(ev1).mean()]
    e2 = ev2[ev2 >= t_lo]
    ph = []
    for t2 in e2:
        j = np.searchsorted(e1, t2) - 1
        if j < 0 or j + 1 >= len(e1):
            continue
        ph.append((t2 - e1[j]) / (e1[j + 1] - e1[j]))
    f1 = (len(ev1[ev1 >= t_lo]) - 1) / (ev1[-1] - ev1[ev1 >= t_lo][0])
    f2 = (len(e2) - 1) / (e2[-1] - e2[0])
    return np.array(ph) % 1.0, f1, f2


def circ_stats(ph):
    """Circular mean (cycles) and circular s.d. (cycles) of phases given in cycles."""
    z = np.exp(2j * np.pi * ph).mean()
    R = min(abs(z), 1 - 1e-12)
    return (np.angle(z) / (2 * np.pi)) % 1.0, np.sqrt(-2 * np.log(R)) / (2 * np.pi)
