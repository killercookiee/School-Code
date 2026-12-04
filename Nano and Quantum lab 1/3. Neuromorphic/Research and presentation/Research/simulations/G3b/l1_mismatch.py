"""Level 1, program 3: does anti-phase locking survive a V_set mismatch or a V_set jitter?

(a) static mismatch: oscillator 2 has V_set*(1+delta), delta = 0...14 %, capacitive coupling
    Cc = 10...200 pF. Started near anti-phase. Locked if, over the last 30 cycles of 1.0 ms,
    |f1-f2|/f < 0.2 % and the phase s.d. < 0.05 cycles.
(b) cycle-to-cycle jitter: V_set of each oscillator redrawn at every set event from a normal
    distribution with 3 % relative s.d. (our measured loop-to-loop spread); phase s.d. reported.
Runtime: about 40 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import DEV, OI, style, save, RESULTS
from vo2_circuit import simulate, phase_lag, circ_stats, period_analytic

L2 = np.array([[1.0, -1.0], [-1.0, 1.0]])
Ccs = np.array([10, 20, 50, 100, 200]) * 1e-12
deltas = np.array([0, 1, 2, 3, 5, 7, 10, 14]) / 100
grid = [(c, d) for c in Ccs for d in deltas]
B = len(grid)
Cc = np.array([g[0] for g in grid])
Vs = np.array([[DEV["V_set"], DEV["V_set"] * (1 + g[1])] for g in grid])
v0 = np.tile([0.4, 1.6], (B, 1))
out = simulate(L2, Cc, np.full(B, np.inf), Vs, t_end=1.0e-3, v_init=v0, seed=5)

T0 = period_analytic(DEV["V_set"])[0]
dff = {float(d): float(1 - T0 / period_analytic(DEV["V_set"] * (1 + d))[0]) for d in deltas}
lock = np.zeros((len(Ccs), len(deltas)), bool)
phase = np.full(lock.shape, np.nan)
for b, (c, d) in enumerate(grid):
    i, j = list(Ccs).index(c), list(deltas).index(d)
    ph, f1, f2 = phase_lag(*out["events"][b], n_last=30)
    if len(ph) < 10:
        continue
    m, sd = circ_stats(ph)
    lock[i, j] = abs(f1 - f2) / f1 < 2e-3 and sd < 0.05
    phase[i, j] = m
print("natural detuning df/f for each delta:", {k: round(v, 3) for k, v in dff.items()})
for i, c in enumerate(Ccs):
    print(f"Cc={c*1e12:5.0f} pF locked:", "".join("X" if x else "." for x in lock[i]),
          " phase:", np.round(phase[i], 2))

# (b) jitter: 8 independent realisations per coupling value, one batch
Ccj = np.array([20, 50, 100, 200]) * 1e-12
NSEED = 8
Ccb = np.repeat(Ccj, NSEED)
oj = simulate(L2, Ccb, np.full(len(Ccb), np.inf), np.full((len(Ccb), 2), DEV["V_set"]),
              t_end=1.2e-3, v_init=np.tile([0.4, 1.6], (len(Ccb), 1)), jitter=0.03, seed=7)
jit = []
for k, c in enumerate(Ccj):
    sds, slips, pers = [], [], []
    for b in range(k * NSEED, (k + 1) * NSEED):
        e1, e2 = oj["events"][b]
        ph, f1, f2 = phase_lag(e1, e2, n_last=40)
        sds.append(circ_stats(ph)[1] * 360)
        # cycle slips: difference of the event counts after the first 10 cycles of oscillator 1
        t0 = e1[10]
        slips.append(abs(int((e1 > t0).sum()) - int((e2 > t0).sum())))
        per = np.diff(e1[5:])
        pers.append(per.std() / per.mean())
    sds = np.array(sds)
    jit.append(dict(Cc_pF=float(c * 1e12), phase_sd_deg_mean=float(sds.mean()), phase_sd_deg_std=float(sds.std(ddof=1)),
                    runs_without_slip=int(sum(x <= 1 for x in slips)), slips=slips, n=NSEED,
                    period_rel_sd=float(np.mean(pers))))
    print("jitter 3%:", jit[-1])
json.dump(dict(Cc_pF=list(Ccs * 1e12), delta=list(deltas), df_over_f=dff, locked=lock.tolist(),
               phase=np.nan_to_num(phase, nan=-1).tolist(), jitter=jit),
          open(RESULTS / "l1_mismatch.json", "w"), indent=1)

style()
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.5), gridspec_kw=dict(width_ratios=[1.3, 1]))
ax = axs[0]
X = np.array([dff[float(d)] for d in deltas]) * 100
for i, c in enumerate(Ccs):
    y = np.full(len(deltas), c / DEV["C"] * 100)
    ax.scatter(X[lock[i]], y[lock[i]], marker="o", s=55, color=OI[2], zorder=3)
    ax.scatter(X[~lock[i]], y[~lock[i]], marker="x", s=55, color=OI[1], zorder=3)
ax.axvline(dff[0.03] * 100, color=OI[0], ls="--", lw=1.2)
ax.text(dff[0.03] * 100 + 1.0, 1.5, r"3 % in $V_\mathrm{set}$", color=OI[0], fontsize=11, va="center",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.set_yscale("log")
ax.set_yticks([1, 2, 5, 10, 20])
ax.set_yticklabels(["1", "2", "5", "10", "20"])
ax.minorticks_off()
ax.set_xlabel(r"natural detuning $\Delta f/f$ (%)")
ax.set_ylabel(r"$C_c/C$ (%)")
ax.scatter([], [], marker="o", color=OI[2], label="locked")
ax.scatter([], [], marker="x", color=OI[1], label="not locked")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=10)
ax = axs[1]
ax.errorbar([j["Cc_pF"] / 10 for j in jit], [j["phase_sd_deg_mean"] for j in jit],
            yerr=[j["phase_sd_deg_std"] for j in jit], fmt="o-", color=OI[0], capsize=3)
for j in jit:
    ax.text(j["Cc_pF"] / 10, j["phase_sd_deg_mean"] + j["phase_sd_deg_std"] + 4,
            f'{j["runs_without_slip"]}/{j["n"]}', ha="center", fontsize=10)
ax.set_xlabel(r"$C_c/C$ (%)")
ax.set_xticks([2, 5, 10, 20])
ax.set_ylim(0, 115)
ax.set_ylabel(r"phase s.d. (deg)")
ax.text(0.02, 1.03, r"3 % jitter; labels: runs without slip", transform=ax.transAxes, fontsize=11)
fig.tight_layout()
save(fig, "G3b_locking_mismatch")
