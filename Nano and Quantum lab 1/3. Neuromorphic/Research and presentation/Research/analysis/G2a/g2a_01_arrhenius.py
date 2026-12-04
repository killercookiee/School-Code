"""
g2a_01_arrhenius.py : Arrhenius analysis of the insulating branch of the R(T) run of device R5C5 (Task 3).

Model:   R(T) = R_inf * exp(Ea / (kB T))      (T in kelvin; "Ea" is the activation energy of the resistance)
Data:    task_3_r5c5_RT.txt, R = V_bias / (I - I0), heating and cooling split at the temperature maximum.
Output:  figures/G2a/G2a_fig1_arrhenius.(pdf|png), results/arrhenius.json
Run:     python g2a_01_arrhenius.py     (from any folder)
"""
import numpy as np
import matplotlib.pyplot as plt

import g2a_common as c
from g2a_common import KB, T0C


def arrhenius_fit(TC, R, lo, hi):
    m = (TC >= lo) & (TC <= hi)
    x, y = 1.0 / (TC[m] + T0C), np.log(R[m])
    a, b, sa, sb, cab, rms, _ = c.linfit(x, y)
    return dict(n=int(m.sum()), lnRinf=a, slope_K=b, s_slope_K=sb, Ea=b * KB, sEa=sb * KB, rms=rms,
                cov_ab=cab, s_lnRinf=sa, lo=lo, hi=hi)


def local_ea(TC, R, half=4.0, step=1.0):
    """activation energy from a straight-line fit of ln R against 1/T in a sliding window of +-half (C)"""
    out = []
    for Tc in np.arange(TC.min() + half, TC.max() - half + 1e-9, step):
        m = np.abs(TC - Tc) <= half
        if m.sum() < 8:
            continue
        a, b, sa, sb, *_ = c.linfit(1.0 / (TC[m] + T0C), np.log(R[m]))
        out.append((Tc, b * KB, sb * KB))
    return np.array(out)


def main():
    rt = c.load_rt()
    T, R, t = rt["T"], rt["R"], rt["t"]
    res = {}
    print("ARRHENIUS FITS (R(T) run of R5C5, 12 Nov)")
    # Fit range: where the local activation energy (panel b) is constant on heating, 28-42 C.  Below 28 C the
    # ramp has only just started; above about 43 C the local slope grows steadily (approach to the transition).
    ranges = {"heating": (28.0, 42.0), "cooling": (31.0, 42.0)}
    masks = {"heating": rt["heat"], "cooling": rt["cool"]}
    for nm in ("heating", "cooling"):
        m = masks[nm]
        lo, hi = ranges[nm]
        f = arrhenius_fit(T[m], R[m], lo, hi)
        # systematic 1: choice of the fit range (all windows of at least 8 C between 26 and 46 C)
        lim = (26.0, 46.0) if nm == "heating" else (30.0, 46.0)
        alt = []
        for a in np.arange(lim[0], lim[1] - 8 + 0.1, 2.0):
            for b in np.arange(a + 8, lim[1] + 0.1, 2.0):
                alt.append(arrhenius_fit(T[m], R[m], a, b)["Ea"])
        alt = np.array(alt)
        # systematic 2: current offset I0 +- 0.05 uA
        Rp = rt["Vb"] / (rt["I"] - (c.I0 + c.SI0))
        Rm = rt["Vb"] / (rt["I"] - (c.I0 - c.SI0))
        dI0 = 0.5 * abs(arrhenius_fit(T[m], Rp[m], lo, hi)["Ea"] - arrhenius_fit(T[m], Rm[m], lo, hi)["Ea"])
        # systematic 3: a constant offset of +-3 C between sensor and device changes Ea by 2 dT / T
        dT = f["Ea"] * 2 * 3.0 / (0.5 * (lo + hi) + T0C)
        f.update(sys_range=float(alt.std()), range_min=float(alt.min()), range_max=float(alt.max()),
                 sys_I0=float(dI0), sys_Toffset=float(dT))
        f["s_tot"] = float(np.sqrt(f["sEa"] ** 2 + f["sys_range"] ** 2 + dI0 ** 2 + dT ** 2))
        f["R25"] = float(np.exp(f["lnRinf"] + f["slope_K"] / (25 + T0C)))
        f["tcr25_pct_per_K"] = float(-f["slope_K"] / (25 + T0C) ** 2 * 100)
        res[nm] = f
        print(f"  {nm}: range {lo:.0f}-{hi:.0f} C, n = {f['n']}: Ea = {f['Ea']*1e3:.1f} +- {f['sEa']*1e3:.1f} (stat)"
              f" +- {f['sys_range']*1e3:.1f} (range; min {alt.min()*1e3:.0f}, max {alt.max()*1e3:.0f})"
              f" +- {dI0*1e3:.1f} (I0) +- {dT*1e3:.1f} (T offset) meV  -> total +- {f['s_tot']*1e3:.0f} meV;"
              f" rms of ln R = {f['rms']*100:.2f} %, R(25 C) from fit = {f['R25']/1e3:.1f} kOhm,"
              f" dlnR/dT at 25 C = {f['tcr25_pct_per_K']:.2f} %/K")
    # heating fit over the range the report quotes (33 -> 55 C) for comparison
    two = np.log(41.8 / 19.9) / (1 / (33 + T0C) - 1 / (55 + T0C)) * KB
    full = arrhenius_fit(T[rt["heat"]], R[rt["heat"]], 28.0, 55.0)
    wide = arrhenius_fit(T[rt["heat"]], R[rt["heat"]], 28.0, 50.0)
    res["heating_28_50"] = wide
    print(f"  heating fit 28-50 C: {wide['Ea']*1e3:.0f} +- {wide['sEa']*1e3:.0f} meV")
    print(f"  two-point value from the report's table (41.8 k at 33 C, 19.9 k at 55 C): Ea = {two*1e3:.0f} meV;"
          f" heating fit 28-55 C: {full['Ea']*1e3:.0f} +- {full['sEa']*1e3:.0f} meV")
    res["two_point_report_meV"] = two * 1e3
    res["heating_28_55"] = full
    loc = {nm: local_ea(T[masks[nm]], R[masks[nm]]) for nm in masks}
    for nm in loc:
        print(f"  local Ea ({nm}, +-4 C window):", ", ".join(f"{a:.0f}C:{b*1e3:.0f}" for a, b, _ in loc[nm][::3]))
    # thermometer: T(R) from the heating fit, and model-free from the binned heating curve
    m = rt["heat"] & (T > 26.5) & (T < 56.0)
    bins = np.arange(26.5, 56.01, 1.0)
    idx = np.digitize(T[m], bins)
    Tb = np.array([T[m][idx == k].mean() for k in np.unique(idx)])
    Rb = np.array([np.exp(np.log(R[m][idx == k]).mean()) for k in np.unique(idx)])
    res["binned_heating"] = dict(T=Tb.tolist(), R=Rb.tolist())
    # the whole heating and cooling branches through the transition (0.5 C bins, median of ln R), for the models
    for nm in ("heating", "cooling"):
        mm = masks[nm] & (T > 26.5)
        bb = np.arange(26.5, T.max() + 0.5, 0.5)
        ii = np.digitize(T[mm], bb)
        Tf = np.array([np.median(T[mm][ii == k]) for k in np.unique(ii)])
        Lf = np.array([np.median(np.log(R[mm][ii == k])) for k in np.unique(ii)])
        o = np.argsort(Tf)
        Lf = np.minimum.accumulate(Lf[o])            # enforce a monotonic curve (noise in the metallic tail)
        res["full_" + nm] = dict(T=Tf[o].tolist(), lnR=Lf.tolist())
    res["start"] = dict(T=float(T[:13].mean()), R=float(R[:13].mean()), sR=float(R[:13].std(ddof=1) / np.sqrt(13)))
    print(f"  start of the run (first 13 points, ramp not yet felt): T = {res['start']['T']:.2f} C,"
          f" R = {res['start']['R']/1e3:.2f} +- {res['start']['sR']/1e3:.2f} kOhm")
    c.dump("arrhenius", res)

    # ---------------- figure 1 ----------------
    from matplotlib.ticker import NullFormatter
    fig, axs = plt.subplots(1, 2, figsize=(c.W, 3.75), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]
    for nm, col, mk in (("heating", c.RED, "o"), ("cooling", c.BLUE, "s")):
        m = masks[nm] & (R > 5e3)
        f = res[nm]
        ax.semilogy(1000 / (T[m] + T0C), R[m] / 1e3, mk, color=col, ms=3.0, mfc="none", mew=0.7, label=nm)
        xx = np.linspace(1000 / (f["hi"] + T0C), 1000 / (f["lo"] + T0C), 50)
        ax.semilogy(xx, np.exp(f["lnRinf"] + f["slope_K"] * xx / 1000) / 1e3, "-", color="k", lw=2.0)
        xe = np.linspace(1000 / (62 + T0C), 1000 / (24 + T0C), 50)
        ax.semilogy(xe, np.exp(f["lnRinf"] + f["slope_K"] * xe / 1000) / 1e3, "--", color=col, lw=1.0)
    ax.plot([], [], "-", color="k", lw=2.0, label="fit")
    ax.text(3.365, 26.5, f"{res['heating']['Ea']*1e3:.0f} $\\pm$ {res['heating']['s_tot']*1e3:.0f} meV", color=c.RED, ha="right")
    ax.text(2.99, 60, f"{res['cooling']['Ea']*1e3:.0f} $\\pm$ {res['cooling']['s_tot']*1e3:.0f} meV", color=c.BLUE, ha="left")
    ax.set_xlabel(r"1000 / $T$  (1/K)")
    ax.set_ylabel(r"$R$  (k$\Omega$)")
    ax.set_xlim(2.98, 3.37); ax.set_xticks([3.0, 3.1, 3.2, 3.3])
    ax.set_ylim(5, 90)
    ax.set_yticks([5, 10, 20, 40, 80]); ax.set_yticklabels(["5", "10", "20", "40", "80"])
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.legend(loc="lower right")
    top = ax.secondary_xaxis("top", functions=(lambda x: 1000 / x - T0C, lambda Tc: 1000 / (Tc + T0C)))
    top.set_xlabel(r"sensor temperature ($^\circ$C)")
    top.set_xticks([30, 40, 50, 60])
    c.tag(ax, "a", y=1.17)

    ax = axs[1]
    for nm, col, mk in (("heating", c.RED, "o"), ("cooling", c.BLUE, "s")):
        L = loc[nm]
        ax.errorbar(L[:, 0], L[:, 1] * 1e3, yerr=L[:, 2] * 1e3, fmt=mk + "-", color=col, ms=3.5, mfc="none", lw=1.0, capsize=2)
    ax.text(44.3, 222, "heating", color=c.RED, ha="left")
    ax.text(45.3, 560, "cooling", color=c.BLUE, ha="right")
    ax.axhline(282.5, color=c.GREY, ls="--", lw=1.3)
    ax.text(26.5, 300, "282 meV (ref.)", color=c.GREY)
    ax.axvspan(28, 42, color=c.RED, alpha=0.07, lw=0)
    ax.text(35, 165, "fit range", color=c.RED, ha="center")
    ax.set_xlabel(r"window centre ($^\circ$C)")
    ax.set_ylabel(r"local $E_a$  (meV)")
    ax.set_ylim(150, 600); ax.set_xlim(26, 56); ax.set_xticks([30, 40, 50])
    c.tag(ax, "b", y=1.17)
    fig.tight_layout(w_pad=1.0)
    c.save(fig, "G2a_fig1_arrhenius")

if __name__ == "__main__":
    main()
