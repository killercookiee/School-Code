# E1: piecewise-linear estimate of a Pearson-Anson VO2 relaxation oscillator with the R5C5 numbers
# (LAB_CONTEXT.md): V_set 2.79 V, V_reset 0.29 V, R_HRS ~ 40 kOhm (31-52), R_LRS ~ 0.2 kOhm (0.13-0.45),
# R_S = 10 kOhm, C = 1 nF (capacitor parallel to the device), V0 = 4 V.
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
V0, RS, C, Vset, Vres = 4.0, 10e3, 1e-9, 2.79, 0.29
def run(Rh, Rl, T=120e-6, dt=2e-9):
    t = np.arange(0, T, dt); v = np.zeros_like(t); i_dev = np.zeros_like(t); state = 0; vc = 0.0
    for k in range(1, len(t)):
        Rd = Rh if state == 0 else Rl
        dv = ((V0 - vc)/RS - vc/Rd)/C*dt; vc += dv
        if state == 0 and vc >= Vset: state = 1
        elif state == 1 and vc <= Vres: state = 0
        v[k] = vc; i_dev[k] = vc/(Rh if state == 0 else Rl)
    return t, v, i_dev
res = {}
for Rh, Rl in [(40e3, 0.2e3), (31e3, 0.13e3), (52e3, 0.45e3)]:
    Rth = RS*Rh/(RS+Rh); Vth = V0*Rh/(RS+Rh)
    t_up = Rth*C*np.log((Vth-Vres)/(Vth-Vset))
    Rthl = RS*Rl/(RS+Rl); Vthl = V0*Rl/(RS+Rl)
    t_dn = Rthl*C*np.log((Vset-Vthl)/(Vres-Vthl))
    f = 1/(t_up+t_dn); E_cap = 0.5*C*(Vset**2-Vres**2)
    # average supply power: simulate
    t, v, idev = run(Rh, Rl)
    m = t > 40e-6; P_supply = np.mean(V0*(V0-v[m])/RS)
    res[(Rh,Rl)] = (t_up, t_dn, f, E_cap, P_supply)
    print(f"R_HRS={Rh/1e3:.0f}k R_LRS={Rl/1e3:.2f}k: Vth={Vth:.2f} V, t_up={t_up*1e6:.2f} us, t_dn={t_dn*1e9:.0f} ns, f={f/1e3:.1f} kHz, "
          f"E_C per cycle={E_cap*1e9:.2f} nJ, P_supply={P_supply*1e3:.2f} mW, E_supply/cycle={P_supply/f*1e9:.1f} nJ")
t, v, idev = run(40e3, 0.2e3)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
ax[0].plot(t*1e6, v, color="#1F4E79"); ax[0].axhline(Vset, ls="--", color="#B03A2E", lw=0.8); ax[0].axhline(Vres, ls="--", color="#1E7B4B", lw=0.8)
ax[0].text(84, Vset-0.25, r"$V_{set}$ = 2.79 V", fontsize=8, color="#B03A2E", ha="center", bbox=dict(fc="white", ec="none", pad=1)); ax[0].text(84, Vres+0.12, r"$V_{reset}$ = 0.29 V", fontsize=8, color="#1E7B4B", ha="center", bbox=dict(fc="white", ec="none", pad=1))
ax[0].set_xlabel(r"time ($\mu$s)"); ax[0].set_ylabel("device voltage (V)"); ax[0].set_xlim(0, 100); ax[0].set_title("R5C5 numbers, $R_S$=10 k$\\Omega$, C=1 nF, $V_0$=4 V", fontsize=9)
names = ["Dutta 2019\nCPG (ext. C)", "Maher 2024\nIsing (low T)", "our R5C5\nestimate", "Yang 2024\ngesture", "Delacour 2024\nclaimed break-even"]
fr = [12, 2e3, res[(40e3,0.2e3)][2], 2.6e6, 100e6]
cols = ["#5F6B76", "#5F6B76", "#C8741A", "#5F6B76", "#B03A2E"]
ax[1].barh(range(len(fr)), fr, color=cols); ax[1].set_xscale("log"); ax[1].set_yticks(range(len(fr))); ax[1].set_yticklabels(names, fontsize=7.5)
ax[1].set_xlabel("oscillation frequency (Hz)"); ax[1].set_title("where the estimate sits", fontsize=9); ax[1].invert_yaxis()
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/E1/E1_own_oscillator_estimate.png", dpi=200)
