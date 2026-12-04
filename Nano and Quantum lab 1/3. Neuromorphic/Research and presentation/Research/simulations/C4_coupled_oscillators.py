"""C4: two VO2 relaxation oscillators (piecewise-linear hysteretic switch model, as in Parihar et al.)
with the parameters of device R5C5 (lab report): Vset=2.79 V, Vreset=0.29 V, R_HRS=40 kOhm (52 at 0 V, 31 at Vset),
R_LRS=0.3 kOhm, RS=10 kOhm, C=1 nF, V0=4 V. Coupling: capacitor Cc between the two device nodes (anti-phase expected). Note: resistive coupling between the device nodes in this simple model gave anti-phase locking or, for Rc <= 3 kOhm, quenched one oscillator; in-phase resistive locking (Corti, Delacour) needs their circuit.
Oscillator 2 has RS2=10.5 kOhm (5 % detuning). Output: figure + printed numbers."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, sys
VSET, VRES, RH, RL, V0, C = 2.79, 0.29, 40e3, 300.0, 4.0, 1e-9
RS = np.array([10e3, 10.5e3])
def run(Cc=0.0, Rc=np.inf, T=600e-6, dt=2e-9, v_init=(0.3, 1.8)):
    n = int(T/dt); v = np.array(v_init, float); s = np.array([0, 0])  # 0 = HRS, 1 = LRS
    M = np.array([[C+Cc, -Cc], [-Cc, C+Cc]]); Minv = np.linalg.inv(M)
    out = np.empty((n, 2)); sets = [[], []]
    for k in range(n):
        R = np.where(s == 1, RL, RH)
        i = (V0 - v)/RS - v/R
        ic = (v[::-1] - v)/Rc
        v = v + dt*(Minv @ (i + ic))
        for j in range(2):
            if s[j] == 0 and v[j] >= VSET: s[j] = 1; sets[j].append(k*dt)
            elif s[j] == 1 and v[j] <= VRES: s[j] = 0
        out[k] = v
    return out, [np.array(x) for x in sets]
def phase(sets):
    a, b = sets; res = []
    for t in a[1:-1]:
        per = np.diff(a)[np.searchsorted(a, t)-1] if np.searchsorted(a, t) > 0 else np.nan
        nb = b[b >= t]
        if len(nb) and per == per: res.append((t, ((nb[0]-t)/per*360) % 360))
    return np.array(res)
cases = [("Cc = 20 pF (2 % of C)", dict(Cc=20e-12)), ("Cc = 100 pF (10 %)", dict(Cc=100e-12)), ("Cc = 500 pF (50 %)", dict(Cc=500e-12))]
fig, ax = plt.subplots(2, 1, figsize=(7.2, 6.0))
t = np.arange(int(600e-6/2e-9))*2e-9
cols = ["#5F6B76", "#B03A2E", "#1E7B4B"]
for (lab, kw), c in zip(cases, cols):
    out, sets = run(**kw); ph = phase(sets)
    f1 = 1/np.mean(np.diff(sets[0][-10:])); f2 = 1/np.mean(np.diff(sets[1][-10:]))
    print(f"{lab}: f1 = {f1/1e3:.1f} kHz, f2 = {f2/1e3:.1f} kHz, final phase difference = {ph[-5:,1].mean():.0f} deg")
    ax[1].plot(ph[:, 0]*1e6, ph[:, 1], "o-", ms=2.5, lw=0.8, color=c, label=lab)
    if lab.startswith("Cc = 100"):
        m = (t > 540e-6) & (t < 600e-6)
        ax[0].plot(t[m]*1e6, out[m, 0], color="#1F4E79", lw=1, label="oscillator 1")
        ax[0].plot(t[m]*1e6, out[m, 1], color="#C8741A", lw=1, label="oscillator 2")
ax[0].axhline(VSET, ls=":", c="k", lw=0.7); ax[0].axhline(VRES, ls=":", c="k", lw=0.7)
ax[0].set_xlabel("time (us)"); ax[0].set_ylabel("device voltage (V)"); ax[0].legend(loc="upper right", fontsize=8)
ax[0].set_title("Capacitively coupled pair (Cc = 100 pF): steady state", fontsize=9)
ax[1].set_xlabel("time (us)"); ax[1].set_ylabel("phase of osc. 2 behind osc. 1 (deg)"); ax[1].set_ylim(-5, 365)
ax[1].set_yticks([0, 90, 180, 270, 360]); ax[1].legend(fontsize=8, loc="center right")
import os  # output: first argument, or the chapter's figure (path relative to this script, any working directory)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "C4", "C4_own_coupled_pair_sim.png"), dpi=200)
# single oscillator period estimate
tauH = C*(RS[0]*RH/(RS[0]+RH)); VH = V0*RH/(RS[0]+RH); tauL = C*(RS[0]*RL/(RS[0]+RL)); VL = V0*RL/(RS[0]+RL)
tc = tauH*np.log((VH-VRES)/(VH-VSET)); td = tauL*np.log((VSET-VL)/(VRES-VL))
print(f"analytic: tauH={tauH*1e6:.2f} us, VH={VH:.2f} V, t_charge={tc*1e6:.2f} us; tauL={tauL*1e6:.3f} us, VL={VL:.3f} V, t_dis={td*1e6:.3f} us; f={1/(tc+td)/1e3:.1f} kHz")
E = 0.5*C*(VSET**2-VRES**2); print(f"energy dumped per cycle from C: {E*1e9:.2f} nJ; mean power ~ {E/(tc+td)*1e3:.3f} mW (C only)")
# energy drawn from the supply per cycle (single uncoupled oscillator 1, steady state)
RS = np.array([10e3, 10e3]); out, sets = run(T=300e-6, dt=2e-9)
a, b = sets[0][-3], sets[0][-2]; k0, k1 = int(a/2e-9), int(b/2e-9)
Ein = np.sum(V0*(V0-out[k0:k1, 0])/RS[0])*2e-9
print(f"energy from supply per cycle: {Ein*1e9:.1f} nJ, period {(b-a)*1e6:.2f} us, mean supply power {Ein/(b-a)*1e3:.2f} mW")
