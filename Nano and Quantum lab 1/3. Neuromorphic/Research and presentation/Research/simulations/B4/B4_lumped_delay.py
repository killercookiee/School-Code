"""B4: lumped thermal model of the set delay. dT/dt = P/Cth - (T-T0)/(Rth Cth); switch when T reaches T_sw.
t_d = tau * ln(P / (P - P_th)), P_th = (T_sw - T0)/Rth, tau = Rth*Cth."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
# R5C5 numbers (LAB_CONTEXT)
Pset_dc = 2.79*0.09e-3            # W, DC set power
T0, Tsw = 22.0, 60.7              # C
Rth = (Tsw-T0)/Pset_dc            # K/W
V, R = 9.0, 51e3
P = V**2/R
r = P/Pset_dc
cv = 3.6e6                        # J m^-3 K^-1 (Sood 2021 SM)
print(f"Pset={Pset_dc*1e3:.3f} mW Rth={Rth:.3g} K/W  P_pulse={P*1e3:.2f} mW  P/Pth={r:.2f}")
print(f"t_d/tau = {np.log(r/(r-1)):.3f}")
tau_min = 333e-9/np.log(r/(r-1)); print(f"no switch in 333 ns needs tau > {tau_min*1e6:.2f} us -> Cth>{tau_min/Rth:.2e} J/K, V>{tau_min/Rth/cv*1e18:.1f} um^3")
dTmax = P*Rth; print(f"steady dT at pulse power = {dTmax:.0f} K")
# no visible heating: dT(333ns) < 3 K -> tau > dTmax*333ns/3
tau_nh = dTmax*333e-9/3; print(f"no visible heating (<3K) needs tau > {tau_nh*1e6:.0f} us, V > {tau_nh/Rth/cv*1e18:.0f} um^3")
gap_vol = 30e-9*100e-9*50e-9; print(f"nanogap volume ~ {gap_vol*1e18:.2e} um^3")
for tau in [1e-9,30e-9,100e-9]: print(f"tau={tau*1e9:.0f} ns -> t_d={tau*np.log(r/(r-1))*1e9:.1f} ns, Cth={tau/Rth:.2e}, V={tau/Rth/cv*1e18:.3f} um^3")
# supervisor device 2p2: R~22k; entered 4V/5V -> ~8/10 V across
P1, P2 = 8**2/22e3, 10**2/22e3
print(f"2p2: P(4V)={P1*1e3:.2f} mW P(5V)={P2*1e3:.2f} mW")
tau2 = 30e-9/np.log(P2/(P2-P1)); print(f"if Pth=P(4V): tau = {tau2*1e9:.0f} ns ; Rth={(Tsw-T0)/P1:.3g}; V={tau2/((Tsw-T0)/P1)/cv*1e18:.2f} um^3")
# figure
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.6))
x = np.linspace(1.005, 10, 400)
ax[0].semilogy(x, np.log(x/(x-1)), color="#1F4E79")
ax[0].axvline(r, color="#B03A2E", ls="--"); ax[0].text(r+0.1, 2, f"R5C5 pulse\nP/P$_{{th}}$={r:.1f}\n$t_d$={np.log(r/(r-1)):.2f}$\\tau$", color="#B03A2E", fontsize=8)
ax[0].set_xlabel(r"pulse power / DC threshold power  $P/P_{\rm th}$"); ax[0].set_ylabel(r"delay $t_d/\tau_{\rm th}$")
ax[0].set_title("(a) lumped thermal delay law", fontsize=9)
t = np.logspace(-10, -5, 400)
for tau, c in [(1e-9,"#1E7B4B"),(30e-9,"#1F4E79"),(1e-6,"#C8741A"),(30e-6,"#5F6B76")]:
    ax[1].semilogx(t*1e9, dTmax*(1-np.exp(-t/tau)), color=c, label=fr"$\tau$={tau*1e9:g} ns")
ax[1].axhline(Tsw-T0, color="k", lw=0.8, ls=":"); ax[1].text(0.12, Tsw-T0+5, r"$T_{\rm IMT}-T_0$", fontsize=8)
ax[1].axvline(333, color="#B03A2E", ls="--"); ax[1].text(300, 205, "end of\n333 ns pulse", color="#B03A2E", fontsize=8, ha="right")
ax[1].set_xlabel("time after pulse start (ns)"); ax[1].set_ylabel(r"$\Delta T$ of hot spot (K)")
ax[1].set_title(f"(b) R5C5 at {P*1e3:.1f} mW, $R_{{th}}$={Rth/1e3:.0f} K/mW", fontsize=9); ax[1].legend(fontsize=7, loc="upper left")
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/B4/B4_lumped_delay.png", dpi=200)
