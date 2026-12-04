import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
cV=3.0e6          # J/m3/K  (Schmid 2026: 690 J/kgK * 4340 kg/m3; Qiu 2024: 3.07e6)
r=np.logspace(-8.3,-5,200)   # m
fig,ax=plt.subplots(1,2,figsize=(10,4))
for k,ls in [(1.0,'-'),(3.5,'--')]:
    R=1/(2*np.pi*k*r)
    ax[0].loglog(r*1e9,R*1e-3,'C0'+ls,label=f'hemisphere, k={k} W/mK')
    D=k/cV
    ax[1].loglog(r*1e9,r**2/D*1e9,'C0'+ls,label=f'$r^2/D$, k={k} W/mK')
    R2=1/(4*k*r); ax[0].loglog(r*1e9,R2*1e-3,'C1'+ls,lw=1,label=f'disc 1/(4kr), k={k}')
ax[0].axhline(144,color='C3'); ax[0].text(8,170,'our R5C5: 39 K / 0.27 mW = 144 K/mW',color='C3',fontsize=8)
ax[0].axhline(550,color='C2'); ax[0].text(8,650,'Posa 2023 device: 36 K / 65 uW = 550 K/mW',color='C2',fontsize=8)
ax[0].axvspan(15,25,color='grey',alpha=0.25); ax[0].text(16,1.5e3,'30 nm gap',fontsize=8,rotation=90)
ax[0].set_xlabel('hot-region radius r (nm)'); ax[0].set_ylabel('$R_{th}$ (K/mW)'); ax[0].legend(fontsize=7,loc='lower left'); ax[0].set_title('a  Spreading thermal resistance',fontsize=10,loc='left')
pts=[(25,0.6,'Schmid 2024 reset (30 nm gap)'),(55,2.3,'Pickett 2012 off (110 nm NbO$_2$)'),(50,27,'Bohaichuk 2019 CNT gap'),(300,240,'Qiu/Zhang fit (100x500 nm)'),(1500,70,'Bohaichuk 2023 spike (3.5 um)'),(2500,17,'Bohaichuk 2019 spike (5x4 um)'),(2500,2.4e5,'Bohaichuk 2019 tail'),(1500,4.4e5,'Bohaichuk 2023 tail')]
for x,y,l in pts:
    ax[1].plot(x,y,'ks',ms=4); ax[1].annotate(l,(x,y),fontsize=6.5,xytext=(4,2),textcoords='offset points')
ax[1].axhspan(100,150,color='C3',alpha=0.25); ax[1].text(9,160,'our relaxation $t_{50}$=0.12 us',color='C3',fontsize=8)
ax[1].set_xlabel('size: radius or half-width (nm)'); ax[1].set_ylabel('time (ns)'); ax[1].legend(fontsize=7,loc='lower right'); ax[1].set_title('b  Diffusion time vs reported times',fontsize=10,loc='left')
for a in ax: a.grid(alpha=0.3,which='both',lw=0.3)
plt.tight_layout(); plt.savefig('/Users/killercookie/neuro_ws/Research/figures/B8/b8_scaling.png',dpi=170)
# numbers
k=2.0
for rr in [15e-9,25e-9]:
    print('r',rr,'Rth K/uW',1/(2*np.pi*k*rr)*1e-6)
V=30e-9*100e-9*50e-9; print('box V',V,'Cth fJ/K',cV*V*1e15,'sens 40K fJ',cV*V*40*1e15,'latent fJ',2.6e8*V*1e15)
for k in [1,2,3.5]:
    r1=1/(2*np.pi*k*1.44e5); r2=1/(4*k*1.44e5); D=k/cV
    print('k',k,'r_hemi um',r1*1e6,'tau ns',r1**2/D*1e9,'r_disc um',r2*1e6,'tau ns',r2**2/D*1e9)
