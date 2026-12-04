# Task 4, Au: most of each sweep is at the current limit (+-100 nA), so only the
# unsaturated window is used; a straight line I = G (U - U0) is fitted there.
# Usage: python3 au.py ../okt_22/AU_10_A.00*
import sys
import numpy as np
import matplotlib.pyplot as plt
from sts import read_sts

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.6))
G, U0 = [], []
for f in sys.argv[1:]:
    v, fw, rv = read_sts(f)
    for c in (-fw, -rv):                      # same sign flip as for HOPG (pair 10's controller)
        ax1.plot(v * 1e3, c, color='0.6', lw=0.6)
        m = np.isfinite(c) & (np.abs(c) < 90)  # stay clear of the limit
        p = np.polyfit(v[m], c[m], 1)
        G.append(p[0]); U0.append(-p[1] / p[0])
        ax2.plot(v[m] * 1e3, c[m], '.', ms=2, color='0.6')
G, U0 = np.array(G), np.array(U0)
u = np.linspace(U0.mean() - 0.0016, U0.mean() + 0.0016, 10)
ax2.plot(u * 1e3, G.mean() * (u - U0.mean()), color='C1', lw=1.5,
         label=f'$G$ = {G.mean()/1e3:.1f} $\\mu$S')
for ax in (ax1, ax2):
    ax.set_xlabel('$U$ (mV)', fontsize=12); ax.set_ylabel('$I$ (nA)', fontsize=12); ax.grid(alpha=0.3)
ax2.legend(fontsize=9)
fig.tight_layout()
fig.savefig('au_sts.png', dpi=200)
print(f'{len(G)} sweeps: G = {G.mean()/1e3:.2f} +- {G.std(ddof=1)/1e3/np.sqrt(len(G)):.2f} uS '
      f'(std {G.std(ddof=1)/1e3:.2f}), U0 = {U0.mean()*1e3:.2f} +- {U0.std(ddof=1)*1e3:.2f} mV, '
      f'R = {1e6/G.mean():.1f} kOhm, G/G0 = {G.mean()/1e3/77.48:.2f}')
