"""B3: map the HRS resistance of R5C5 during the I(V) sweep onto the equilibrium R(T) (heating branch)
to get the 'uniform-heating equivalent temperature' T_eq(P); Kalcheim et al. 2020 style collapse test."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, sys
D="/Users/killercookie/neuro_lab/neuromorph_phi/"
rt=np.genfromtxt(D+"task_3_measurement/task_3_r5c5_RT.txt",comments="#",skip_header=3,dtype=None,encoding=None,names=None)
rows=[l.split('\t') for l in open(D+"task_3_measurement/task_3_r5c5_RT.txt") if not l.startswith('#') and not l.startswith('t_s')]
T=np.array([float(r[5]) for r in rows]); R=np.array([float(r[10]) for r in rows]); ph=np.array([r[11].strip() for r in rows])
h=(ph=="heat")&(R>3e3)&(T<58)
Th,Rh=T[h],R[h]; o=np.argsort(Th); Th,Rh=Th[o],Rh[o]
# monotone smoothing: fit Arrhenius ln R = a + b/T on insulating heating branch 25-57 C
p=np.polyfit(1/(Th+273.15),np.log(Rh),1); Ea=p[0]*8.617e-5
print("heating-branch Arrhenius fit: Ea = %.3f eV, R(25C)=%.1f kOhm"%(Ea,np.exp(np.polyval(p,1/298.15))/1e3))
def Teq(Rv): return 1/((np.log(Rv)-p[1])/p[0])-273.15
def first_up(fn):
    iv=[l.split('\t') for l in open(D+"task_2_measurement/"+fn) if not l.startswith('#') and not l.startswith('t_s')]
    V=np.array([float(r[4]) for r in iv]); I=np.array([float(r[5]) for r in iv])
    k=np.argmax(I>2e-4); m=(np.arange(len(V))<k)&(V>0.3)
    return V[m],I[m]
V1,I1=first_up("task_2_switch_sweep_r5c5.txt")
Vh,Ih=first_up("task_2_switch_sweep_r5c5_3cyc.txt"); Rv=Vh/Ih; P=Vh*Ih
for nm,(a,b) in (("first-ever loop",(V1,I1)),("3-cycle run, loop 1",(Vh,Ih))):
    print(nm,": last HRS point V=%.3f I=%.4f mA R=%.1f kOhm P=%.3f mW Teq=%.1f C; min R=%.1f kOhm (Teq %.1f C)"%(a[-1],b[-1]*1e3,a[-1]/b[-1]/1e3,a[-1]*b[-1]*1e3,Teq(a[-1]/b[-1]),(a/b).min()/1e3,Teq((a/b).min())))
for vv in (1.0,2.0,2.5):
    j=np.argmin(abs(Vh-vv)); print("V=%.2f R=%.1f P=%.3f mW Teq=%.1f"%(Vh[j],Rv[j]/1e3,P[j]*1e3,Teq(Rv[j])))
Tset_heat=60.7; Troom=Teq(Rv[0])
fig,ax=plt.subplots(1,2,figsize=(8.4,3.3))
ax[0].semilogy(T[ph=="heat"],R[ph=="heat"]/1e3,'.',ms=2,color='#1F4E79',label='R(T), heating (task 3)')
TT=np.linspace(24,60,100); ax[0].semilogy(TT,np.exp(np.polyval(p,1/(TT+273.15)))/1e3,'-',color='#5F6B76',lw=1,label='Arrhenius fit, $E_a$=%.2f eV'%Ea)
ax[0].axhline(Rv[-1]/1e3,color='#B03A2E',ls='--',lw=1); ax[0].text(25,Rv[-1]/1e3*0.62,'R just before set (task 2)',color='#B03A2E',fontsize=8)
ax[0].axvline(60.7,color='#C8741A',ls=':',lw=1); ax[0].text(61.2,3,'$T_{IMT}$=60.7 C',color='#C8741A',fontsize=8,rotation=90)
ax[0].set_xlabel('stage temperature (C)'); ax[0].set_ylabel('R (k$\\Omega$)'); ax[0].set_ylim(0.03,100); ax[0].legend(fontsize=7,loc='lower left')
ax[1].plot(V1*I1*1e3,Teq(V1/I1),'-',lw=0.8,color='#9AA5B1',label='first-ever loop (jumps)')
ax[1].plot(P*1e3,Teq(Rv),'o',ms=2.5,color='#1F4E79',label='$T_{eq}$ from R(V) and R(T), 3-cycle run')

ax[1].axhline(60.7,color='#C8741A',ls=':',lw=1,label='$T_{IMT}$ (heating)')
ax[1].plot([0,P[-1]*1e3],[Troom,60.7],'--',color='#B03A2E',lw=1,label='uniform heating needed to reach $T_{IMT}$')
ax[1].set_xlabel('dissipated power P = VI (mW)'); ax[1].set_ylabel('equivalent uniform T (C)'); ax[1].legend(fontsize=7,loc='upper left'); ax[1].set_ylim(20,70)
for a,l in zip(ax,'ab'): a.text(-0.16,1.0,l,transform=a.transAxes,fontweight='bold')
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/B3/b3_thermal_test.pdf"); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/B3/b3_thermal_test.png",dpi=150)
