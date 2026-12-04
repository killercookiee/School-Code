"""Level 1, program 2: which phase relation does each coupling type select?

Two identical oscillators, 10 random initial conditions per coupling value.
Capacitive Cc = 2...100 pF and resistive Rc = 2...200 kOhm between the device nodes.
A run is classified after 0.7 ms (about 40 cycles) from the last 20 cycles:
  in-phase   : circular mean phase within 0.05 cycles of 0 and s.d. < 0.05
  anti-phase : within 0.05 cycles of 0.5 and s.d. < 0.05
  other      : not settled (drifting or other phase), or oscillation stopped.
Runtime: about 45 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import DEV, OI, style, save, RESULTS
from vo2_circuit import simulate, phase_lag, circ_stats

L2 = np.array([[1.0, -1.0], [-1.0, 1.0]])
Ccs = np.array([2, 5, 10, 20, 50, 100]) * 1e-12
Rcs = np.array([2, 5, 10, 20, 50, 200]) * 1e3
NREP = 10
rows = [("C", c) for c in Ccs] + [("R", r) for r in Rcs]
Cc = np.repeat([c if k == "C" else 0.0 for k, c in rows], NREP)
Rc = np.repeat([np.inf if k == "C" else r for k, r in rows], NREP)
B = len(Cc)
out = simulate(L2, Cc, Rc, np.full((B, 2), DEV["V_set"]), t_end=0.7e-3, seed=11)

res = []
for k, (kind, val) in enumerate(rows):
    cnt = {"in": 0, "anti": 0, "other": 0}
    freqs = []
    for b in range(k * NREP, (k + 1) * NREP):
        ph, f1, f2 = phase_lag(*out["events"][b], n_last=20)
        if len(ph) < 10:
            cnt["other"] += 1
            continue
        m, sd = circ_stats(ph)
        freqs.append(f1)
        if sd < 0.05 and min(m, 1 - m) < 0.05:
            cnt["in"] += 1
        elif sd < 0.05 and abs(m - 0.5) < 0.05:
            cnt["anti"] += 1
        else:
            cnt["other"] += 1
    res.append(dict(kind=kind, value=float(val), **cnt, f_kHz_mean=float(np.mean(freqs) / 1e3) if freqs else None))
    print(res[-1])
json.dump(res, open(RESULTS / "l1_coupling_type.json", "w"), indent=1)

style()
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.4), sharey=True)
for ax, kind, xl in ((axs[0], "C", r"$C_c/C$ (%)"), (axs[1], "R", r"$R_c$ (k$\Omega$)")):
    rr = [r for r in res if r["kind"] == kind]
    x = np.array([r["value"] for r in rr]) * (100 / DEV["C"] if kind == "C" else 1e-3)
    ax.plot(x, [r["anti"] / NREP for r in rr], "o-", color=OI[1], label="anti-phase")
    ax.plot(x, [r["in"] / NREP for r in rr], "s--", color=OI[0], label="in-phase")
    ax.plot(x, [r["other"] / NREP for r in rr], "^:", color="0.4", label="not settled")
    ax.set_xscale("log")
    tk = [0.2, 0.5, 1, 2, 5, 10] if kind == "C" else [2, 5, 10, 20, 50, 200]
    ax.set_xticks(tk)
    ax.set_xticklabels([f"{t:g}" for t in tk])
    ax.minorticks_off()
    ax.set_xlabel(xl)
axs[0].set_ylabel("fraction of 10 random starts")
axs[0].text(0.02, 1.02, "capacitive", transform=axs[0].transAxes, fontsize=11)
axs[1].text(0.02, 1.02, "resistive", transform=axs[1].transAxes, fontsize=11)
fig.legend(*axs[1].get_legend_handles_labels(), frameon=False, loc="lower center", ncol=3,
           bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.08, 1, 1))
save(fig, "G3b_coupling_type")
