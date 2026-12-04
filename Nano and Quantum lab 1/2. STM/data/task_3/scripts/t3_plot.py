# Task 3: observed height step vs z_limit, compared with z_limit / 2^16.
import numpy as np
import matplotlib.pyplot as plt

zlim = np.array([2.064, 1.551, 1.036])            # um (028, 029, 030), from file headers
dz_obs = np.array([0.536/17, 0.425/18, 0.428/27]) * 1e3   # pm, histogram spacing
rms = np.array([196.1, 187.9, 191.7])             # pm, Statistical Quantities

x = np.linspace(0, 2.5, 100)
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.plot(x, x * 1e6 / 2**16, color='C0', label=r'$z_{\mathrm{limit}}/2^{16}$')
ax.plot(zlim, dz_obs, 'o', color='C1', label=r'$\Delta z_{\mathrm{obs}}$ (histogram)')
ax.set_xlabel(r'$z_{\mathrm{limit}}$ ($\mu$m)', fontsize=12)
ax.set_ylabel(r'$\Delta z$ (pm)', fontsize=12)
ax.set_xlim(0, 2.5); ax.set_ylim(0, 40)
ax.grid(alpha=0.3); ax.legend(fontsize=10)
fig.tight_layout()
fig.savefig('t3_plot.png', dpi=200)
