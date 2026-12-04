import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
T0=25.0; Rth=1.3e5; tau=0.12e-6; Cth=tau/Rth; Rs=2170.0; Rmet=60.0
EaK=3388.0; R33=41.8e3
def Gins(T): return 1.0/(R33*np.exp(EaK*(1/(T+273.15)-1/306.15)))
w=0.6
sig=lambda x: 1/(1+np.exp(-x))
def run(Vd, dt):
    T=T0; m=0.0; out=[]
    for v in Vd:
        mh=sig((T-60.7)/w); mc=sig((T-58.1)/w)
        m=min(max(m,mh),mc)
        G=Gins(T)*(1-m)+m/Rmet; R=1/G
        I=v/(Rs+R); Vb=I*R
        T+=dt*(I*Vb-(T-T0)/Rth)/Cth
        out.append((v,Vb,I,T,R))
    return np.array(out)
# (a) quasi-static triangle 0->4->0 V, ramp time >> tau
N=40000; dt=tau/20
Vd=np.concatenate([np.linspace(0,4,N),np.linspace(4,0,N)])
a=run(Vd,dt)
# (b) bipolar sine 4 V amplitude at three frequencies
fig,ax=plt.subplots(1,3,figsize=(11,3.4))
ax[0].plot(a[:,0],a[:,2]*1e3,color="#1F4E79"); ax[0].set_xlabel("drive voltage $V_{drive}$ (V)"); ax[0].set_ylabel("current (mA)")
ax[0].set_title("(a) I vs drive, slow sweep",fontsize=10)
ax[1].plot(a[:,1],a[:,2]*1e3,color="#B03A2E"); ax[1].set_xlabel("device bias $V_{bias}$ (V)"); ax[1].set_title("(b) same sweep, I vs bias",fontsize=10)
# load line at set
cols={"1e5":"#1E7B4B","1e6":"#C8741A","1e7":"#5F6B76"}
for f,lab,c in [(1e5,"100 kHz","#1E7B4B"),(3e6,"3 MHz","#C8741A"),(3e7,"30 MHz","#5F6B76")]:
    per=1/f; dtb=min(tau/20,per/4000); n=int(3*per/dtb); t=np.arange(n)*dtb
    b=run(4.0*np.sin(2*np.pi*f*t),dtb); k=n//3
    ax[2].plot(b[k:,1],b[k:,2]*1e3,color=c,label=lab,lw=1.2)
ax[2].set_xlabel("device bias $V_{bias}$ (V)"); ax[2].set_title("(c) sine drive $\\pm$4 V: frequency",fontsize=10); ax[2].legend(fontsize=8)
for x in ax: x.grid(alpha=.3); x.axhline(0,color="k",lw=.5); x.axvline(0,color="k",lw=.5)
plt.tight_layout(); plt.savefig("/Users/killercookie/neuro_ws/Research/figures/A2/thermal_memristor_sim.png",dpi=200)
i=np.argmax(np.diff(a[:N,2])); print("set at Vdrive",a[i,0],"Vbias",a[i,1],"R",a[i,4],"T",a[i,3])
j=N+np.argmin(np.diff(a[N:,2])); print("reset at Vdrive",a[j,0],"Vbias",a[j,1],"I",a[j,2],"T",a[j,3])
print("LRS bias range", a[N:N+N//2,1].min(), a[N:N+N//2,1].max())
