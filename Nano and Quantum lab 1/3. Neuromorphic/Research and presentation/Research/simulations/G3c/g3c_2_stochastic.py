"""
g3c_2_stochastic.py : the VO2 LIF neuron with a random threshold (device as a probabilistic neuron).

ASSUMPTION: in every firing cycle V_set is drawn independently from N(2.79 V, sigma).  The measured
spread of R5C5 (SD 0.09 V of 4 loops, i.e. 3 %) is dominated by a monotonic drift (2.90 -> 2.67 V); it is
NOT shown to be cycle-to-cycle noise.  We therefore show sigma = 1 %, 3 % and 10 % (the last close to the
7-13 % device-to-device coefficient of variation of Yi et al. 2018).  Optional: V_reset also random,
N(0.29, 0.03) V (start point of the next charging phase).
Above 2.80 V the leak is an extrapolation of the fit (vo2dev.i_hrs).

Outputs: ISI histograms and coefficient of variation (CV) versus input current; probability to fire
within a fixed window versus input current (sigmoid).
Run:  python g3c_2_stochastic.py   (any folder; about 10 s)
Writes: figures/G3c/G3c_stochastic.{pdf,png}
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.stats import norm
import matplotlib.pyplot as plt
import vo2dev as m

rng = np.random.default_rng(20261125)
C = 1e-9
VGRID = np.linspace(0.0, 3.4, 6801)


def charge_table(I_in):
    """cumulative charging time T(V) from 0 V (inf where the node cannot get past V)"""
    inet = I_in - m.i_hrs(VGRID)
    stop = np.argmax(inet <= 0) if np.any(inet <= 0) else len(VGRID)
    T = np.full(VGRID.size, np.inf)
    T[:stop] = cumulative_trapezoid(C / inet[:stop], VGRID[:stop], initial=0)
    return T


def sample_isi(I_in, sig_set, n=4000, sig_reset=0.0):
    T = charge_table(I_in)
    vs = rng.normal(m.VSET, sig_set, n)
    vr = rng.normal(m.VRESET, sig_reset, n) if sig_reset > 0 else np.full(n, m.VRESET)
    tc = np.interp(vs, VGRID, T) - np.interp(vr, VGRID, T)
    td = np.array([m.t_discharge(I_in, C, v) for v in vs[:200]])   # weak dependence: use the mean
    isi = tc + td.mean() + m.T_TH
    return isi                                                     # inf = neuron stuck below threshold


rows = []
I_list = np.linspace(0.095e-3, 0.6e-3, 30)
print("CV of the ISI (C = 1 nF), finite ISIs only; 'stuck' = fraction of cycles whose drawn V_set is never reached")
cv = {}
for sig in (0.01, 0.03, 0.10):
    cv[sig] = []
    for I in I_list:
        x = sample_isi(I, sig * m.VSET)
        fin = np.isfinite(x)
        cv[sig].append(np.std(x[fin]) / np.mean(x[fin]))
    cv[sig] = np.array(cv[sig])
for I in (0.12e-3, 0.2e-3, 0.4e-3):
    for sig, sr in ((0.01, 0), (0.03, 0), (0.03, 0.03), (0.10, 0)):
        x = sample_isi(I, sig * m.VSET, sig_reset=sr)
        fin = np.isfinite(x)
        print("  I_in = %.2f mA, sigma(V_set) = %2.0f %%%s: mean ISI %.2f us, CV = %.3f, stuck %.1f %%"
              % (I * 1e3, sig * 100, " + V_reset noise" if sr else "", x[fin].mean() * 1e6,
                 x[fin].std() / x[fin].mean(), 100 * (1 - fin.mean())))

# ---- firing probability within a window T_w, starting from V_reset ----
TW = 20e-6


def v_at(I_in, t):
    sol = solve_ivp(lambda tt, v: [(I_in - m.i_hrs(v[0])) / C], (0, t), [m.VRESET], rtol=1e-8, atol=1e-9)
    return sol.y[0, -1]


Ip = np.linspace(0.05e-3, 0.3e-3, 120)
VT = np.array([v_at(i, TW) for i in Ip])
P = {sig: norm.cdf((VT - m.VSET) / (sig * m.VSET)) for sig in (0.01, 0.03, 0.10)}
for sig in P:
    i50 = np.interp(0.5, P[sig], Ip); i10 = np.interp(0.1, P[sig], Ip); i90 = np.interp(0.9, P[sig], Ip)
    print("P(fire within %.0f us), sigma %2.0f %%: I_50 = %.1f uA, 10-90 %% width = %.1f uA"
          % (TW * 1e6, sig * 100, i50 * 1e6, (i90 - i10) * 1e6))
# Monte-Carlo check of the analytic sigmoid at sigma = 3 %
mc = []
for i in Ip[::12]:
    T = charge_table(i)
    vs = rng.normal(m.VSET, 0.03 * m.VSET, 4000)
    tc = np.interp(vs, VGRID, T) - np.interp(m.VRESET, VGRID, T)
    mc.append(np.mean(tc <= TW))
print("Monte-Carlo check (3 %):", np.round(mc, 3), " analytic:", np.round(P[0.03][::12], 3))

# ---------------- figure ----------------
fig, ax = m.grid_2_1()
for I, col, h in ((0.12e-3, m.C_BLUE, "/"), (0.3e-3, m.C_VERM, None)):
    x = sample_isi(I, 0.03 * m.VSET, n=20000)
    x = x[np.isfinite(x)]
    ax[0].hist(x * 1e6, bins=80, color=col, alpha=0.6, density=True,
               label="%.2f mA, CV %.2f" % (I * 1e3, x.std() / x.mean()))
ax[0].set_xlabel(r"Inter-spike interval ($\mu$s)"); ax[0].set_ylabel(r"Probability density (1/$\mu$s)")
ax[0].set_xlim(0, 60); ax[0].set_ylim(0, 1.45); ax[0].legend(loc="upper right", fontsize=12)
for sig, col, ls in ((0.01, m.C_GREEN, ":"), (0.03, "k", "-"), (0.10, m.C_PURPLE, "--")):
    ax[1].semilogy(I_list * 1e3, cv[sig], ls, color=col, label=r"$\sigma$ = %d %%" % round(sig * 100))
ax[1].set_xlabel(r"Input current $I_\mathrm{in}$ (mA)"); ax[1].set_ylabel("CV of the ISI")
ax[1].set_ylim(0.008, 1.0); ax[1].legend(loc="upper right", fontsize=12)
for sig, col, ls in ((0.01, m.C_GREEN, ":"), (0.03, "k", "-"), (0.10, m.C_PURPLE, "--")):
    ax[2].plot(Ip * 1e3, P[sig], ls, color=col, label=r"$\sigma$ = %d %%" % round(sig * 100))
ax[2].plot(Ip[::12] * 1e3, mc, "o", mfc="none", color=m.C_ORANGE, label="Monte Carlo, 3 %")
ax[2].set_xlabel(r"Input current $I_\mathrm{in}$ (mA)")
ax[2].set_ylabel(r"P(spike within %d $\mu$s)" % round(TW * 1e6))
ax[2].legend(loc="lower right")
for a, l in zip(ax, "abc"):
    m.panel(a, l)
fig.tight_layout(w_pad=1.5)
m.save(fig, "G3c_stochastic")
