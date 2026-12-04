"""G1: sensitivity of the 50-ohm transmission method, V_trans/V_in = 2Z0/(2Z0+R), and the relative resistance error."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
Z0 = 50.0
R = np.logspace(1, 6, 400)
ratio = 2 * Z0 / (2 * Z0 + R)
# relative error for a fixed voltage noise dV at fixed V_in: dR/R = dV (R+2Z0)^2 / (2 Z0 V_in R)
# calibrate with the student's SMD test: 5.04 kOhm measured with +-0.06 kOhm (1.2 %)
R0, e0 = 5.04e3, 0.06 / 5.04
k = e0 / ((R0 + 2 * Z0) ** 2 / R0)
err = k * (R + 2 * Z0) ** 2 / R
fig, ax = plt.subplots(figsize=(6.6, 2.9))
ax.loglog(R, ratio, color="#1F4E79", lw=1.5, label=r"$V_\mathrm{trans}/V_\mathrm{in}=2Z_0/(2Z_0+R)$")
ax.loglog(R, err, color="#B03A2E", lw=1.5, ls="--", label=r"relative error $\delta R/R$ (scaled to our SMD test)")
for r, lab in ((60, "R5C5 metallic\n60 Ω"), (5.04e3, "SMD test\n5.0 kΩ"), (22e3, "device 2p2\n22 kΩ"), (51e3, "R5C5 HRS\n51 kΩ")):
    ax.axvline(r, color="grey", lw=0.6, ls=":")
    ax.text(r * 1.1, 1.5e-5, lab.replace("\n", " "), fontsize=6.5, color="#5F6B76", rotation=90, va="bottom")
ax.axvspan(2e4, 1e6, color="#C8741A", alpha=0.08)
ax.text(2.5e5, 8e-3, "beyond Csontos et al.\nresolution (> 20 kΩ)", fontsize=6.5, color="#C8741A", ha="center")
ax.set_xlabel(r"device resistance $R$ ($\Omega$)"); ax.set_ylabel("ratio / relative error")
ax.set_ylim(1e-5, 2); ax.legend(fontsize=7, loc="center left")
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/G1/G1_transmission.png", dpi=200)
for r in (60, 5.04e3, 22e3, 51e3):
    print(f"R={r:8.0f}: ratio {2*Z0/(2*Z0+r):.3e}, rel err {k*(r+2*Z0)**2/r*100:.1f} %")
