import sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
h=6.62607015e-34; kB=1.380649e-23
rows=[]
E_vo2=0.5*1e-9*(2.79**2-0.29**2); rows.append(("VO$_2$ oscillator, one cycle\n(1 nF, $V_{set}$=2.79 V, $V_{reset}$=0.29 V, 300 K)",E_vo2/(kB*300)))
rows.append(("one 100 kHz quantum $hf$ at 300 K\n(our oscillator, if it were quantum)",h*1e5/(kB*300)))
rows.append(("one 6 GHz microwave photon at 300 K",h*6e9/(kB*300)))
rows.append(("one 6 GHz microwave photon at 10 mK",h*6e9/(kB*0.01)))
rows.append(("Kerr-cat state, $\\bar n$=2.6 photons at 6 GHz\n(Grimm 2020); 10 mK as in Reglade 2024",2.6*h*6e9/(kB*0.01)))
for r in rows: print(r[0].replace("\n"," "), "%.3g"%r[1])
fig,ax=plt.subplots(figsize=(7.2,3.6))
lab=[r[0] for r in rows][::-1]; val=[r[1] for r in rows][::-1]
cols=["#1E7B4B" if v>1 else "#B03A2E" for v in val]
ax.barh(range(len(val)),val,color=cols,height=0.6)
ax.set_xscale("log"); ax.axvline(1,color="k",lw=1,ls="--")
ax.set_yticks(range(len(val))); ax.set_yticklabels(lab,fontsize=8)
for i,v in enumerate(val): ax.text(v*1.6 if v>1 else v*1.6,i,"%.2g"%v,va="center",fontsize=8)
ax.set_xlim(1e-9,1e14); ax.set_xlabel("energy / $k_BT$")
ax.text(1.5,4.45,"$E=k_BT$",fontsize=8)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=200)
