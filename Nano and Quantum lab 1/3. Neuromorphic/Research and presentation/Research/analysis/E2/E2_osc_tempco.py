"""E2: temperature coefficient of a VO2 relaxation oscillator built from device R5C5 (lab numbers).
Thevenin charging model in the HRS, discharge in the LRS. Terms: A = Vset,Vreset(T); B = R_HRS(T)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, json, sys
V0, RS, C = 4.0, 10e3, 1e-9
T0 = 23.0                      # assumed room temperature (not in the report), degC
Vset0, Vres0 = 2.79, 0.29      # V, R5C5 DC loop
TIMT_h, TIMT_c = 60.7, 58.1    # degC, R(T) of R5C5
RH0 = 40e3                     # effective HRS during charging (52 kOhm cold, 31 kOhm at set)
RL = 0.3e3                     # LRS
alphaR = np.log(41.8/19.9)/22  # 1/K, insulating-branch slope from R(T): 41.8k@33C, 19.9k@55C
def f_osc(Vs, Vr, RH, RLs=RL, V0=V0):
    Vinf = V0*RH/(RH+RS); tau = C*RS*RH/(RS+RH)
    if Vinf <= Vs: return np.nan
    tH = tau*np.log((Vinf-Vr)/(Vinf-Vs))
    VinfL = V0*RLs/(RLs+RS); tauL = C*RS*RLs/(RS+RLs)
    tL = tauL*np.log((Vs-VinfL)/(Vr-VinfL))
    return 1/(tH+tL)
def model(T, Tstar_h, Tstar_c, A=True, B=True, V0=V0):
    Vs = Vset0*(Tstar_h-T)/(Tstar_h-T0) if A else Vset0
    Vr = Vres0*(Tstar_c-T)/(Tstar_c-T0) if A else Vres0
    RH = RH0*np.exp(-alphaR*(T-T0)) if B else RH0
    return f_osc(Vs, Vr, RH, V0=V0)
T = np.linspace(15, 40, 101)
out = {"alphaR_per_K": alphaR, "f0_kHz": model(T0, TIMT_h, TIMT_c)/1e3}
fig, ax = plt.subplots(figsize=(6.2, 3.8))
for (lab, ls, kw) in [("A only: $V_\\mathrm{set},V_\\mathrm{reset}$ fall with $T$", "--", dict(B=False)),
                      ("B only: $R_\\mathrm{HRS}$ falls with $T$", ":", dict(A=False)),
                      ("A + B", "-", dict())]:
    for Ts, col in ([(TIMT_h, "grey")] if lab.startswith("B") else [(TIMT_h, "C0"), (TIMT_h+14, "C3")]):
        f = np.array([model(t, Ts, Ts-2.6, **kw) for t in T])
        ax.plot(T, f/1e3, ls, color=col, label=(lab if lab.startswith("B") else f"{lab}, $T^*$={Ts:.0f} C"))
        i0 = np.argmin(abs(T-T0)); d = np.gradient(f, T)[i0]/f[i0]*100
        out[f"{lab[:6]}_Tstar{Ts:.0f}_pct_per_K"] = d
f5 = np.array([model(t, TIMT_h+14, TIMT_h+11.4, V0=5.0) for t in T]); i0=np.argmin(abs(T-T0))
ax.plot(T, f5/1e3, "-", color="C2", label="A + B, $T^*$=75 C, $V_0$=5 V (larger margin)")
out["AB_Tstar75_V0_5V_pct_per_K"] = np.gradient(f5, T)[i0]/f5[i0]*100; out["f0_5V_kHz"]=f5[i0]/1e3
ax.axvline(T0, color="grey", lw=0.6)
ax.set_xlabel("ambient temperature $T_0$ (C)"); ax.set_ylabel("oscillation frequency (kHz)")
ax.set_title("R5C5 oscillator model: $R_S$=10 k$\\Omega$, $C$=1 nF, $V_0$=4 V", fontsize=9)
ax.legend(fontsize=6.3, loc="upper left"); ax.set_ylim(0, None); fig.tight_layout()
import os  # output: first argument, or the chapter's figure (path relative to this script, any working directory)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "E2", "E2_osc_tempco.png"), dpi=200)
# energy per spike (charge stored swing on C)
out["E_spike_nJ"] = 0.5*C*(Vset0**2-Vres0**2)*1e9
out["Vinf_range_V"] = [V0*r/(r+RS) for r in (31e3, 52e3)]
out["f_range_kHz"] = [f_osc(Vset0, Vres0, r)/1e3 for r in (31e3, 40e3, 52e3)]
print(json.dumps(out, indent=1))
