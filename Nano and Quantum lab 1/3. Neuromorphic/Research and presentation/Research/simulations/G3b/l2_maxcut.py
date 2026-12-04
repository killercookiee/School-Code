"""Level 2, program (b): Max-Cut on random 3-regular graphs with an oscillator Ising machine.

Model (Wang and Roychowdhury 2019, Eq. 9) with J = -A (antiferromagnetic):
    dphi_i/dtau = sum_j A_ij sin(phi_i - phi_j) - ks(f) sin(2 phi_i) + sigma(f) xi
Schedule, fixed before the runs and the same for every size (f = tau/tau_end, tau_end = 40):
    ks rises linearly from 0 to 1.5 over f in [0, 0.6], then stays at 1.5
    sigma falls linearly from 0.6 to 0 over f in [0, 0.8]
Read-out: s_i = sign(cos phi_i). Reference: exact optimum by enumeration for N <= 20,
best of a simulated-annealing baseline (64 restarts) for N >= 32 ("best found", not proven optimal).
A control run without harmonic injection (ks = 0) is made at N = 16.
Time to solution (99 %): TTS = t_run ln(0.01)/ln(1-p), t_run = tau_end / K cycles.
Runtime: about 50 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import OI, style, save, RESULTS
from phase_model import integrate, random_regular3, cut_value, maxcut_bruteforce, maxcut_sa, wilson

SIZES = [8, 12, 16, 20, 32, 48, 64]
NGRAPH, NRUN, TAU = 8, 100, 40.0
KS = lambda f: 1.5 * min(1.0, f / 0.6)
SIG = lambda f: 0.6 * max(0.0, 1 - f / 0.8)
rng = np.random.default_rng(2024)
# K in rad per oscillation cycle, from the Level 1 circuit (Cc/C = 5 %), see l1_waveforms.json;
# literature anchors: Wang and Roychowdhury quote K ~ 0.02 for their LC oscillators.
try:
    K_CYC = json.load(open(RESULTS / "l1_waveforms.json"))["K_eff_per_cycle_Cc50pF"]
except Exception:
    K_CYC = 0.076
res = dict(K_per_cycle=K_CYC, tau_end=TAU, sizes={})


def oim(A, edges, ks=KS, nrun=NRUN):
    n = A.shape[0]
    phi = integrate(rng.uniform(0, 2 * np.pi, (nrun, n)), -A, TAU, dt=0.05, ks=ks, sigma=SIG, rng=rng)
    s = np.sign(np.cos(phi))
    s[s == 0] = 1
    return cut_value(s, edges)


for n in SIZES:
    ps, ratios, sa_exact = [], [], []
    for g in range(NGRAPH):
        A, edges = random_regular3(n, rng)
        if n <= 20:
            best = maxcut_bruteforce(n, edges)
            if g < 3:  # validate the SA baseline against the exact optimum
                sa_exact.append(maxcut_sa(A, edges, restarts=32, sweeps=600, rng=rng) == best)
        else:
            best = maxcut_sa(A, edges, restarts=64, sweeps=1500, rng=rng)
        cuts = oim(A, edges)
        if cuts.max() > best:        # oscillator beat the SA reference: update it
            best = int(cuts.max())
        ps.append((cuts == best).mean())
        ratios.append(cuts.mean() / best)
    ps = np.array(ps)
    k = int(round(ps.sum() * NRUN))
    entry = dict(p_mean=float(ps.mean()), p_min=float(ps.min()), p_max=float(ps.max()),
                 p_sem=float(ps.std(ddof=1) / np.sqrt(NGRAPH)), pooled_68ci=list(wilson(k, NRUN * NGRAPH)),
                 mean_approx_ratio=float(np.mean(ratios)), reference="exact" if n <= 20 else "SA best found",
                 sa_matches_exact=[bool(x) for x in sa_exact])
    t_run = TAU / K_CYC
    tts = [t_run * np.log(0.01) / np.log(1 - p) if 0 < p < 1 else (t_run if p >= 1 else np.inf) for p in ps]
    entry["tts_cycles_median"] = float(np.median(tts))
    entry["tts_s_100kHz"] = entry["tts_cycles_median"] / 1e5
    entry["tts_s_100MHz"] = entry["tts_cycles_median"] / 1e8
    res["sizes"][n] = entry
    print(n, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in entry.items()})

# control: no harmonic injection at N = 16
pc = []
for g in range(NGRAPH):
    A, edges = random_regular3(16, rng)
    best = maxcut_bruteforce(16, edges)
    pc.append((oim(A, edges, ks=lambda f: 0.0) == best).mean())
res["control_no_SHIL_N16_p_mean"] = float(np.mean(pc))
print("no SHIL, N=16:", np.mean(pc))
res["t_run_cycles"] = TAU / K_CYC
json.dump(res, open(RESULTS / "l2_maxcut.json", "w"), indent=1)

style()
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.4))
N = np.array(SIZES)
p = np.array([res["sizes"][n]["p_mean"] for n in SIZES])
e = np.array([res["sizes"][n]["p_sem"] for n in SIZES])
ex = N <= 20
axs[0].errorbar(N[ex], p[ex], yerr=e[ex], fmt="o-", color=OI[0], capsize=3, label="vs exact optimum")
axs[0].errorbar(N[~ex], p[~ex], yerr=e[~ex], fmt="s--", color=OI[1], capsize=3, label="vs SA best found")
axs[0].plot([16], [res["control_no_SHIL_N16_p_mean"]], "x", color="k", ms=9, label="no 2nd harmonic")
axs[0].set_xlabel("graph size N (nodes)")
axs[0].set_ylabel("success probability per run")
axs[0].set_ylim(0, 1.05)
axs[0].legend(frameon=False, fontsize=10)
tts = np.array([res["sizes"][n]["tts_cycles_median"] for n in SIZES])
axs[1].semilogy(N, tts, "o-", color=OI[2])
axs[1].set_xlabel("graph size N (nodes)")
axs[1].set_ylabel("TTS(99 %) (cycles)")
sec = axs[1].secondary_yaxis("right", functions=(lambda c: c / 1e5 * 1e3, lambda ms: ms / 1e3 * 1e5))
sec.set_ylabel("ms at 100 kHz")
fig.tight_layout()
save(fig, "G3b_maxcut")
