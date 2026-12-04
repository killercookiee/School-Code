import numpy as np, sys
D='/Users/killercookie/neuro_lab/neuromorph_phi/task_2_measurement/'
LSB10=20/65536
def load(f): return np.loadtxt(D+f,comments='#',skiprows=3)
def resid(x,y,w=7,deg=2):
    r=np.full(len(y),np.nan); h=w//2
    for i in range(h,len(y)-h):
        xs=x[i-h:i+h+1]; ys=y[i-h:i+h+1]
        p=np.polyfit(xs-x[i],ys,deg); 
        # leave-one-out-free: residual of centre point
        r[i]=y[i]-np.polyval(p,0)
    # correct for fit reduction: factor sqrt(w/(w-deg-1)) approx
    return r*np.sqrt(w/(w-deg-1))
print('LSB(+-10V)=%.1f uV, LSB/sqrt12=%.1f uV'%(LSB10*1e6,LSB10/np.sqrt(12)*1e6))
# low-V linear file
d=load('task_2_dev12_lowV.txt'); V0,V1=d[:,2],d[:,3]
A=np.vstack([V0,np.ones_like(V0)]).T; p=np.linalg.lstsq(A,V1,rcond=None)[0]; r=V1-A@p
print('lowV file: n=%d, AI1 range %.4f..%.4f V, rms resid AI1 = %.1f uV; R_tot=%.1f kOhm'%(len(r),V1.min(),V1.max(),r.std()*1e6, 2.170/p[0]))
# zero-drive points: AI0 near 0
for f in ['task_2_switch_sweep_r5c5.txt','task_2_switch_sweep_r5c5_3cyc.txt','task_2_switch_sweep_r1c1.txt','task_2_switch_sweep_r1c2.txt','task_2_switch_sweep_r1c3.txt','task_2_switch_sweep_r3c2.txt']:
    d=load(f); Vs,V0,V1,Vb,I=d[:,1],d[:,2],d[:,3],d[:,4],d[:,5]
    # up-sweep HRS segments: increasing Vs and I<0.1mA and Vb>0.2V
    dV=np.diff(Vs,prepend=Vs[0]-1)
    up=(dV>0)&(I<0.08e-3)
    seg_starts=np.where(np.diff(np.concatenate([[0],up.astype(int)]))==1)[0]
    seg_ends=np.where(np.diff(np.concatenate([up.astype(int),[0]]))==-1)[0]
    for a,b in zip(seg_starts,seg_ends):
        idx=np.arange(a,b+1)
        if len(idx)<20: continue
        x=V0[idx]; y=V1[idx]
        rr=resid(x,y)
        m=~np.isnan(rr)&(Vb[idx]>0.2)
        rel=rr[m]/y[m]
        # in windows of bias
        def win(lo,hi):
            mm=m&(Vb[idx]>lo)&(Vb[idx]<hi)
            q=rr[mm]; yy=y[mm]
            return (np.std(q)*1e6, np.std(q/yy)*100, len(q), yy.mean()*1e3) if len(q)>4 else None
        print(f, 'seg %d-%d'%(a,b), 'rms resid AI1 %.1f uV, rel %.3f %% (all)'%(np.std(rr[m])*1e6, np.std(rel)*100),
              ' 0.2-0.5V:',win(0.2,0.5),' 1.5-2.5V:',win(1.5,2.5), ' last5 before set rel%%: %s'%np.round(rel[-5:]*100,3))
