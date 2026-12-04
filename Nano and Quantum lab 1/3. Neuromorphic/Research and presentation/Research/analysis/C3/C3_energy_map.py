# C3: energy per spike vs firing frequency, values transcribed from Fang et al. 2026 (Nano Research) Table 1
# (only rows that give an energy in joules), plus reference lines from Yi et al. 2018 and our own estimate.
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows = [  # (label, class, f_kHz, E_J)
 ("Au/Ti/VO$_2$/Al$_2$O$_3$", "Mott", 450, 0.34e-12),
 ("W/Mg/MgO/W", "Ion diffusion", 0.045, 4e-9),
 ("Nb/SiO$_x$/Nb", "Ion diffusion", 562, 2.4e-9),
 ("MoS$_2$/Ag", "Ion diffusion", 0.3, 20e-9),
 ("Mo/Ge$_{60}$Se$_{40}$/Mo", "OTS", 1e3, 1e-9),
 ("Ge$_{0.6}$Se$_{0.4}$", "OTS", 60, 358e-12),
 ("W/N:SiTe", "OTS", 350, 0.3e-9),
 ("PCM", "PCM", 20, 5e-12),
 ("PD-SOI MOSFET", "Transistor", 0.8, 45e-12),
 ("SiGe HBT", "Transistor", 245, 1.37e-12),
 ("SOI FinFET", "Transistor", 0.5, 950e-12),
]
cols = {"Mott":"#B03A2E","Ion diffusion":"#1F4E79","OTS":"#C8741A","PCM":"#1E7B4B","Transistor":"#5F6B76"}
fig, ax = plt.subplots(figsize=(7.2,4.6), dpi=200)
for cls in cols:
    pts=[r for r in rows if r[1]==cls]
    ax.scatter([p[2]*1e3 for p in pts],[p[3] for p in pts],s=38,c=cols[cls],label=cls,zorder=3)
    for p in pts: ax.annotate(p[0],(p[2]*1e3,p[3]),fontsize=6.5,xytext=(4,3),textcoords="offset points")
# our estimate: R5C5 in a Pearson-Anson oscillator, C = 1 nF, Rs = 10 kOhm, V0 = 4 V
ax.scatter([6e4],[3.85e-9],marker="*",s=160,c="k",zorder=4,label="our R5C5 estimate (C = 1 nF)")
ax.axhline(0.1e-12,ls="--",c="#888",lw=1); ax.text(3e3,0.13e-12,"0.1 pJ/spike: 'biologically competitive' (Yi 2018)",fontsize=7,color="#555")
ax.axhline(5.6e-15,ls=":",c="#888",lw=1); ax.text(3e3,7e-15,"5.6 fJ/spike: brain estimate (Yi 2018)",fontsize=7,color="#555")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("firing frequency (Hz)"); ax.set_ylabel("energy per spike (J)")
ax.set_xlim(10,1e7); ax.set_ylim(1e-15,1e-7)
ax.grid(True,which="major",lw=0.3,alpha=0.5); ax.legend(fontsize=7,loc="lower left",frameon=False)
fig.tight_layout()
fig.savefig("/Users/killercookie/neuro_ws/Research/figures/C3/C3_energy_vs_frequency.png")
