import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D='/Users/killercookie/neuro_lab/neuromorph_phi/task_2_measurement/'
OUT='/Users/killercookie/neuro_ws/Research/figures/W4/W4_own_noise_floor.png'
def load(f): return np.loadtxt(D+f,comments='#',skiprows=3)
def resid(x,y,w=7,deg=2):
    r=np.full(len(y),np.nan); h=w//2
    for i in range(h,len(y)-h):
        p=np.polyfit(x[i-h:i+h+1]-x[i],y[i-h:i+h+1],deg); r[i]=y[i]-np.polyval(p,0)
    return r*np.sqrt(w/(w-deg-1))
d=load('task_2_switch_sweep_r5c5_3cyc.txt'); RS=2170.
fig,ax=plt.subplots(1,2,figsize=(10,4.0))
cols=['#1F4E79','#C8741A','#1E7B4B']; allr=[]; allV=[]
for k,(a,b) in enumerate([(0,145),(351,494),(701,841)]):
    idx=np.arange(a,b+1); V0,V1,Vb=d[idx,2],d[idx,3],d[idx,4]
    r=resid(V0,V1); m=~np.isnan(r)&(Vb>0.15)
    ax[0].semilogy(Vb[m],np.abs(r[m])/V1[m],'.',ms=3,color=cols[k],alpha=.6,label=f'loop {k+2}: |residual|/I')
    allr+=list(r[m]); allV+=list(V1[m])
allr=np.array(allr); floor=np.std(allr)
Vb=np.linspace(0.15,2.75,200)
# V_AI1 vs bias from data (HRS) for the reference curves
idx=np.arange(0,146); x=d[idx,4]; y=d[idx,3]; o=np.argsort(x); V1i=np.interp(Vb,x[o],y[o])
ax[0].semilogy(Vb,floor/V1i,'k-',lw=1.5,label=f'measured floor {floor*1e6:.0f} uV rms / V_RS')
ax[0].semilogy(Vb,(20/65536)/V1i,'k--',lw=1,label='1 LSB (+-10 V range) / V_RS')
ax[0].semilogy(Vb,(4/65536)/V1i,'k:',lw=1,label='1 LSB (+-2 V range) / V_RS')
ax[0].axhspan(4e-5,2e-4,color='#B03A2E',alpha=.15,label='VO2 nanogap HRS, far from Vset [Schmid 2026]')
ax[0].axhspan(2.5e-4,8e-4,color='#B03A2E',alpha=.35,label='precursor near Vset [Schmid 2026]')
ax[0].set_xlabel('device bias V_bias (V)'); ax[0].set_ylabel('relative current scatter  dI/I'); ax[0].set_ylim(1e-5,1e-1)
ax[0].set_title('a) R5C5, loops 2-4: what the myDAQ chain resolves',fontsize=10); ax[0].legend(fontsize=6.5,loc='upper right')
d1=load('task_2_switch_sweep_r5c5.txt'); I1=d1[:,5]; up=np.arange(0,np.where(I1>0.2e-3)[0][0]); up=up[d1[up,4]>0.1]
R=d1[up,4]/d1[up,5]/1e3
ax[1].plot(d1[up,4],R,'o-',ms=3,color='#1F4E79',label='loop 1 (50 mV steps)')
for k,(a,b) in enumerate([(0,145),(351,494),(701,841)]):
    idx=np.arange(a,b+1); m=d[idx,4]>0.15
    ax[1].plot(d[idx,4][m],(d[idx,4]/d[idx,5])[m]/1e3,'-',lw=1,color=cols[k],alpha=.8,label=f'loop {k+2}')
ax[1].set_xlabel('device bias V_bias (V)'); ax[1].set_ylabel('R = V_bias / I  (kOhm)'); ax[1].set_ylim(20,60); ax[1].set_xlim(0,3.0)
ax[1].annotate('loop 1: drops to a second HRS level\n(45 -> 33 kOhm at 1.87 V, t = 6.55 s)',xy=(1.86,38),xytext=(0.15,40.5),arrowprops=dict(arrowstyle='->'),fontsize=8)
ax[1].annotate('returns to the upper\nbranch at 2.56 V\n(t = 8.75 s)',xy=(2.56,39.8),xytext=(2.05,52),arrowprops=dict(arrowstyle='->'),fontsize=8)
ax[1].set_title('b) HRS branch before the set',fontsize=10); ax[1].legend(fontsize=7,loc='lower left')
fig.tight_layout(); fig.savefig(OUT,dpi=170)
print('floor uV',floor*1e6, 'n',len(allr))
for v in [0.3,1.0,2.0,2.6]:
    i=np.argmin(abs(Vb-v)); print(v,'V_AI1 mV',V1i[i]*1e3,'floor rel',floor/V1i[i],'LSB rel',(20/65536)/V1i[i])
