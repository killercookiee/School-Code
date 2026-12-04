"""A3 own figures: (1) Izhikevich 2003 firing patterns vs LIF, (2) VO2 relaxation-oscillator neuron with R5C5 numbers."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import os
# output folder: first argument, or Research/figures/A3 next to this script's folder (any working directory)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "A3")

# ---------- Figure 1: LIF and Izhikevich (2003) neurons, same 1-D step current ----------
def izh(a, b, c, d, I=10.0, T=300.0, dt=0.25):
    n = int(T / dt); v = -65.0; u = b * v; vs = np.empty(n); t = np.arange(n) * dt
    for k in range(n):
        Ik = I if t[k] > 20 else 0.0
        if v >= 30:
            vs[k] = 30.0; v = c; u += d
        else:
            vs[k] = v
        for _ in range(2):  # two half steps as in the 2003 paper code
            v += 0.5 * dt * (0.04 * v * v + 5 * v + 140 - u + Ik)
        u += dt * a * (b * v - u)
    return t, vs

def lif(T=300.0, dt=0.05, tau=10.0, R=1.0, I=20.0, vrest=-65, vth=-50, vreset=-65):
    n = int(T / dt); v = vrest; vs = np.empty(n); t = np.arange(n) * dt
    for k in range(n):
        Ik = I if t[k] > 20 else 0.0
        v += dt / tau * (-(v - vrest) + R * Ik)
        if v >= vth:
            vs[k] = 30.0; v = vreset
        else:
            vs[k] = v
    return t, vs

panels = [("LIF ($\\tau_m$ = 10 ms)", None),
          ("RS: a=0.02, b=0.2, c=-65, d=8", (0.02, 0.2, -65, 8)),
          ("IB: a=0.02, b=0.2, c=-55, d=4", (0.02, 0.2, -55, 4)),
          ("CH: a=0.02, b=0.2, c=-50, d=2", (0.02, 0.2, -50, 2)),
          ("FS: a=0.1, b=0.2, c=-65, d=2", (0.1, 0.2, -65, 2))]
fig, axs = plt.subplots(len(panels), 1, figsize=(6.4, 6.6), sharex=True)
for ax, (lab, p) in zip(axs, panels):
    t, v = lif() if p is None else izh(*p)
    ax.plot(t, v, lw=0.9, color="#1F4E79")
    ax.set_ylim(-85, 40); ax.set_yticks([-70, 0, 30])
    ax.text(0.01, 0.80, lab, transform=ax.transAxes, fontsize=8.5)
    ax.axvline(20, color="#C8741A", lw=0.6, ls=":")
    ax.set_ylabel("v (mV)", fontsize=8)
axs[-1].set_xlabel("time (ms)  [step current switched on at 20 ms, dotted line]")
fig.tight_layout(h_pad=0.2)
fig.savefig(out + "/own_lif_vs_izhikevich.png", dpi=170)

# ---------- Figure 2: VO2 relaxation oscillator built from R5C5 numbers ----------
Vset, Vreset = 2.79, 0.29        # measured, bias across device (V)
RH, RL = 40e3, 0.3e3            # HRS near set (31-52 kOhm) and LRS (0.13-0.45 kOhm), rounded
RS, C, V0 = 10e3, 1e-9, 4.0      # design values of the lab report
dt = 2e-9; Tt = 80e-6
n = int(Tt / dt); V = 0.0; state = 0; Vs = np.empty(n); Is = np.empty(n); Ein = 0.0
for k in range(n):
    R = RH if state == 0 else RL
    iS = (V0 - V) / RS
    dV = (iS - V / R) / C
    V += dV * dt
    if state == 0 and V >= Vset: state = 1
    elif state == 1 and V <= Vreset: state = 0
    Vs[k] = V; Is[k] = V / (RH if state == 0 else RL)
    Ein += V0 * iS * dt
t = np.arange(n) * dt
# period from upward crossings of 1.5 V after the first cycle
up = np.where((Vs[1:] > 1.5) & (Vs[:-1] <= 1.5))[0]
per = np.diff(t[up])[1:].mean()
ncyc = len(up) - 1
tau1 = C * RS * RH / (RS + RH); Vinf1 = V0 * RH / (RS + RH)
tau2 = C * RS * RL / (RS + RL); Vinf2 = V0 * RL / (RS + RL)
t1 = tau1 * np.log((Vinf1 - Vreset) / (Vinf1 - Vset)); t2 = tau2 * np.log((Vset - Vinf2) / (Vreset - Vinf2))
m = (t > t[up[1]]) & (t <= t[up[-1]])
Ecyc = np.trapezoid(V0 * (V0 - Vs[m]) / RS, t[m]) / (len(up) - 2)
print(f"analytic t1={t1*1e6:.2f} us t2={t2*1e6:.3f} us period={(t1+t2)*1e6:.2f} us f={1/(t1+t2)/1e3:.1f} kHz")
print(f"simulated period={per*1e6:.2f} us f={1/per/1e3:.1f} kHz; supply energy per cycle={Ecyc*1e9:.2f} nJ; "
      f"capacitor dump 0.5C(Vset^2-Vreset^2)={0.5*C*(Vset**2-Vreset**2)*1e9:.2f} nJ")
fig, ax = plt.subplots(2, 1, figsize=(6.4, 3.8), sharex=True)
ax[0].plot(t * 1e6, Vs, color="#1F4E79", lw=1)
ax[0].axhline(Vset, color="#B03A2E", ls="--", lw=0.7); ax[0].axhline(Vreset, color="#1E7B4B", ls="--", lw=0.7)
ax[0].text(70, Vset - 0.35, "$V_{set}$ = 2.79 V", fontsize=8); ax[0].text(70, Vreset + 0.12, "$V_{reset}$ = 0.29 V", fontsize=8)
ax[0].set_ylabel("$V_{bias}$ (V)")
ax[1].plot(t * 1e6, Is * 1e3, color="#C8741A", lw=1); ax[1].set_ylabel("I device (mA)")
ax[1].set_xlabel("time ($\\mu$s)")
ax[0].set_title(f"R5C5 model: $R_S$=10 k$\\Omega$, C=1 nF, $V_0$=4 V  ->  f = {1/per/1e3:.0f} kHz", fontsize=9)
fig.tight_layout()
fig.savefig(out + "/own_vo2_oscillator_r5c5.png", dpi=170)
