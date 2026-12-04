"""
g3c_3_coincidence.py : temporal integration and coincidence detection with the one-switch VO2 LIF neuron.

The node (C = 1 nF parallel to the device, measured leak) sits at rest under a sub-threshold bias current
I_b = 60 uA (rheobase about 92 uA).  Two rectangular current pulses of width w = 1 us and amplitude A
arrive Delta t apart.  The neuron fires when the node reaches V_set = 2.79 V.  We map "fires / does not
fire" over (Delta t, A) and compare the boundary with the linear-leak formula
      Delta t_max = tau * ln( a / (dV - a) ),   a = jump of V per pulse, dV = V_set - V_rest,
with tau = r_diff * C, r_diff = differential resistance of the measured leak at rest.
ASSUMPTIONS: quasi-static threshold (the DC V_set also holds on the us scale of the node voltage), no
threshold noise; leak = fit of the measured HRS branch (vo2dev).
Run:  python g3c_3_coincidence.py   (any folder; about 10 s)
Writes: figures/G3c/G3c_coincidence.{pdf,png}
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
import vo2dev as m

C, IB, W = 1e-9, 60e-6, 1e-6
V_REST = brentq(lambda v: m.i_hrs(v) - IB, 0.01, m.VSET)
RD = 1 / ((m.i_hrs(V_REST + 1e-3) - m.i_hrs(V_REST - 1e-3)) / 2e-3)
TAU = RD * C
print("rest: V_rest = %.3f V under I_b = %.0f uA; r_diff = %.1f kOhm, chord %.1f kOhm -> tau_eff = %.1f us"
      % (V_REST, IB * 1e6, RD / 1e3, V_REST / IB / 1e3, TAU * 1e6))


def run(dts, amps, T=None, dt=10e-9, keep=None):
    """vectorised Euler; dts, amps: 1-D arrays of equal length. returns fired (bool), optional traces"""
    T = (dts.max() + 30e-6) if T is None else T
    n = int(T / dt)
    v = np.full(dts.size, V_REST)
    fired = np.zeros(dts.size, bool)
    t0 = 2e-6
    tr = []
    for k in range(n):
        t = k * dt
        pulse = ((t >= t0) & (t < t0 + W)) | ((t >= t0 + dts) & (t < t0 + dts + W))
        v = v + dt * (IB + amps * pulse - m.i_hrs(v)) / C
        fired |= v >= m.VSET
        v = np.where(fired, m.VSET, v)           # stop integrating after the spike
        if keep is not None:
            tr.append(v.copy())
    return fired, (np.array(tr) if keep is not None else None)


dts = np.linspace(0, 60e-6, 61)
amps = np.linspace(0.10e-3, 0.50e-3, 81)
DT, A = np.meshgrid(dts, amps)
fired, _ = run(DT.ravel(), A.ravel(), T=95e-6)
F = fired.reshape(DT.shape)
# single pulse threshold (Delta t large is equivalent; here Delta t = 0 gives a 2A pulse)
single = run(np.full(amps.size, 1.0), amps, T=40e-6)[0]          # second pulse never arrives
a_single = amps[single].min() if single.any() else np.nan
print("single 1-us pulse fires for A >= %.0f uA (grid step %.0f uA)" % (a_single * 1e6, (amps[1] - amps[0]) * 1e6))
for a in (0.20e-3, 0.22e-3, 0.25e-3, 0.30e-3, 0.35e-3):
    j = np.argmin(abs(amps - a))
    row = F[j]
    dmax = dts[row].max() if row.any() else np.nan
    jump = amps[j] * W / C
    lin = TAU * np.log(jump / (m.VSET - V_REST - jump)) if (m.VSET - V_REST) > jump > (m.VSET - V_REST) / 2 else np.nan
    print("A = %.0f uA: jump %.3f V per pulse; coincidence window (simulated) %.0f us; linear-leak formula %.1f us"
          % (amps[j] * 1e6, jump, dmax * 1e6, lin * 1e6))

# example traces
ex_dt = np.array([4e-6, 25e-6])
_, tr = run(ex_dt, np.full(2, 0.25e-3), T=45e-6, keep=True)
t = np.arange(tr.shape[0]) * 10e-9

fig, ax = plt.subplots(1, 2, figsize=(8.0, 3.9))
for k, (col, ls) in enumerate(((m.C_VERM, "-"), (m.C_BLUE, "--"))):
    ax[0].plot(t * 1e6, tr[:, k], ls, color=col, label=r"$\Delta t$ = %.0f $\mu$s" % (ex_dt[k] * 1e6))
    for tp in (2e-6, 2e-6 + ex_dt[k]):
        ax[0].axvspan(tp * 1e6, (tp + W) * 1e6, color=col, alpha=0.18, lw=0)
ax[0].axhline(m.VSET, color=m.C_GREY, ls=":")
ax[0].text(44, m.VSET + 0.01, r"$V_\mathrm{set}$ (fires)", ha="right", va="bottom", color=m.C_GREY)
ax[0].set_xlabel(r"Time ($\mu$s)"); ax[0].set_ylabel("Node voltage (V)")
ax[0].set_ylim(V_REST - 0.03, m.VSET + 0.09); ax[0].legend(loc="lower right", ncol=2, fontsize=11, handlelength=1.5, columnspacing=0.8)
ax[1].pcolormesh(DT * 1e6, A * 1e3, F, cmap=plt.matplotlib.colors.ListedColormap(["#ffffff", "#9ecae1"]),
                 shading="auto")
ax[1].contour(DT * 1e6, A * 1e3, F.astype(float), levels=[0.5], colors="k", linewidths=1.6)
# linear-leak prediction of the boundary
aa = np.linspace(0.5 * (m.VSET - V_REST) * C / W * 1.001, (m.VSET - V_REST) * C / W * 0.999, 200)
jump = aa * W / C
ax[1].plot(TAU * np.log(jump / (m.VSET - V_REST - jump)) * 1e6, aa * 1e3, "--", color=m.C_VERM,
           label=r"linear leak, $\tau = r_\mathrm{diff}C$")
ax[1].axhline(a_single * 1e3, color=m.C_GREY, ls=":", lw=1.4)
ax[1].text(59, a_single * 1e3 + 0.005, "one pulse suffices", ha="right", va="bottom", color=m.C_GREY)
ax[1].text(10, 0.34, "fires"); ax[1].text(35, 0.13, "silent")
ax[1].set_xlabel(r"Pulse spacing $\Delta t$ ($\mu$s)"); ax[1].set_ylabel("Pulse amplitude $A$ (mA)")
ax[1].set_xlim(0, 60); ax[1].legend(loc="upper right")
for a_, l in zip(ax, "ab"):
    m.panel(a_, l)
fig.tight_layout(w_pad=1.5)
m.save(fig, "G3c_coincidence")
