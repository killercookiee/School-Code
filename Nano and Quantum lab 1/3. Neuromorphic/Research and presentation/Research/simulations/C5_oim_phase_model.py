import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, sys, itertools
g=np.random.default_rng(7); N=14
W=np.triu((g.random((N,N))<0.35).astype(float),1); W=W+W.T
E=[(i,j) for i in range(N) for j in range(i+1,N) if W[i,j]]
def cutval(s): return sum(s[i]!=s[j] for i,j in E)
best=0
for a in itertools.product([0,1],repeat=N-1):
    best=max(best,cutval((0,)+a))
K=1.0; dt=0.01; T=40.0; steps=int(T/dt)
def run(seed,ramp,keep=False):
    r=np.random.default_rng(seed); ph=r.uniform(0,2*np.pi,N); hist=[]
    for k in range(steps):
        t=k*dt; Ks=(min(1.0,t/20.0) if ramp else 1.0)*2.0
        d=ph[:,None]-ph[None,:]
        ph=ph+dt*(K*np.sum(W*np.sin(d),axis=1)-Ks*np.sin(2*ph))+0.3*np.sqrt(dt)*r.normal(size=N)
        if keep: hist.append(ph.copy())
    s=tuple(int(x) for x in (np.cos(ph-ph[0])<0))
    return cutval(s),np.array(hist)
c,h=run(11,True,True); t=np.arange(steps)*dt
A=[run(200+s,False)[0] for s in range(150)]; B=[run(400+s,True)[0] for s in range(150)]
fig,ax=plt.subplots(1,2,figsize=(9.5,3.5),gridspec_kw={'width_ratios':[1.9,1]})
for i in range(N):
    ax[0].plot(t,np.mod(h[:,i]-h[:,0]+np.pi/2,2*np.pi)-np.pi/2,lw=1)
ax[0].axvspan(0,20,color='0.93'); ax[0].text(0.5,1.42*np.pi,'SHIL amplitude ramped 0 -> 2K',fontsize=8)
ax[0].set_ylim(-np.pi/2,1.55*np.pi); ax[0].set_yticks([0,np.pi]); ax[0].set_yticklabels(['0','$\\pi$'])
ax[0].set_xlabel('time (units of 1/K)'); ax[0].set_ylabel('phase rel. to oscillator 1')
ax[0].set_title(f'14 nodes, {len(E)} edges, one annealed run: cut = {c} (max {best})',fontsize=9)
bins=np.arange(min(A+B)-0.5,best+1.5)
ax[1].hist([A,B],bins=bins,label=[f'SHIL on at once: P(max)={np.mean(np.array(A)==best):.0%}',f'SHIL ramped: P(max)={np.mean(np.array(B)==best):.0%}'],color=['#C8741A','#1F4E79'])
ax[1].set_xlabel('cut value'); ax[1].set_ylabel('runs (of 150)'); ax[1].legend(fontsize=7,loc='upper left')
ax[1].xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
import os  # output: first argument, or the chapter's figure (path relative to this script, any working directory)
plt.tight_layout(); plt.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "C5", "own_oim_sim.png"),dpi=200)
print(len(E),best,c,np.mean(np.array(A)==best),np.mean(np.array(B)==best))
