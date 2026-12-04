# E3: turn the cycle-to-cycle spread of V_set of R5C5 into a switching probability at fixed bias.
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm, t as tdist, chi2
vset = np.array([2.896, 2.797, 2.775, 2.673])   # lab report, appendix table (V)
n = len(vset); mu = vset.mean(); s = vset.std(ddof=1)
print(f"mean={mu:.3f} V, s={s:.3f} V, CV={100*s/mu:.1f} %")
# 95% CI of the mean and of sigma
ci_mu = tdist.ppf(0.975, n-1)*s/np.sqrt(n)
lo = s*np.sqrt((n-1)/chi2.ppf(0.975, n-1)); hi = s*np.sqrt((n-1)/chi2.ppf(0.025, n-1))
print(f"95% CI mean: +-{ci_mu:.3f} V ; 95% CI sigma: {lo:.3f}..{hi:.3f} V")
# relative precision of sigma ~ 1/sqrt(2(n-1)); n needed for 10% / 20%
for r in (0.2, 0.1):
    print(f"n for {int(r*100)}% precision on sigma: {1+1/(2*r*r):.0f}")
# trend: linear fit vs loop index
k = np.arange(n); p = np.polyfit(k, vset, 1); res = vset-np.polyval(p, k)
print(f"slope={p[0]*1000:.0f} mV/loop, residual sd={res.std(ddof=2)*1000:.0f} mV")
V = np.linspace(2.4, 3.2, 400)
fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
ax[0].plot(k+1, vset, "o", color="#B03A2E"); ax[0].plot(k+1, np.polyval(p, k), "--", color="#5F6B76", label=f"trend {p[0]*1000:.0f} mV/loop")
ax[0].axhline(mu, color="#1F4E79", lw=0.8); ax[0].axhspan(mu-s, mu+s, color="#1F4E79", alpha=0.12, label=r"mean $\pm$ s")
ax[0].set_xlabel("loop"); ax[0].set_ylabel(r"$V_\mathrm{set}$ (V)"); ax[0].set_xticks([1,2,3,4]); ax[0].legend(fontsize=7, loc="lower left")
ax[0].set_title("R5C5, four DC loops", fontsize=9)
ax[1].plot(V, norm.cdf(V, mu, s), color="#1F4E79", label=rf"Gaussian, $\sigma$={s*1000:.0f} mV")
ax[1].plot(V, norm.cdf(V, mu, lo), ":", color="#1E7B4B", label=rf"$\sigma$={lo*1000:.0f} mV (95% low)")
ax[1].plot(V, norm.cdf(V, mu, hi), "--", color="#C8741A", label=rf"$\sigma$={hi*1000:.0f} mV (95% high)")
sd=res.std(ddof=2); q=0.047/np.sqrt(12); sr=np.sqrt(max(sd**2-q**2,0))
print(f"quantisation step/sqrt12={q*1000:.0f} mV, detrended random part={sr*1000:.0f} mV")
ax[1].plot(V, norm.cdf(V, mu, sd), "-.", color="#B03A2E", lw=1.2, label=rf"detrended, $\sigma$={sd*1000:.0f} mV")
ax[1].plot(np.sort(vset), (np.arange(1, n+1)-0.5)/n, "o", color="#B03A2E", label="empirical CDF")
ax[1].set_xlabel(r"bias held on device $V$ (V)"); ax[1].set_ylabel(r"$P(\mathrm{set}\mid V)=\Phi((V-\mu)/\sigma)$")
ax[1].legend(fontsize=7, loc="upper left"); ax[1].set_title("switching probability if biased at V", fontsize=9)
for a in ax: a.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/E3/E3_vset_sigmoid.png", dpi=200)
for v in (2.70, 2.75, 2.79, 2.85, 2.90):
    print(f"P(set | {v:.2f} V) = {norm.cdf(v, mu, s):.2f}")
