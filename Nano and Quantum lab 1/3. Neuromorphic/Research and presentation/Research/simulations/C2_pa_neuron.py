# C2: Pearson-Anson relaxation oscillator (single-device LIF-like neuron) with the measured R5C5 numbers.
# Two-state device: HRS (R_H) until V > V_set, LRS (R_L) until V < V_reset. Explicit Euler.
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, sys
Vset, Vreset = 2.79, 0.29          # measured, bias across the device
RH, RL = 31e3, 0.3e3                # HRS just before set, LRS (middle of 0.13-0.45 kOhm)
def run(V0=4.0, RS=10e3, C=1e-9, T=200e-6, dt=2e-9):
    n=int(T/dt); V=0.0; s=0; t=np.arange(n)*dt; v=np.empty(n); idev=np.empty(n); Esup=0.0
    for k in range(n):
        R = RL if s else RH
        i_s=(V0-V)/RS; i_d=V/R
        V += (i_s-i_d)*dt/C; Esup += V0*i_s*dt
        if s==0 and V>Vset: s=1
        elif s==1 and V<Vreset: s=0
        v[k]=V; idev[k]=i_d
    up=np.where((idev[1:]>0.5e-3)&(idev[:-1]<=0.5e-3))[0]
    per=np.diff(t[up]).mean() if len(up)>2 else np.nan
    E=Esup/ (len(up)) if len(up)>2 else np.nan
    return t,v,idev,per,E
t,v,i,per,E=run()
print(f"RS=10k C=1nF V0=4V: f={1/per/1e3:.1f} kHz, energy/cycle from supply ~{E*1e9:.1f} nJ")
for C in (1e-9,100e-12,10e-12):
    _,_,_,p,e=run(C=C,T=200e-6*C/1e-9+5e-6,dt=min(2e-9,C/1e-9*2e-9))
    print(f"C={C*1e12:.0f} pF: f={1/p/1e3:.1f} kHz, E={e*1e12:.1f} pJ")
fig,ax=plt.subplots(2,1,figsize=(6.4,3.8),sharex=True)
m=t<120e-6
ax[0].plot(t[m]*1e6,v[m],color="#1F4E79",lw=1.2); ax[0].axhline(Vset,ls="--",c="#B03A2E",lw=.8); ax[0].axhline(Vreset,ls="--",c="#1E7B4B",lw=.8)
ax[0].text(1,Vset+0.08,"$V_{set}$ = 2.79 V",fontsize=8,color="#B03A2E"); ax[0].text(1,Vreset+0.08,"$V_{reset}$ = 0.29 V",fontsize=8,color="#1E7B4B")
ax[0].set_ylim(0,3.3); ax[0].set_ylabel("V across device (V)"); ax[1].plot(t[m]*1e6,i[m]*1e3,color="#C8741A",lw=1.2)
ax[1].set_ylabel("device current (mA)"); ax[1].set_xlabel("time (µs)")
fig.suptitle(f"R5C5 in a Pearson-Anson circuit: RS = 10 kΩ, C = 1 nF, V0 = 4 V  →  f ≈ {1/per/1e3:.0f} kHz",fontsize=9)
import os  # output: first argument, or the chapter's figure (path relative to this script, any working directory)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "C2", "own_pa_neuron.png"),dpi=200)
