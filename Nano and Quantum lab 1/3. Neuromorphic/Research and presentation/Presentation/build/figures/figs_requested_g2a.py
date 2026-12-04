"""Requested slide figures resting on chapter G2a (DC data re-analysed: is the set thermal?).

    /Users/killercookie/neuro_venv/bin/python figs_requested_g2a.py      (builds the three figures, merges ASSETS.json)

Every number is recomputed here from the raw data (read only, through data.py) with the method of
Research/analysis/G2a/ as corrected by the checker (Research/notes/G2a_check.md); the asserts at the end of
compute() compare with the chapter's results/*.json so that a drift is noticed.
"""
import json
import os

import numpy as np

import data as D
from style import (INK, SLATE, LINE, HOT, COLD, GREEN, subplots, save, grid, plt, update_assets, PRES)

SCRIPT = "Presentation/build/figures/figs_requested_g2a.py"
ENTRIES = []
T0C = 273.15
G2A_RES = os.path.normpath(os.path.join(PRES, "..", "Research", "analysis", "G2a", "results"))
VC_PUBLISHED = 9.0      # V: Posa et al. 2023, Fig. 3b, 7.9-9.6 V at 30-50 C (reading corrected by the G2a checker)
# [finishing pass] _settled.md row 8: the mean temperature at the set is 16 to 23 K below T_IMT "in any reading"
# (44 C with the R(T) curve of 12 Nov unscaled, down to 38 C with the other calibrations; G3a check). The +-1 K that
# the figure used to print is only the scatter of the four loops.
DEFICIT_MAX = 23        # K
CHECK = "Research/notes/G2a_check.md"


def entry(file, size, shows, quantities, numbers, source, verified):
    ENTRIES.append(dict(file=file, kind="data", size=size, shows=shows, quantities=quantities,
                        numbers=numbers, source=source, script=SCRIPT, verified=verified))


def linfit(x, y):
    """y = a + b x; returns a, b, sa, sb, rms (errors scaled with the residual scatter)"""
    A = np.vstack([np.ones_like(x), x]).T
    p, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ p
    cov = (r @ r) / (len(x) - 2) * np.linalg.inv(A.T @ A)
    return p[0], p[1], np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1]), np.sqrt(np.mean(r ** 2))


# ===================================================================== data (method of g2a_common / g2a_02 / g2a_03)
def g2a_loops():
    """the four loops of R5C5 split as in the chapter: dict(d raw rows, i_set last HRS point, i_res last LRS point)"""
    out = []
    d = D.load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    j = D.find_jumps(d, 2e-4)
    out.append(dict(name="first loop", d=d, i_set=j[0], i_res=j[1]))
    d3 = D.load_iv("task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt")
    zero = np.where(d3[:, 1] == 0)[0]
    bounds = sorted(set([zero[0]] + [z for z in zero[1:] if z - 1 not in zero] + [len(d3)]))
    for n, (a, b) in enumerate([(a, b) for a, b in zip(bounds[:-1], bounds[1:]) if b - a > 50]):
        c = d3[a:b + 1] if b < len(d3) else d3[a:b]
        j = D.find_jumps(c, 1.5e-4)
        s, r = j[0], j[-1]
        if c[r, 4] < 0.1:                       # point averaged across the reset (cycle 2): last full LRS point
            r -= 1
        out.append(dict(name=f"cycle {n + 1}", d=c, i_set=s, i_res=r))
    return out


def thermometer():
    """T(R) from the heating branch of R(T): 1 K bins (26.5-56 C, mean T, mean ln R), interpolation of ln R;
    colder than the first bin: Arrhenius law of the heating branch (28-42 C), joined to the first bin"""
    r = D.rt()
    T, R, heat = r["T"], r["R"], r["heat"]
    m = heat & (T > 26.5) & (T < 56.0)
    idx = np.digitize(T[m], np.arange(26.5, 56.01, 1.0))
    Tb = np.array([T[m][idx == k].mean() for k in np.unique(idx)])
    Lb = np.array([np.log(R[m][idx == k]).mean() for k in np.unique(idx)])
    ma = heat & (T >= 28.0) & (T <= 42.0)
    lnRinf, slope, *_ = linfit(1 / (T[ma] + T0C), np.log(R[ma]))
    o = np.argsort(Lb)
    Ls, Ts = Lb[o], Tb[o]

    def T_arr(Rv):
        return slope / (np.log(Rv) - lnRinf) - T0C

    def T_of_R(Rv):
        Rv = np.asarray(Rv, float)
        out = np.interp(np.log(Rv), Ls, Ts)
        cold = np.log(Rv) > Ls[-1]
        return np.where(cold, T_arr(Rv) + (Ts[-1] - T_arr(np.exp(Ls[-1]))), out)
    return T_of_R, T_arr, r


def compute():
    T_of_R, T_arr, r = thermometer()
    T_heat, T_cool = round(r["heating"]["Tmid"], 1), round(r["cooling"]["Tmid"], 1)   # 60.7 / 58.1 C as in the report
    loops = g2a_loops()
    out = dict(T_heat=T_heat, T_cool=T_cool, loops=[])
    # ---------------------------------------------------------------- HRS: T_eff against P
    for n, L in enumerate(loops):
        d = L["d"]
        k = np.where(np.arange(len(d)) <= L["i_set"])[0]
        V, I = d[k, 4], d[k, 5] - D.I0
        m = V > 0.30
        k, V, I = k[m], V[m], I[m]
        ok = np.ones(len(V), bool)
        if n == 0:                               # transient low-resistance step of the first loop: drive 2.00-2.65 V
            step = np.where((d[:, 1] >= 2.00 - 1e-9) & (d[:, 1] <= 2.65 + 1e-9) & (np.arange(len(d)) <= L["i_set"]))[0]
            ok = ~np.isin(k, step)
            # the chapter excludes rows 40-53 by index; same rows?
            L["step_rows_same"] = bool(set(k[~ok]) == set(range(40, 54)) & set(k))
        R, P = V / I, V * I
        Te = T_of_R(R)
        # low-bias resistance R0: median for 0.10 < V < 0.50 V (offset corrected)
        kk = np.arange(len(d)) <= L["i_set"]
        Vl, Il = d[kk, 4], d[kk, 5] - D.I0
        w = (Vl > 0.10) & (Vl < 0.5)
        R0, V0 = float(np.median(Vl[w] / Il[w])), float(Vl[w].mean())
        mfit = ok & (P > 5e-6) & (P < 0.8 * P[-1])
        a, b, sa, sb, rms = linfit(P[mfit], Te[mfit])
        # Arrhenius map instead of interpolation (same fit range), and the full range: systematic terms
        aA, bA, *_ = linfit(P[mfit], T_arr(R[mfit]))
        mf = ok & (P > 5e-6)
        af, bf, *_ = linfit(P[mf], Te[mf])
        out["loops"].append(dict(name=L["name"], V=V, I=I, R=R, P=P, Te=Te, ok=ok, R0=R0, V0=V0, T_amb=a, Rth=b,
                                 Rth_arr=bA, Rth_full=bf, Pset=P[-1], Teff_set=Te[-1], Vset=V[-1],
                                 step_same=L.get("step_rows_same")))
    lp = out["loops"]
    rth = np.array([o["Rth"] for o in lp]); tam = np.array([o["T_amb"] for o in lp])
    tes = np.array([o["Teff_set"] for o in lp]); pset = np.array([o["Pset"] for o in lp])
    cal = np.mean(np.abs(np.array([o["Rth_arr"] for o in lp]) - rth))
    rng = np.mean(np.abs(np.array([o["Rth_full"] for o in lp]) - rth))
    out.update(Rth=rth.mean(), Rth_loops=rth.std(ddof=1), Rth_cal=cal, Rth_range=rng,
               Rth_tot=np.sqrt(rth.std(ddof=1) ** 2 + cal ** 2 + rng ** 2 + (0.05 * rth.mean()) ** 2),
               T_amb=tam.mean(), sT_amb=tam.std(ddof=1), Teff_set=tes.mean(), sTeff_set=tes.std(ddof=1),
               Pset=pset.mean(), sPset=pset.std(ddof=1))
    out["theta_max"] = (T_heat - out["T_amb"]) / out["Pset"]
    out["s_theta_max"] = out["theta_max"] * out["sPset"] / out["Pset"]
    out["ratio"] = (T_heat - out["T_amb"]) / (out["Teff_set"] - out["T_amb"])
    out["deficit"] = T_heat - out["Teff_set"]
    out["s_deficit"] = np.hypot(1.0, out["sTeff_set"])        # T_IMT +- 1 C (report) and loop s.d. of T_eff
    # ---------------------------------------------------------------- scaling of y = -ln(R/R0), cycles 1-3
    P = np.concatenate([o["P"][o["ok"]] for o in lp[1:]])
    V = np.concatenate([o["V"][o["ok"]] for o in lp[1:]])
    y = np.concatenate([-np.log(o["R"][o["ok"]] / o["R0"]) for o in lp[1:]])
    V0 = np.concatenate([np.full(o["ok"].sum(), o["V0"]) for o in lp[1:]])
    m8 = P < 0.8 * pset[1:].mean()
    sc = {}
    for lab, x in (("P", P), ("V", V)):
        kx = np.sum(x[m8] * y[m8]) / np.sum(x[m8] ** 2)
        res = y[m8] - kx * x[m8]
        sc[lab] = dict(k=kx, rms=np.sqrt(np.mean(res ** 2)), maxdev=np.abs(res).max())
    out.update(scP=P, scV=V, scy=y, scV0=V0, sc=sc, n_scaling=int(m8.sum()), P8=0.8 * pset[1:].mean())
    # fit-free check at 1.0 V (chapter, g2a_05): drop of R below R0, heating prediction, 9 V field term on top
    drops, pred = [], []
    nn = np.concatenate([np.full(o["ok"].sum(), i) for i, o in enumerate(lp[1:])])
    for i in range(3):
        mm = (nn == i) & (np.abs(V - 1.0) < 0.06)
        drops.append(1 - np.exp(-y[mm].mean())); pred.append(1 - np.exp(-sc["P"]["k"] * P[mm].mean()))
    out.update(drop1V=np.mean(drops), sdrop1V=np.std(drops, ddof=1), heat1V=np.mean(pred), V0mean=V0.mean())
    out["field_extra_1V"] = 1 - np.exp(-(1.0 - V0.mean()) / VC_PUBLISHED)
    # ---------------------------------------------------------------- LRS
    Vl, Il, rows = [], [], []
    for L in loops:
        d = L["d"]
        k = np.arange(L["i_set"] + 1, L["i_res"] + 1)
        k = k[d[k, 4] > 0.1]
        Vl.append(d[k, 4]); Il.append(d[k, 5])
        s, rr = L["i_set"], L["i_res"]
        rows.append(dict(Pset=d[s, 4] * (d[s, 5] - D.I0), Vres=d[rr, 4], Ires=d[rr, 5], Pres=d[rr, 4] * d[rr, 5]))
    VL, IL = np.concatenate(Vl), np.concatenate(Il)
    hi = IL > 1.2e-3
    typ = [0, 1, 3]                              # cycle 2 resets early
    pr = np.array([rows[i]["Pres"] for i in typ])
    out.update(VL=VL, IL=IL, n_lrs=len(VL), n_plateau=int(hi.sum()), V_plat=VL[hi].mean(), sV_plat=VL[hi].std(ddof=1),
               Pres=pr.mean(), sPres=pr.std(ddof=1), Pres_c2=rows[2]["Pres"],
               Ires=np.mean([rows[i]["Ires"] for i in typ]), Vres=np.mean([rows[i]["Vres"] for i in typ]),
               sIres=np.std([rows[i]["Ires"] for i in typ], ddof=1), sVres=np.std([rows[i]["Vres"] for i in typ], ddof=1))
    dTh = T_cool - out["T_amb"]
    out["P_hold_spot"] = dTh / out["theta_max"]
    # +-: set-power scatter (enters theta_max) and +-1 C on each transition temperature (report)
    out["sP_hold_spot"] = out["P_hold_spot"] * np.sqrt((out["sPset"] / out["Pset"]) ** 2 + (1 / dTh) ** 2
                                                       + (1 / (T_heat - out["T_amb"])) ** 2)
    out["P_hold_mean"] = dTh / out["Rth"]
    out["sP_hold_mean"] = out["P_hold_mean"] * np.hypot(out["Rth_tot"] / out["Rth"], 1 / dTh)
    return out


def check(o):
    """compare with the chapter's printed / stored results (Research/analysis/G2a/results)"""
    tm = json.load(open(os.path.join(G2A_RES, "thermometer.json")))
    lr = json.load(open(os.path.join(G2A_RES, "lrs_vset.json")))
    s = tm["summary"]
    pairs = [("Rth", o["Rth"], s["Rth_mean"], 1e-3), ("Rth_tot", o["Rth_tot"], s["Rth_tot"], 1e-3),
             ("T_amb", o["T_amb"], s["T_amb_mean"], 1e-3), ("Teff_set", o["Teff_set"], s["Teff_set_mean"], 1e-3),
             ("sTeff", o["sTeff_set"], s["Teff_set_std"], 1e-2), ("Pset", o["Pset"], s["Pset_mean"], 1e-3),
             ("theta_max", o["theta_max"], s["theta_max"], 1e-3),
             ("rms P", o["sc"]["P"]["rms"], tm["scaling"]["P_P<0.8Pset"]["rms"], 1e-3),
             ("rms V", o["sc"]["V"]["rms"], tm["scaling"]["V_P<0.8Pset"]["rms"], 1e-3),
             ("drop 1V", o["drop1V"], tm["check_1V"]["drop_mean"], 1e-3),
             ("plateau", o["V_plat"], lr["V_plateau"]["mean"], 1e-4), ("n LRS", o["n_lrs"], 378, 0),
             ("n plateau", o["n_plateau"], lr["V_plateau"]["n"], 0), ("P_reset", o["Pres"], lr["reset"]["P_mean3"], 1e-4),
             ("hold mean", o["P_hold_mean"], lr["holding"]["mean"]["P_hold"], 1e-3),
             ("hold spot", o["P_hold_spot"], lr["holding"]["peak_from_Pset"]["P_hold"], 1e-3),
             # the chapter's captions say "420 points"; its own code (g2a_02, hrs_up V > 0.3 V) gives 397 HRS points of
             # cycles 1-3, 377 of them below 0.8 P_set: the rms values above are equal, so only the caption count is off
             ("n scaling", o["n_scaling"], 377, 0), ("n HRS 1-3", len(o["scP"]), 397, 0)]
    for name, a, b, tol in pairs:
        assert abs(a - b) <= tol * max(abs(b), 1e-30), f"{name}: {a} != chapter {b}"
    assert o["loops"][0]["step_same"], "transient step rows differ from the chapter's rows 40-53"
    print(f"  {len(pairs) + 1} numbers equal to the G2a chapter")


# ===================================================================== 1. thermometer
def fig_thermometer(o):
    # [finishing pass] drawn for its slot on slide 13 (a figure_text slide with a takeaway card: 6.6 x 4.1 in), so
    # that the plot fills the box and the 13 pt type is shown at full size (the 6.2 x 4.6 in canvas was shown at 93 %
    # with white margins left and right)
    f, ax = plt.subplots(figsize=(6.85, 4.25))
    grid(ax)
    Pl, Ph = (o["Pset"] - o["sPset"]) * 1e6, (o["Pset"] + o["sPset"]) * 1e6
    ax.axvspan(Pl, Ph, color=LINE, alpha=0.55, lw=0, zorder=0.5)
    ax.text(o["Pset"] * 1e6, 25.0, "set", ha="center", va="bottom", fontsize=13, color=SLATE, fontweight="semibold")
    for L in o["loops"]:
        ax.plot(L["P"][L["ok"]] * 1e6, L["Te"][L["ok"]], "o", color=COLD, ms=4.2, mfc="none", mew=1.0, alpha=0.85,
                zorder=3)
    pp = np.linspace(0, 300, 20)
    ax.plot(pp, o["T_amb"] + o["Rth"] * pp * 1e-6, "-", color=GREEN, lw=2.2, zorder=4)
    pd = np.linspace(0, o["Pset"] * 1e6, 20)          # [critic] the needed hot-spot line ends where it reaches T_IMT
    ax.plot(pd, o["T_amb"] + o["theta_max"] * pd * 1e-6, "--", color=HOT, lw=2.0, zorder=4)
    ax.axhline(o["T_heat"], color=HOT, ls=":", lw=2.0, zorder=2)
    ax.text(4, o["T_heat"] + 0.6, f"$T_\\mathrm{{IMT}}$ (heating) = {o['T_heat']:.0f} ± 1 °C", color=HOT, fontsize=13,
            va="bottom", ha="left")
    # set point (mean +- s.d. of the four loops)
    xs, ys = o["Pset"] * 1e6, o["Teff_set"]
    ax.errorbar([xs], [ys], xerr=[o["sPset"] * 1e6], yerr=[o["sTeff_set"]], fmt="o", color=INK, ms=8, mfc=INK,
                mec="white", mew=1.4, capsize=3, elinewidth=1.4, zorder=6)
    # [round 1] rounded as on the card of the slide (44 +- 1 C; the +- is the scatter of the four loops)
    ax.text(xs - 8, ys + 1.3, f"{ys:.0f} ± {max(1.0, round(o['sTeff_set'])):.0f} °C", fontsize=13, color=INK, ha="right", va="bottom",
            fontweight="semibold")
    xa = 291
    ax.annotate("", xy=(xa, o["T_heat"]), xytext=(xa, ys),
                arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=7)
    ax.plot([xs + 8, xa + 2], [ys, ys], ":", color=INK, lw=1.0)
    assert round(o["deficit"]) == 16, o["deficit"]
    ax.text(xa - 3, (ys + o["T_heat"]) / 2 - 0.5, f"{o['deficit']:.0f}–{DEFICIT_MAX} K\nbelow", ha="right", va="center",
            fontsize=13, color=INK, fontweight="semibold", linespacing=1.2,
            bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
    # [critic] label moved off the set band; hot-spot wording follows the G2a checker (only the factor ~1.9 is fixed)
    ax.text(232, 31.5, "mean heating:\n" + f"$R_\\mathrm{{th}}$ = {o['Rth']/1e3:.0f} ± {o['Rth_tot']/1e3:.0f} K/mW",
            color=GREEN, fontsize=13, ha="right", va="top", linespacing=1.25, fontweight="semibold")
    # [round 1] the factor 1.9 is the ratio of the temperature RISES at the set (needed / measured mean), not of the
    # slopes 135 / 60 K/mW = 2.25 (the mean curve turns up just before the set): say which rises are compared
    need, have = o["T_heat"] - o["T_amb"], o["Teff_set"] - o["T_amb"]
    assert abs(need / have - o["ratio"]) < 0.06, (need, have, o["ratio"])
    # [round 2] the lead-in "a thermal set needs a hot spot:" is gone (it is the slide title); "≈": the factor
    # depends on the room temperature of 5 Nov, which was not recorded (130 to 144 K/mW, _settled.md row 7)
    ax.text(6, 58.6, f"dashed: ≈ {o['ratio']:.1f} × the mean rise\n({need:.0f} K instead of {have:.0f} K; inferred)",
            color=HOT, fontsize=13, ha="left", va="top", linespacing=1.25, fontweight="semibold")
    ax.set_xlim(0, 300); ax.set_ylim(24, 64)
    ax.set_xlabel(r"Dissipated power, $P = V_\mathrm{bias}\,I$ (µW)")
    ax.set_ylabel(r"Effective device temperature, $T_\mathrm{eff}$ (°C)")
    save(f, "thermometer_teff_power")
    nums = {"R_th (mean heating)": f"{o['Rth']/1e3:.0f} +- {o['Rth_tot']/1e3:.0f} K/mW (loops {o['Rth_loops']/1e3:.1f}, "
                                   f"calibration map {o['Rth_cal']/1e3:.1f}, fit range {o['Rth_range']/1e3:.1f}, "
                                   f"5 % R(T) reproducibility; chapter 60 +- 6: same)",
            "T_amb (intercept)": f"{o['T_amb']:.1f} +- {o['sT_amb']:.1f} C",
            "T_eff at the last point before the set": f"{o['Teff_set']:.1f} +- {o['sTeff_set']:.1f} C "
                                                       "(mean +- s.d. of 4 loops; chapter 44.3 +- 0.8: same)",
            "T_IMT - T_eff": f"{o['deficit']:.0f} to {DEFICIT_MAX} K ({o['deficit']:.0f} K with the R(T) curve of 12 Nov unscaled, "
                             f"scatter of the four loops +- {o['s_deficit']:.0f} K; up to {DEFICIT_MAX} K with the other "
                             "calibrations, 38-44 C: _settled.md row 8)",
            "P_set": f"{o['Pset']*1e3:.2f} +- {o['sPset']*1e3:.2f} mW (mean +- s.d. of 4 loops)",
            "theta_max = (T_IMT - T_amb)/P_set": f"{o['theta_max']/1e3:.0f} +- {o['s_theta_max']/1e3:.0f} K/mW = "
                                                 f"{o['ratio']:.1f} x the mean rise",
            "T_IMT heating": f"{o['T_heat']:.0f} +- 1 C (R = 1 kOhm crossing; +-1 C from the lab report)"}
    entry("thermometer_teff_power.png", "half (custom canvas 6.85 x 4.25 in: the slot of slide 13)",
          "R5C5 as its own thermometer: on the HRS branch the effective temperature rises linearly with power "
          "(Joule heating); at the set the mean (resistance-weighted) temperature is only about 44 C, 16 to 23 K below "
          "T_IMT, so a purely thermal set would need a hot spot whose rise is about 1.9 times the mean rise (inferred, "
          "not imaged). Finishing pass: canvas 6.85 x 4.25 in (the slot of slide 13).",
          ["P = V_bias I: power dissipated in the device (uW), I corrected for the -0.33 uA offset",
           "T_eff: effective (resistance-weighted mean) device temperature, from R = V_bias/(I - I_0) and the measured "
           "heating branch of R(T) (C)", "R_th: thermal resistance, slope of T_eff against P (K/mW)",
           "T_IMT: insulator-metal transition temperature on heating (C)"],
          nums, "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt, task_2_switch_sweep_r5c5_3cyc.txt, "
                "task_3_measurement/task_3_r5c5_RT.txt; method of Research/analysis/G2a/g2a_02_thermometer.py",
          f"recomputed; equal to chapter G2a as corrected by its checker ({CHECK})")


# ===================================================================== 2. power or voltage?
def fig_mechanism(o):
    P, V, y, V0 = o["scP"], o["scV"], o["scy"], o["scV0"]
    # [round 2] flatter than the wide canvas (11.8 x 4.0 in): the slot of a wide figure above a takeaway card is
    # 12.1 x 4.1 in, where the 11.8 x 4.9 in canvas was shown at 84 % with empty margins left and right
    f, axs = plt.subplots(1, 2, figsize=(11.8, 4.0), sharey=True, gridspec_kw=dict(wspace=0.12))
    for ax in axs:
        grid(ax)
    ylo, yhi = -0.03, 0.72
    # left: against power
    ax = axs[0]
    ax.plot(P * 1e6, y, "o", color=COLD, ms=4.0, mfc="none", mew=0.9, alpha=0.8, zorder=3)
    xx = np.linspace(0, 280, 10)
    ax.plot(xx, o["sc"]["P"]["k"] * xx * 1e-6, "-", color=GREEN, lw=2.2, zorder=4)
    ax.axvline(o["P8"] * 1e6, color=SLATE, ls=":", lw=1.2, zorder=1)
    ax.text(o["P8"] * 1e6 - 4, 0.0, "← fit range,\n" + r"$P$ < 0.8 $P_\mathrm{set}$", color=SLATE, fontsize=13,
            ha="right", va="bottom", linespacing=1.2)
    # [critic] "mostly": the G2a checker (second pass) allows a weak field term
    ax.text(10, 0.68, "linear in the power:\nmostly Joule heating\n" + f"(rms deviation {o['sc']['P']['rms']*100:.1f} %)",
            color=GREEN, fontsize=13, ha="left", va="top", linespacing=1.25, fontweight="semibold")
    # [round 1] the points above the line near the set are named (hot spot, or a field term?)
    ax.text(o["P8"] * 1e6 + 5, 0.31, "beyond: faster\nthan linear\n(hot spot,\nor field?)", color=SLATE, fontsize=13,
            ha="left", va="top", linespacing=1.2)
    ax.set_xlim(0, 280)
    ax.set_xlabel(r"Dissipated power, $P = V_\mathrm{bias}\,I$ (µW)")
    ax.set_ylabel(r"Resistance drop, $-\ln(R/R_0)$")
    # right: against voltage
    ax = axs[1]
    ax.plot(V, y, "o", color=COLD, ms=4.0, mfc="none", mew=0.9, alpha=0.8, zorder=3)
    xv = np.linspace(0, 3.0, 10)
    ax.plot(xv, o["sc"]["V"]["k"] * xv, "-", color=GREEN, lw=2.2, zorder=4)     # [round 2] a fit: Green, as on the left
    ax.text(2.95, 0.17, "best line\nthrough 0", color=GREEN, fontsize=13, ha="right", va="top", linespacing=1.2)
    ax.text(0.10, 0.68, "not linear in the voltage\n" + f"(rms deviation {o['sc']['V']['rms']*100:.1f} %)",
            color=SLATE, fontsize=13, ha="left", va="top", linespacing=1.25, fontweight="semibold")
    # optional: heating (the green law, at each point's own power) plus a field term exp(-(V - V0)/Vc), Vc = 9 V
    oo = np.argsort(V)
    Vs = V[oo]
    win = 15
    Pm = np.convolve(P[oo], np.ones(win) / win, mode="valid")
    Vm = np.convolve(Vs, np.ones(win) / win, mode="valid")
    yf = o["sc"]["P"]["k"] * Pm + (Vm - o["V0mean"]) / VC_PUBLISHED
    ax.plot(Vm, yf, "--", color=GREEN, lw=2.0, zorder=5)                           # [round 2] a model: Green, dashed
    ax.text(0.10, 0.40, "dashed: heating + a field term\n" + f"with $V_\\mathrm{{c}}$ = {VC_PUBLISHED:.0f} V (published device)",
            color=GREEN, fontsize=13, ha="left", va="bottom", linespacing=1.25)
    ax.set_xlim(0, 3.0)
    ax.set_xlabel(r"Bias voltage on the device, $V_\mathrm{bias}$ (V)")
    axs[0].set_ylim(ylo, yhi)
    for ax, t in zip(axs, ("against power", "against voltage")):
        ax.text(0.0, 1.03, t, transform=ax.transAxes, fontsize=15, fontweight="semibold", color=INK, ha="left",
                va="bottom")
    save(f, "mechanism_power_vs_voltage")
    nums = {"rms deviation, y = k P (P < 0.8 P_set)": f"{o['sc']['P']['rms']*100:.1f} % (largest {o['sc']['P']['maxdev']*100:.1f} %)",
            "rms deviation, y = k V (P < 0.8 P_set)": f"{o['sc']['V']['rms']*100:.1f} % (largest {o['sc']['V']['maxdev']*100:.0f} %)",
            "points": f"{o['n_scaling']} HRS points of cycles 1-3 in the fit (V_bias > 0.3 V, P < {o['P8']*1e6:.0f} uW); "
                      "all points up to the set drawn",
            "R drop at 1.0 V (fit free)": f"{o['drop1V']*100:.1f} +- {o['sdrop1V']*100:.1f} %; heating alone "
                                          f"{o['heat1V']*100:.1f} %; a 9 V field term would add "
                                          f"{o['field_extra_1V']*100:.1f} % between {o['V0mean']:.1f} V and 1 V",
            "field-term bound (checker)": "V_c > 15 V fit free (and > 29 V offset-free fit to 0.7 V); a weak field term "
                                          "(V_c ~ 20 V) is not excluded",
            "V_c of the published device": "7.9-9.6 V at 30-50 C (Posa 2023, Fig. 3b, as read by the G2a checker); 9 V drawn"}
    entry("mechanism_power_vs_voltage.png", "wide",
          "The bending of the HRS I(V) of R5C5 before the set scales with the dissipated power (one straight line, "
          "mostly Joule heating) and not with the voltage; a field term as strong as in the published device would lie "
          "visibly above the data (a weaker one is not excluded).",
          ["-ln(R/R_0): drop of the HRS resistance, R = V_bias/(I - I_0), R_0 = low-bias resistance of each cycle "
           "(median for 0.1 < V_bias < 0.5 V)", "P = V_bias I: dissipated power (uW)",
           "V_bias: bias voltage on the device (V)", "V_c: characteristic voltage of a field (Zener-like) term "
           "R ~ exp(-V/V_c) (V)"],
          nums, "own data: task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt; method of "
                "Research/analysis/G2a/g2a_02_thermometer.py and g2a_05_checks.py; V_c: posa2023interplay Fig. 3b",
          f"recomputed; equal to chapter G2a as corrected by its checker ({CHECK})")


# ===================================================================== 3. LRS filament
def fig_lrs(o):
    VL, IL = o["VL"], o["IL"]
    f, axs = plt.subplots(1, 2, figsize=(11.8, 4.0), gridspec_kw=dict(wspace=0.30))        # [round 2] see fig_mechanism
    for ax in axs:
        grid(ax)
    # left: voltage plateau
    ax = axs[0]
    ax.plot(IL * 1e3, VL * 1e3, "o", color=HOT, ms=4.0, mfc="none", mew=0.9, alpha=0.8, zorder=3)
    ax.axhline(o["V_plat"] * 1e3, color=INK, ls=":", lw=1.8, zorder=4)
    ax.text(1.78, o["V_plat"] * 1e3 - 4, f"plateau {o['V_plat']*1e3:.0f} mV (s.d. of points {o['sV_plat']*1e3:.1f} mV):\n"
            "the filament widens with the current", ha="right", va="top", fontsize=13, color=INK, linespacing=1.25)
    ax.plot([o["Ires"] * 1e3], [o["Vres"] * 1e3], "o", color=INK, ms=9, mec="white", mew=1.5, zorder=6)
    ax.annotate(f"reset: {o['Ires']*1e3:.3f} ± {o['sIres']*1e3:.3f} mA, {o['Vres']*1e3:.0f} ± {o['sVres']*1e3:.0f} mV",
                (o["Ires"] * 1e3, o["Vres"] * 1e3),
                xytext=(0.74, 312), fontsize=13, color=INK, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.9, shrinkB=6))
    ax.set_xlim(0.5, 1.8); ax.set_ylim(200, 320)
    ax.set_xlabel(r"Current, $I$ (mA)")
    ax.set_ylabel(r"Bias in the LRS, $V_\mathrm{bias}$ (mV)")
    # right: power
    ax = axs[1]
    P = VL * IL * 1e6
    ax.axhspan((o["Pset"] - o["sPset"]) * 1e6, (o["Pset"] + o["sPset"]) * 1e6, color=HOT, alpha=0.16, lw=0, zorder=1)
    ax.text(0.53, (o["Pset"] + o["sPset"]) * 1e6 + 5, f"set power (HRS):\n{o['Pset']*1e3:.2f} ± {o['sPset']*1e3:.2f} mW",
            color=HOT, fontsize=13, ha="left", va="bottom", linespacing=1.25)
    ax.plot(IL * 1e3, P, "o", color=HOT, ms=4.0, mfc="none", mew=0.9, alpha=0.8, zorder=3)
    ph = o["P_hold_spot"] * 1e6
    ax.axhline(ph, color=GREEN, ls="-.", lw=2.0, zorder=4)
    ax.text(1.78, ph - 8, "holds a hot spot at\nthe cooling transition:\n"
            f"{o['P_hold_spot']*1e3:.2f} ± {o['sP_hold_spot']*1e3:.2f} mW", color=GREEN, fontsize=13, ha="right",
            va="top", linespacing=1.25)
    pm = o["P_hold_mean"] * 1e6
    ax.axhline(pm, color=GREEN, ls="--", lw=2.0, zorder=4)
    ax.text(1.78, pm - 8, f"would hold the whole\nheated zone: {o['P_hold_mean']*1e3:.2f} ± "
            f"{o['sP_hold_mean']*1e3:.2f} mW", color=GREEN, fontsize=13,
            ha="right", va="top")
    ax.plot([o["Ires"] * 1e3], [o["Pres"] * 1e6], "o", color=INK, ms=9, mec="white", mew=1.5, zorder=6)
    ax.annotate(f"reset (3 of 4 loops):\n{o['Pres']*1e3:.3f} ± {o['sPres']*1e3:.3f} mW",
                (o["Ires"] * 1e3, o["Pres"] * 1e6),
                xytext=(0.56, 140), fontsize=13, color=INK, ha="left", va="center", linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.9, shrinkB=6))
    ax.set_xlim(0.5, 1.8); ax.set_ylim(100, 600)
    ax.set_xlabel(r"Current, $I$ (mA)")
    ax.set_ylabel(r"Power in the LRS, $V_\mathrm{bias}\,I$ (µW)")
    save(f, "lrs_filament")
    nums = {"LRS plateau (I > 1.2 mA)": f"{o['V_plat']*1e3:.1f} mV, s.d. of the {o['n_plateau']} points "
                                        f"{o['sV_plat']*1e3:.1f} mV (checker: 1.2 mV is a point scatter)",
            "LRS points": f"{o['n_lrs']} points of 4 loops",
            "reset point (3 of 4 loops)": f"{o['Ires']*1e3:.3f} +- {o['sIres']*1e3:.3f} mA, {o['Vres']*1e3:.0f} +- {o['sVres']*1e3:.0f} mV, P_reset = {o['Pres']*1e3:.3f} +- "
                                          f"{o['sPres']*1e3:.3f} mW (cycle 2 resets early at {o['Pres_c2']*1e3:.3f} mW)",
            "P_set (HRS, 4 loops)": f"{o['Pset']*1e3:.2f} +- {o['sPset']*1e3:.2f} mW",
            "hot-spot holding power (T_cool - T_amb)/theta_max": f"{o['P_hold_spot']*1e3:.2f} +- {o['sP_hold_spot']*1e3:.2f} mW "
                "(theta_max = 135 K/mW; the 0.205 mW of model B is model dependent and not drawn, see checker)",
            "whole-zone holding power (T_cool - T_amb)/R_th": f"{o['P_hold_mean']*1e3:.2f} +- {o['sP_hold_mean']*1e3:.2f} mW",
            "T_IMT cooling": f"{o['T_cool']:.0f} +- 1 C"}
    entry("lrs_filament.png", "wide",
          "In the LRS of R5C5 the bias stays at 231 mV while the current changes (a filament whose width follows the "
          "current); it collapses at 0.20 mW, close to the power that keeps a hot spot at the cooling transition and far "
          "below what the whole heated zone would need.",
          ["I: current through the device (mA)", "V_bias: bias voltage on the device in the low resistance state (mV)",
           "V_bias I: power dissipated in the device in the LRS (uW)",
           "P_set: power at the last HRS point before the set (mW)",
           "holding power: (T_IMT,cool - T_amb)/theta, theta = 135 K/mW (hot spot) or R_th = 60 K/mW (mean)"],
          nums, "own data: task_2_measurement/task_2_switch_sweep_r5c5.txt, task_2_switch_sweep_r5c5_3cyc.txt; method of "
                "Research/analysis/G2a/g2a_03_lrs_vset.py",
          f"recomputed; equal to chapter G2a as corrected by its checker ({CHECK})")


def make_all():
    o = compute()
    check(o)
    for k in ("Rth", "Rth_tot", "T_amb", "Teff_set", "sTeff_set", "Pset", "sPset", "theta_max", "s_theta_max", "ratio",
              "deficit", "V_plat", "sV_plat", "Pres", "sPres", "Pres_c2", "P_hold_spot", "sP_hold_spot", "P_hold_mean",
              "sP_hold_mean", "drop1V", "sdrop1V", "heat1V", "field_extra_1V", "V0mean"):
        print(f"  {k} = {o[k]:.6g}")
    print("  rms P/V:", o["sc"]["P"]["rms"], o["sc"]["V"]["rms"])
    fig_thermometer(o)
    fig_mechanism(o)
    fig_lrs(o)
    update_assets(ENTRIES)


if __name__ == "__main__":
    make_all()
