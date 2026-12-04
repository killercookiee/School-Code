"""
g2a_02_thermometer.py : the device as its own thermometer on the HRS branch of the I(V) loops of R5C5 (Task 2),
and the quantitative tests of the candidates for "why does the set come before T_eff reaches T_IMT".

Steps
  1. calibration T(R): the measured heating branch of the R(T) run (1 C bins, interpolation of ln R against T);
     cross-check with the Arrhenius fit of g2a_01.
  2. HRS up-sweeps of the four loops: R = V_bias/(I - I0), P = V_bias*(I - I0), T_eff = T(R).
     Straight line T_eff = T_amb + Rth_eff * P  ->  effective thermal resistance and ambient temperature.
  3. scaling test: which single variable linearises -ln(R/R0)?  P (Joule heating), V (Zener-like, Posa 2023),
     sqrt(V) (Poole-Frenkel), V^2;  exponent alpha of R = R0 exp(-(V/Vc)^alpha) at low bias;
     lumped electro-thermal model  ln R = ln R(T0 + Rth P) - V/Vc.
  4. two-resistor (hot spot) model: a fraction f of the low-bias resistance sits in a region that is heated,
     T_h = T_amb + theta_h * P_h, in series with a cold remainder.  Profile of chi^2 against f, and the
     hot-spot temperature at the set point.
  5. the four non-switching devices: slope of ln R against P.
Output: figures/G2a/G2a_fig2_thermometer, G2a_fig3_mechanism (pdf, png); results/thermometer.json
Run:    python g2a_02_thermometer.py   (after g2a_01_arrhenius.py; from any folder)
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares, brentq

import g2a_common as c
from g2a_common import KB, T0C, I0

T_IMT_HEAT, T_IMT_COOL = 60.7, 58.1          # C, R = 1 kOhm crossings (re-checked in g2a_04)


def make_thermometer(arr):
    """T(R) from the binned heating branch (model free) and from the Arrhenius fit"""
    Tb, Rb = np.array(arr["binned_heating"]["T"]), np.array(arr["binned_heating"]["R"])
    o = np.argsort(Rb)
    lnR_sorted, T_sorted = np.log(Rb[o]), Tb[o]
    h = arr["heating"]

    def T_arr(R):
        return h["slope_K"] / (np.log(R) - h["lnRinf"]) - T0C

    def T_interp(R):
        R = np.asarray(R, float)
        out = np.interp(np.log(R), lnR_sorted, T_sorted)
        hi = np.log(R) > lnR_sorted[-1]            # colder than the first bin: continue with the Arrhenius slope
        if np.any(hi):
            out = np.where(hi, T_arr(R) + (T_sorted[-1] - T_arr(Rb[o][-1])), out)
        return out

    # forward map R(T) for the models: 1 C bins up to 55 C, then the 0.5 C bins through the transition
    Tfull, Lfull = np.array(arr["full_heating"]["T"]), np.array(arr["full_heating"]["lnR"])
    o2 = np.argsort(Tb)
    Tc_all = np.concatenate([Tb[o2][Tb[o2] < 55.0], Tfull[Tfull >= 55.0]])
    Lc_all = np.concatenate([np.log(Rb[o2])[Tb[o2] < 55.0], Lfull[Tfull >= 55.0]])
    Lc_all = np.minimum.accumulate(Lc_all)
    # smooth version on a 0.1 C grid: Gaussian of sigma = 1 C in the insulating range (removes the 0.5 % bin-to-bin
    # noise, which would otherwise put kinks into the model curves), unsmoothed through the transition (> 55 C)
    from scipy.ndimage import gaussian_filter1d
    Tg = np.arange(Tc_all[0], Tc_all[-1] + 1e-9, 0.1)
    Lg = np.interp(Tg, Tc_all, Lc_all)
    Ls = gaussian_filter1d(Lg, 10, mode="nearest")
    edge = (Tg - Tg[0]) < 3.0                     # no smoothing bias at the cold end: keep the raw bins there
    Ls[edge] = Lg[edge] + (Ls[~edge][0] - Lg[~edge][0]) * (Tg[edge] - Tg[0]) / 3.0
    wgt = np.clip((Tg - 53.0) / 2.0, 0.0, 1.0)    # 0 below 53 C (smoothed), 1 above 55 C (raw)
    Lg = (1 - wgt) * Ls + wgt * Lg
    Tc_all, Lc_all = Tg, np.minimum.accumulate(Lg)

    def R_of_T(TC):                               # Arrhenius continuation below the first bin
        TC = np.asarray(TC, float)
        out = np.exp(np.interp(TC, Tc_all, Lc_all))
        lo = TC < Tc_all[0]
        if np.any(lo):
            sh = Lc_all[0] - (h["lnRinf"] + h["slope_K"] / (Tc_all[0] + T0C))
            out = np.where(lo, np.exp(h["lnRinf"] + h["slope_K"] / (TC + T0C) + sh), out)
        return out
    return T_interp, T_arr, R_of_T


def main():
    arr = c.load_result("arrhenius")
    T_interp, T_arr, R_of_T = make_thermometer(arr)
    loops = c.r5c5_loops()
    res = {"loops": []}
    print("DEVICE AS ITS OWN THERMOMETER (HRS up-sweeps of R5C5, 5 Nov)")

    # ------------------------------------------------------------ 2. T_eff against P
    allP, allT, allV, allR, alln = [], [], [], [], []
    for n, L in enumerate(loops):
        V, I, R, P = c.hrs_up(L, vmin=0.30)
        ok = np.ones(len(V), bool)
        if n == 0:        # first loop: transient low-resistance step between 2.0 and 2.65 V drive (rows 40-53)
            d = L["d"]
            k = np.arange(len(d)) <= L["i_set"]
            idx = np.where(k)[0][d[k, 4] > 0.30]
            ok = ~((idx >= 40) & (idx <= 53))
        Te, Ta = T_interp(R), T_arr(R)
        L.update(V=V, I=I, R=R, P=P, Te=Te, Ta=Ta, ok=ok)
        # low-bias resistance of this loop: median for 0.10 < V < 0.50 V
        Vl, Il, Rl, Pl = c.hrs_up(L, vmin=0.10)
        R0 = float(np.median(Rl[Vl < 0.5]))
        sR0 = float(Rl[Vl < 0.5].std(ddof=1) / np.sqrt((Vl < 0.5).sum()))
        # straight line over the range where the points are not yet in the pre-switching upturn (P < 0.8 P_set)
        m = ok & (P > 5e-6) & (P < 0.8 * P[-1])
        a, b, sa, sb, cab, rms, _ = c.linfit(P[m], Te[m])
        aA, bA, saA, sbA, *_ = c.linfit(P[m], Ta[m])
        mf = ok & (P > 5e-6)
        af, bf, saf, sbf, *_ = c.linfit(P[mf], Te[mf])
        out = dict(name=L["name"], R0=R0, sR0=sR0, T_amb=a, s_T_amb=sa, Rth=b, s_Rth=sb, rms_K=rms,
                   Rth_arrhenius=bA, T_amb_arrhenius=aA, Rth_fullrange=bf, T_amb_fullrange=af,
                   Vset=float(V[-1]), Iset=float(I[-1]), Pset=float(P[-1]), Rset=float(R[-1]),
                   Teff_set=float(Te[-1]), Teff_set_arrhenius=float(Ta[-1]),
                   Teff_line_at_Pset=float(a + b * P[-1]))
        res["loops"].append(out)
        print(f"  {L['name']}: R0 = {R0/1e3:.2f} +- {sR0/1e3:.2f} kOhm; line (P < 0.8 P_set): T_amb = {a:.2f} +- {sa:.2f} C,"
              f" Rth = {b/1e3:.1f} +- {sb/1e3:.1f} K/mW (rms {rms:.2f} K); Arrhenius map: {bA/1e3:.1f} K/mW;"
              f" full range: {bf/1e3:.1f} K/mW | set: V = {V[-1]:.3f} V, P = {P[-1]*1e6:.0f} uW, R = {R[-1]/1e3:.1f} k,"
              f" T_eff = {Te[-1]:.1f} C (Arrhenius map {Ta[-1]:.1f} C), line at P_set {a + b*P[-1]:.1f} C")
        if n > 0:
            allP.append(P[ok]); allT.append(Te[ok]); allV.append(V[ok]); allR.append(R[ok]); alln.append(np.full(ok.sum(), n))
    rth = np.array([o["Rth"] for o in res["loops"]])
    tam = np.array([o["T_amb"] for o in res["loops"]])
    tes = np.array([o["Teff_set"] for o in res["loops"]])
    tesA = np.array([o["Teff_set_arrhenius"] for o in res["loops"]])
    pset = np.array([o["Pset"] for o in res["loops"]])
    # calibration uncertainty: Rth scales with 1/(dlnR/dT); compare the two maps, and add 5 % for the
    # run-to-run reproducibility of the R(T) slope that a single run cannot give
    cal = float(np.mean(np.abs(np.array([o["Rth_arrhenius"] for o in res["loops"]]) - rth)))
    rng = float(np.mean(np.abs(np.array([o["Rth_fullrange"] for o in res["loops"]]) - rth)))
    summ = dict(Rth_mean=float(rth.mean()), Rth_std=float(rth.std(ddof=1)), Rth_sys_cal=cal, Rth_sys_range=rng,
                T_amb_mean=float(tam.mean()), T_amb_std=float(tam.std(ddof=1)),
                Teff_set_mean=float(tes.mean()), Teff_set_std=float(tes.std(ddof=1)),
                Teff_set_arr_mean=float(tesA.mean()), Pset_mean=float(pset.mean()), Pset_std=float(pset.std(ddof=1)))
    summ["Rth_tot"] = float(np.sqrt(summ["Rth_std"] ** 2 + cal ** 2 + rng ** 2 + (0.05 * rth.mean()) ** 2))
    summ["theta_max"] = float((T_IMT_HEAT - tam.mean()) / pset.mean())
    summ["ratio_peak_to_mean"] = float((T_IMT_HEAT - tam.mean()) / (tes.mean() - tam.mean()))
    summ["deficit_K"] = float(T_IMT_HEAT - tes.mean())
    res["summary"] = summ
    print(f"  ==> Rth_eff = {rth.mean()/1e3:.1f} +- {rth.std(ddof=1)/1e3:.1f} (loop scatter) +- {cal/1e3:.1f} (calibration map)"
          f" +- {rng/1e3:.1f} (fit range) K/mW  -> {rth.mean()/1e3:.0f} +- {summ['Rth_tot']/1e3:.0f} K/mW")
    print(f"      T_amb (intercept) = {tam.mean():.1f} +- {tam.std(ddof=1):.1f} C;  T_eff at the last point before set ="
          f" {tes.mean():.1f} +- {tes.std(ddof=1):.1f} C (Arrhenius map: {tesA.mean():.1f} C);  T_IMT - T_eff = {summ['deficit_K']:.1f} K")
    print(f"      P_set = {pset.mean()*1e6:.0f} +- {pset.std(ddof=1)*1e6:.0f} uW; a purely thermal trigger needs a hot spot with"
          f" theta_max = (T_IMT - T_amb)/P_set = {summ['theta_max']/1e3:.0f} K/mW = {summ['ratio_peak_to_mean']:.1f} x the"
          f" resistance-weighted mean rise")
    # drift between the sessions expressed as a temperature
    R0m = np.mean([o["R0"] for o in res["loops"][:3]])
    Rstart = arr["start"]["R"]
    tcr = abs(arr["heating"]["tcr25_pct_per_K"]) / 100      # |dlnR/dT| at 25 C
    summ["drift_equiv_K"] = float(np.log(Rstart / R0m) / tcr)
    summ["R0_task2"] = float(R0m)
    print(f"      drift check: R0(task 2) = {R0m/1e3:.2f} kOhm, R(24.9 C, task 3) = {Rstart/1e3:.2f} kOhm: ratio"
          f" {R0m/Rstart:.3f} = {summ['drift_equiv_K']:.1f} K warmer in task 2, at {tcr*100:.2f} %/K")

    # ------------------------------------------------------------ 3. scaling tests on cycles 1-3
    P, Te, V, R, nn = map(np.concatenate, (allP, allT, allV, allR, alln))
    R0c = {n: res["loops"][n]["R0"] for n in (1, 2, 3)}
    y = -np.log(R / np.array([R0c[int(k)] for k in nn]))
    scal = {}
    print("  scaling of y = -ln(R/R0) with one variable x (y = k x through the origin; cycles 1-3; V > 0.3 V)")
    for lab, x in (("P", P), ("V", V), ("sqrtV", np.sqrt(V)), ("V2", V ** 2)):
        for rng_lab, m in (("all", np.ones(len(x), bool)), ("P<0.8Pset", P < 0.8 * pset[1:].mean())):
            k = np.sum(x[m] * y[m]) / np.sum(x[m] ** 2)
            r = y[m] - k * x[m]
            scal[f"{lab}_{rng_lab}"] = dict(k=float(k), rms=float(np.sqrt(np.mean(r ** 2))),
                                            maxdev=float(np.abs(r).max()))
            print(f"     x = {lab:6s} ({rng_lab:10s}): k = {k:.4g}, rms residual = {np.sqrt(np.mean(r**2))*100:.2f} %"
                  f" of R, worst {np.abs(r).max()*100:.1f} %")
    res["scaling"] = scal
    # fit-free check at 1 V: measured drop of R against the heating line and against a Zener-like term with Vc = 9 V
    drops, pred = [], []
    for k in (1, 2, 3):
        m = (nn == k) & (np.abs(V - 1.0) < 0.06)
        drops.append(1 - np.exp(-y[m].mean())); pred.append(1 - np.exp(-scal["P_P<0.8Pset"]["k"] * P[m].mean()))
    res["check_1V"] = dict(drop_mean=float(np.mean(drops)), drop_std=float(np.std(drops, ddof=1)),
                           heating_pred=float(np.mean(pred)), zener_9V_extra=float(1 - np.exp(-1.0 / 9.0)))
    print(f"  at 1.0 V: R is {np.mean(drops)*100:.1f} +- {np.std(drops, ddof=1)*100:.1f} % below R0 (3 cycles); heating line alone:"
          f" {np.mean(pred)*100:.1f} %; a term exp(-V/9 V) would add {(1-np.exp(-1/9))*100:.1f} %")
    # exponent alpha of R = R0 exp(-(V/Vc)^alpha): slope of ln y against ln V in voltage windows
    alpha = {}
    for lo, hi in ((0.5, 1.2), (0.8, 2.0), (0.5, 2.0), (2.0, 2.6)):
        m = (V > lo) & (V < hi) & (y > 0.005)
        a, b, sa, sb, *_ = c.linfit(np.log(V[m]), np.log(y[m]))
        alpha[f"{lo}-{hi}"] = dict(alpha=float(b), s=float(sb), n=int(m.sum()))
        print(f"     alpha (ln(-ln(R/R0)) against ln V, {lo}-{hi} V): {b:.2f} +- {sb:.2f}  (n = {m.sum()})")
    res["alpha"] = alpha
    # Poole-Frenkel plot: ln(I/V) against sqrt(V): slope and what it would mean for a 30 nm gap
    m = (V > 0.5)
    a, b, sa, sb, cab, rms, _ = c.linfit(np.sqrt(V[m]), -np.log(R[m]))
    q, eps0, kT = 1.602177e-19, 8.854188e-12, 1.380649e-23 * (res["summary"]["T_amb_mean"] + T0C)
    eps_d = q / (np.pi * eps0) * (q / (kT * b)) ** 2            # eps_r * d  (m) from the PF slope
    E_set = pset.mean() and np.mean([o["Vset"] for o in res["loops"]]) / 30e-9
    res["poole_frenkel"] = dict(slope_per_sqrtV=float(b), s_slope=float(sb), rms=float(rms), eps_r_times_d_m=float(eps_d),
                                eps_r_for_30nm=float(eps_d / 30e-9), d_for_eps36_m=float(eps_d / 36.0),
                                E_set_V_per_m=float(E_set),
                                pf_lowering_eV_eps36=float(np.sqrt(q * E_set / (np.pi * eps0 * 36.0))),
                                lnG_rise_observed=float(-np.log(np.mean([o["Rset"] / o["R0"] for o in res["loops"]]))))
    pf = res["poole_frenkel"]
    print(f"  Poole-Frenkel plot (ln(I/V) against sqrt(V), V > 0.5 V): slope = {b:.3f} +- {sb:.3f} V^-1/2, rms {rms*100:.1f} %;"
          f" slope = (q/kT) sqrt(q/(pi eps0 eps_r d)) -> eps_r d = {eps_d*1e6:.1f} um: eps_r = {pf['eps_r_for_30nm']:.0f} for d = 30 nm,"
          f" or d = {pf['d_for_eps36_m']*1e6:.2f} um for eps_r = 36")
    print(f"     field at the set if all of V_set dropped over 30 nm: {E_set/1e8:.2f} MV/cm; PF barrier lowering for eps_r = 36:"
          f" {pf['pf_lowering_eV_eps36']*1e3:.0f} meV = {pf['pf_lowering_eV_eps36']/(kT/q):.1f} kT -> ln G should rise by that much;"
          f" observed rise of ln G up to the set: {pf['lnG_rise_observed']:.2f}")

    # lumped electro-thermal model (one temperature): ln R = ln R_cal(T_amb + Rth P) + ln s - V/Vc
    # (each cycle is normalised with its own low-bias resistance R0; "lns" absorbs a common error of R0)
    Tamb0 = res["summary"]["T_amb_mean"]
    lnRamb = float(np.log(R_of_T(Tamb0)))

    def model_lnR(p, Vv, Pp, use_field=True, use_heat=True):
        lns, Rth, invVc = p
        Tm = Tamb0 + (Rth * Pp if use_heat else 0.0)
        return np.log(R_of_T(Tm)) - lnRamb + lns - (invVc * Vv if use_field else 0.0)
    fits = {}
    mfit = P < 0.8 * pset[1:].mean()
    lnR = np.log(R)
    for lab, uf, uh in (("thermal only", False, True), ("field only", True, False), ("thermal + field", True, True)):
        f = least_squares(lambda p: model_lnR(p, V[mfit], P[mfit], uf, uh) + y[mfit], x0=[0.0, 6e4, 0.02])
        r = f.fun
        J = f.jac
        act = [0] + ([1] if uh else []) + ([2] if uf else [])
        cov = np.linalg.inv(J[:, act].T @ J[:, act]) * np.sum(r ** 2) / (len(r) - len(act))
        sd = dict(zip(act, np.sqrt(np.diag(cov))))
        fits[lab] = dict(lns=float(f.x[0]), Rth=float(f.x[1]) if uh else 0.0, s_Rth=float(sd.get(1, 0.0)),
                         invVc=float(f.x[2]) if uf else 0.0, s_invVc=float(sd.get(2, 0.0)),
                         rms=float(np.sqrt(np.mean(r ** 2))), n=int(len(r)), npar=len(act))
        ff = fits[lab]
        txt = f"     {lab:16s}: rms = {ff['rms']*100:.2f} %"
        if uh:
            txt += f", Rth = {ff['Rth']/1e3:.1f} +- {ff['s_Rth']/1e3:.1f} K/mW"
        if uf:
            txt += f", 1/Vc = {ff['invVc']:.4f} +- {ff['s_invVc']:.4f} 1/V" + (f" (Vc = {1/ff['invVc']:.0f} V)" if ff["invVc"] > 0 else " (negative: no field term)")
        print(txt)
    res["lumped_fits"] = fits
    tf = fits["thermal + field"]
    # a field term can only lower R (1/Vc >= 0): bounded one-sided limit, max(fit, 0) + 1.645 sigma; the
    # systematic shift from the current offset (below) is added linearly afterwards
    lim = max(tf["invVc"], 0.0) + 1.645 * tf["s_invVc"]
    res["invVc_limit_stat"] = float(lim)
    print(f"     one-sided 95 % limit (statistical): 1/Vc < {lim:.4f} 1/V, i.e. Vc > {1/lim:.0f} V"
          f"  (Posa 2023: Vc = 8-9.5 V at 30-50 C)")
    # the same with the current offset shifted by +-0.1 uA (systematic of the low-bias points)
    vc_sys = []
    for dI in (-0.1e-6, 0.1e-6):
        Vs, Rs_, Ps = [], [], []
        for n, L in enumerate(loops[1:]):
            Vv, Ii = L["V"], L["I"] + dI
            Vs.append(Vv); Rs_.append(Vv / Ii); Ps.append(Vv * Ii)
        Vs, Rs_, Ps = map(np.concatenate, (Vs, Rs_, Ps))
        mm = Ps < 0.8 * pset[1:].mean()
        R0s = []
        for L in loops[1:]:
            Vl, Il, _, _ = c.hrs_up(L, vmin=0.10)
            R0s.append(np.full(len(L["V"]), np.median((Vl / (Il + dI))[Vl < 0.5])))
        ys = -np.log(Rs_ / np.concatenate(R0s))
        f = least_squares(lambda p: model_lnR(p, Vs[mm], Ps[mm]) + ys[mm], x0=[0.0, 6e4, 0.02])
        vc_sys.append((dI * 1e6, float(f.x[1]), float(f.x[2])))
        print(f"     I0 shifted by {dI*1e6:+.1f} uA: Rth = {f.x[1]/1e3:.1f} K/mW, 1/Vc = {f.x[2]:.4f} 1/V")
    res["lumped_I0_sys"] = vc_sys
    lim_tot = lim + max(0.0, max(v[2] for v in vc_sys) - tf["invVc"])
    res["invVc_limit_total"] = float(lim_tot)
    res["Vc_lower_limit_95"] = float(1.0 / lim_tot)
    print(f"     with the offset systematic: 1/Vc < {lim_tot:.4f} 1/V, Vc > {1/lim_tot:.0f} V")

    # ------------------------------------------------------------ 4. non-uniform heating: two-resistor models
    Tamb = res["summary"]["T_amb_mean"]
    a_ref = float(R_of_T(Tamb))
    RS = c.RS

    def a_of_T(Th):                    # R(T)/R(T_amb) from the measured heating branch (through the transition)
        return R_of_T(Th) / a_ref
    R0vec = np.array([R0c[int(k)] for k in nn])
    Vsets = np.array([res["loops"][k]["Vset"] for k in (1, 2, 3)])
    R0sets = np.array([R0c[k] for k in (1, 2, 3)])
    R0bar = float(R0sets.mean())

    # (C) the one-temperature model carried to its instability.  Steady states, parametrised by T:
    #     P = (T - T_amb)/theta, R = R0 a(T), V = sqrt(P R), I = sqrt(P/R);  the sweep follows them until the drive
    #     voltage V + I RS has its first maximum (no steady state beyond it: thermal runaway = the set)
    def s_curve(theta_fun, n=4000, Tmax=63.0):
        """theta_fun(P) -> R/R0 ; returns arrays P, V, I, R for increasing P"""
        Pp = np.linspace(1e-7, 1.2e-3, n)
        Rr = R0bar * theta_fun(Pp)
        return Pp, np.sqrt(Pp * Rr), np.sqrt(Pp / Rr), Rr

    def set_point(Pp, Vv, Ii, Rr):
        """last steady state of the up-sweep: the maximum of the drive voltage before it falls by more than 0.3 %
        (the margin makes the search blind to residual kinks of the interpolated calibration curve)"""
        Vd = Vv + Ii * RS
        run = np.maximum.accumulate(Vd)
        k = np.where(Vd < 0.997 * run)[0]
        k = int(np.argmax(Vd[:k[0]])) if len(k) else len(Vd) - 1
        return dict(P=float(Pp[k]), V=float(Vv[k]), I=float(Ii[k]), R=float(Rr[k]), Vdrive=float(Vd[k]))
    th1 = fits["thermal only"]["Rth"]
    uni = set_point(*s_curve(lambda Pp: a_of_T(Tamb + th1 * Pp)))
    uni["T"] = float(Tamb + th1 * uni["P"])
    uni["theta"] = float(th1)
    res["uniform_runaway"] = uni
    Vset_m, Pset_m = float(np.mean([o["Vset"] for o in res["loops"]])), float(pset.mean())
    print(f"  (C) one-temperature model (theta = {th1/1e3:.1f} K/mW, measured R(T), R_S = 2170 Ohm): last steady state at"
          f" V = {uni['V']:.2f} V, I = {uni['I']*1e6:.0f} uA, P = {uni['P']*1e6:.0f} uW, T = {uni['T']:.1f} C, R = {uni['R']/1e3:.1f} k"
          f"  | measured: V_set = {Vset_m:.2f} V, P_set = {Pset_m*1e6:.0f} uW  -> model/measured: V {uni['V']/Vset_m:.2f}, P {uni['P']/Pset_m:.2f}")

    # (A) series model: hot part f R0 a(T_h) heated by its own power, T_h = T_amb + theta_h I^2 R_h; rest cold
    Tgrid = np.linspace(Tamb, 60.0, 176)
    a_grid = a_of_T(Tgrid)

    def two_res_R(Vv, R0_, f_, th):
        Vv, R0_ = np.asarray(Vv, float), np.broadcast_to(np.asarray(R0_, float), np.shape(Vv))
        Rh = f_ * R0_[:, None] * a_grid[None, :]
        g = Tgrid[None, :] - Tamb - th * Vv[:, None] ** 2 * Rh / ((1 - f_) * R0_[:, None] + Rh) ** 2
        sign = g[:, :-1] * g[:, 1:] <= 0
        has = sign.any(axis=1)
        k = np.argmax(sign, axis=1)
        r = np.arange(len(Vv))
        Th = Tgrid[k] - g[r, k] * (Tgrid[k + 1] - Tgrid[k]) / np.where(g[r, k + 1] != g[r, k], g[r, k + 1] - g[r, k], 1.0)
        Th = np.where(has, Th, 60.0)
        Th = np.where(g[:, 0] >= 0, Tamb, Th)
        return (1 - f_) * R0_ + f_ * R0_ * a_of_T(Th), Th
    prof = []
    for f_ in (1.0, 0.8, 0.6, 0.5, 0.4, 0.3):
        ths = np.geomspace(2e4, 4e6, 160)
        rms = np.array([np.sqrt(np.mean((np.log(two_res_R(V, R0vec, f_, th)[0]) - lnR) ** 2)) for th in ths])
        j = int(np.argmin(rms))
        Th_set = two_res_R(Vsets, R0sets, f_, ths[j])[1]
        prof.append(dict(f=f_, theta_h=float(ths[j]), rms=float(rms[j]), Th_set=float(np.mean(Th_set))))
        print(f"  (A) self-heated hot part + cold rest, f = {f_:.2f}: theta_h = {ths[j]/1e3:.0f} K/mW, rms = {rms[j]*100:.2f} %,"
              f" hot-part temperature at V_set = {np.mean(Th_set):.1f} C")
    res["two_resistor_A"] = prof

    # (B) two-temperature model: both parts are heated in proportion to the TOTAL power (fixed shape of the
    #     temperature field), with different thermal resistances:  R/R0 = w a(T_amb + th_h P) + (1-w) a(T_amb + th_c P)
    def modelB(p, Pp):
        w, th_h, th_c = p
        return w * a_of_T(Tamb + th_h * Pp) + (1 - w) * a_of_T(Tamb + th_c * Pp)
    bestB = None
    for w0 in (0.1, 0.2, 0.35, 0.5):
        for thh0 in (1.0e5, 1.3e5, 1.8e5):
            ft = least_squares(lambda p: np.log(modelB(p, P)) + y, x0=[w0, thh0, 4.5e4],
                               bounds=([0.02, 6e4, 0.0], [0.98, 4e5, 6e4]), x_scale=[0.1, 1e5, 1e4])
            if bestB is None or ft.cost < bestB.cost:
                bestB = ft
    w, th_h, th_c = bestB.x
    rmsB = float(np.sqrt(np.mean(bestB.fun ** 2)))
    rms_uni_all = float(np.sqrt(np.mean((np.log(a_of_T(Tamb + th1 * P)) + y) ** 2)))
    # profile over th_h: how well do the data fix the hot-spot temperature?
    profB = []
    for thh in np.array([0.8, 1.0, 1.2, 1.35, 1.5, 1.7, 2.0, 2.5]) * 1e5:
        ft = least_squares(lambda p: np.log(modelB([p[0], thh, p[1]], P)) + y, x0=[0.3, 4.5e4],
                           bounds=([0.02, 0.0], [0.98, 6e4]), x_scale=[0.1, 1e4])
        profB.append(dict(theta_h=float(thh), w=float(ft.x[0]), theta_c=float(ft.x[1]),
                          rms=float(np.sqrt(np.mean(ft.fun ** 2))), T_hot_set=float(Tamb + thh * pset[1:].mean())))
    # the point where the hot part reaches T_IMT (60.7 C), and the size of the resistance step it can cause:
    # resistance of the hot part at the onset of its transition (56 C) relative to the whole device
    P_hot = (T_IMT_HEAT - Tamb) / th_h
    R_hot = R0bar * float(modelB(bestB.x, np.array([P_hot]))[0])
    P_on = (56.0 - Tamb) / th_h
    share = float(w * a_of_T(56.0) / modelB(bestB.x, np.array([P_on]))[0])
    res["two_temperature_B"] = dict(w=float(w), theta_h=float(th_h), theta_c=float(th_c), rms=rmsB, rms_uniform=rms_uni_all,
                                    mean_theta=float(w * th_h + (1 - w) * th_c),
                                    T_hot_at_Pset=float(Tamb + th_h * pset[1:].mean()),
                                    T_cold_at_Pset=float(Tamb + th_c * pset[1:].mean()),
                                    P_hot_reaches_TIMT=float(P_hot), V_hot_reaches_TIMT=float(np.sqrt(P_hot * R_hot)),
                                    hot_share_of_R_at_onset=share, profile=profB)
    print(f"  (B) two-temperature model, whole HRS branch of cycles 1-3: w = {w:.2f}, theta_hot = {th_h/1e3:.0f} K/mW,"
          f" theta_cold = {th_c/1e3:.0f} K/mW (weighted mean {(w*th_h+(1-w)*th_c)/1e3:.0f}); rms = {rmsB*100:.2f} %"
          f" (one temperature on the same points: {rms_uni_all*100:.2f} %)")
    print(f"      at P_set (cycles 1-3: {pset[1:].mean()*1e6:.0f} uW): T_hot = {Tamb + th_h*pset[1:].mean():.1f} C,"
          f" T_cold = {Tamb + th_c*pset[1:].mean():.1f} C;  hot part reaches 60.7 C at P = {P_hot*1e6:.0f} uW, V = {np.sqrt(P_hot*R_hot):.2f} V;"
          f" at the onset of its transition (56 C) the hot part holds {share*100:.0f} % of the device resistance")
    for q in profB:
        print(f"      profile: theta_hot = {q['theta_h']/1e3:.0f} K/mW -> w = {q['w']:.2f}, theta_cold = {q['theta_c']/1e3:.0f},"
              f" rms = {q['rms']*100:.2f} %, T_hot at P_set = {q['T_hot_set']:.1f} C")
    # [checker, 25 Nov] is the T_IMT crossing a prediction?  Refit B WITHOUT the pre-set upturn (P < 0.8 P_set)
    mB = P < 0.8 * pset[1:].mean()
    bestB8 = None
    for w0 in (0.1, 0.2, 0.35, 0.5):
        for thh0 in (1.0e5, 1.3e5, 1.8e5):
            ft = least_squares(lambda p: np.log(modelB(p, P[mB])) + y[mB], x0=[w0, thh0, 4.5e4],
                               bounds=([0.02, 6e4, 0.0], [0.98, 4e5, 6e4]), x_scale=[0.1, 1e5, 1e4])
            if bestB8 is None or ft.cost < bestB8.cost:
                bestB8 = ft
    w8, thh8, thc8 = bestB8.x
    P_hot8 = (T_IMT_HEAT - Tamb) / thh8
    R_hot8 = R0bar * float(modelB(bestB8.x, np.array([P_hot8]))[0])
    prof8 = []
    for thh in np.array([0.8, 1.0, 1.35, 1.6, 2.0, 2.5]) * 1e5:
        ft = least_squares(lambda p: np.log(modelB([p[0], thh, p[1]], P[mB])) + y[mB], x0=[0.3, 4.5e4],
                           bounds=([0.02, 0.0], [0.98, 6e4]), x_scale=[0.1, 1e4])
        prof8.append((thh, float(ft.x[0]), float(np.sqrt(np.mean(ft.fun ** 2)))))
    rms_uni8 = float(np.sqrt(np.mean((np.log(a_of_T(Tamb + th1 * P[mB])) + y[mB]) ** 2)))
    res["two_temperature_B"]["refit_below_0p8Pset"] = dict(
        w=float(w8), theta_h=float(thh8), theta_c=float(thc8), rms=float(np.sqrt(np.mean(bestB8.fun ** 2))),
        rms_uniform=rms_uni8, P_hot_reaches_TIMT=float(P_hot8), V_hot_reaches_TIMT=float(np.sqrt(P_hot8 * R_hot8)),
        profile=[dict(theta_h=float(a), w=b, rms=r) for a, b, r in prof8])
    print(f"  [checker] (B) refitted on P < 0.8 P_set only (upturn excluded): w = {w8:.2f}, theta_hot = {thh8/1e3:.0f} K/mW,"
          f" theta_cold = {thc8/1e3:.0f} K/mW, rms = {np.sqrt(np.mean(bestB8.fun**2))*100:.2f} % (one temperature: {rms_uni8*100:.2f} %);"
          f" hot part would reach 60.7 C at P = {P_hot8*1e6:.0f} uW, V = {np.sqrt(P_hot8*R_hot8):.2f} V")
    for a, b, r in prof8:
        print(f"      [checker] profile below 0.8 P_set: theta_hot = {a/1e3:.0f} K/mW -> w = {b:.2f}, rms = {r*100:.3f} %")

    # ------------------------------------------------------------ 5. the non-switching devices
    print("  non-switching devices: slope of -ln(R/R0) against P (R0 = median for 0.3 < V < 1 V)")
    others = {}
    k5 = res["scaling"]["P_P<0.8Pset"]["k"]
    for key in ("r1c1", "r1c2", "r1c3", "r3c2"):
        d = c.load_iv(f"task_2_measurement/task_2_switch_sweep_{key}.txt")
        up = np.arange(len(d)) <= np.argmax(d[:, 1])
        Vv, Ii = d[up, 4], d[up, 5] - I0
        m = Vv > 0.3
        Vv, Ii = Vv[m], Ii[m]
        Rr, Pp = Vv / Ii, Vv * Ii
        # straight line ln R = a - k P fitted for V > 1 V (the low-bias points are noisier)
        mm = Vv > 1.0
        a, b, sa, sb, *_ = c.linfit(Pp[mm], np.log(Rr[mm]))
        # the same with a term linear in V allowed
        A = np.vstack([np.ones(mm.sum()), Pp[mm], Vv[mm]]).T
        pp, *_ = np.linalg.lstsq(A, np.log(Rr[mm]), rcond=None)
        others[key] = dict(R0=float(np.exp(a)), k_per_W=float(-b), s_k=float(sb), Pmax=float(Pp.max()),
                           ratio_to_r5c5=float(-b / k5), k_withV=float(-pp[1]), invVc_withV=float(-pp[2]),
                           Rth_equiv=float(-b / tcr), Pmax_rise_K=float(-b / tcr * Pp.max()))
        print(f"     {key.upper()}: R0 = {np.exp(a)/1e3:.1f} kOhm, k = {-b:.0f} +- {sb:.0f} 1/W = {(-b/k5)*100:.0f} % of R5C5"
              f" -> Rth_eff = {-b/tcr/1e3:.1f} K/mW (same dlnR/dT assumed); P at 4 V = {Pp.max()*1e6:.0f} uW ->"
              f" rise {(-b/tcr)*Pp.max():.1f} K;  [with a V term: k = {-pp[1]:.0f} 1/W, 1/Vc = {-pp[2]:.4f} 1/V]")
    res["others"] = others
    res["k_r5c5_per_W"] = float(k5)
    c.dump("thermometer", res)

    # ------------------------------------------------------------ figure 2: thermometer
    cols = (c.GREY, c.BLUE, c.ORANGE, c.GREEN)
    mks = ("x", "o", "s", "^")
    fig, axs = plt.subplots(1, 2, figsize=(c.W, 3.8))
    ax = axs[0]
    for L, col, mk, lab in zip(loops, cols, mks, ("loop 1", "cycle 1", "cycle 2", "cycle 3")):
        ax.plot(L["V"][L["ok"]], L["R"][L["ok"]] / 1e3, mk, color=col, ms=3.0, mfc="none", mew=0.7, label=lab)
        if L["name"] == "first loop":
            ax.plot(L["V"][~L["ok"]], L["R"][~L["ok"]] / 1e3, "+", color=c.GREY, ms=4.5, mew=0.9)
    ax.set_xlabel(r"$V_\mathrm{bias}$  (V)"); ax.set_ylabel(r"$R$  (k$\Omega$)")
    ax.set_xlim(0.25, 3.0); ax.set_ylim(20, 56); ax.set_xticks([0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    r_ax = ax.secondary_yaxis("right", functions=(lambda r: T_interp(np.maximum(r, 1e-3) * 1e3), lambda t_: R_of_T(t_) / 1e3))
    r_ax.set_ylabel(r"$T_\mathrm{eff}$ ($^\circ$C)")
    r_ax.set_yticks([26, 30, 35, 40, 45, 50])
    ax.legend(loc="lower left", markerscale=1.6)
    c.tag(ax, "a")

    ax = axs[1]
    for L, col, mk in zip(loops, cols, mks):
        ax.plot(L["P"][L["ok"]] * 1e6, L["Te"][L["ok"]], mk, color=col, ms=3.0, mfc="none", mew=0.7)
    pp = np.linspace(0, 300, 10)
    ax.plot(pp, summ["T_amb_mean"] + summ["Rth_mean"] * pp * 1e-6, "-", color="k", lw=1.8)
    ax.plot(pp, summ["T_amb_mean"] + summ["theta_max"] * pp * 1e-6, "--", color=c.RED, lw=1.5)
    ax.text(150, 30.5, f"{summ['Rth_mean']/1e3:.0f} K/mW", color="k")
    ax.text(118, 48.5, f"{summ['theta_max']/1e3:.0f} K/mW", color=c.RED, ha="right")
    ax.axhline(T_IMT_HEAT, color=c.RED, lw=1.2, ls=":")
    ax.text(4, T_IMT_HEAT + 0.7, r"$T_\mathrm{IMT}$", color=c.RED)
    ax.axvspan(pset.min() * 1e6, pset.max() * 1e6, color=c.GREY, alpha=0.18, lw=0)
    ax.text(pset.mean() * 1e6, 50.5, r"$P_\mathrm{set}$", ha="center")
    ax.set_xlim(0, 300); ax.set_ylim(24, 65); ax.set_xticks([0, 100, 200, 300])
    ax.set_xlabel(r"$P = V_\mathrm{bias} I$  ($\mu$W)")
    ax.set_ylabel(r"$T_\mathrm{eff}$  ($^\circ$C)")
    c.tag(ax, "b")
    fig.tight_layout(w_pad=0.8)
    c.save(fig, "G2a_fig2_thermometer")

    # ------------------------------------------------------------ figure 3: which variable?
    fig, axs = plt.subplots(1, 3, figsize=(c.W, 3.1), sharey=True)
    xs = ((P * 1e6, r"$P$  ($\mu$W)", "P", r"$\propto P$" + "\n(heating)", [0, 100, 200]),
          (V, r"$V_\mathrm{bias}$  (V)", "V", r"$\propto V$" + "\n(Zener-like)", [0, 1, 2, 3]),
          (np.sqrt(V), r"$\sqrt{V_\mathrm{bias}}$  (V$^{1/2}$)", "sqrtV", r"$\propto \sqrt{V}$" + "\n(Poole-Frenkel)", [0, 0.5, 1.0, 1.5]))
    for ax, (x, xl, key, ttl, tk), let in zip(axs, xs, "abc"):
        for k, col, mk in zip((1, 2, 3), cols[1:], mks[1:]):
            m = nn == k
            ax.plot(x[m], y[m], mk, color=col, ms=2.8, mfc="none", mew=0.7)
        kk = scal[f"{key}_P<0.8Pset"]["k"] * (1e-6 if key == "P" else 1.0)
        xx = np.linspace(0, x.max(), 20)
        ax.plot(xx, kk * xx, "-", color="k", lw=1.6)
        ax.set_xlabel(xl)
        ax.set_ylim(-0.02, 0.62)
        ax.set_xlim(0, None); ax.set_xticks(tk)
        ax.text(0.06, 0.95, ttl + f"\nrms {scal[key + '_P<0.8Pset']['rms']*100:.1f} %", transform=ax.transAxes, va="top")
        c.tag(ax, let, x=0.0)
    axs[0].set_ylabel(r"$-\ln(R/R_0)$")
    fig.tight_layout(w_pad=0.6)
    c.save(fig, "G2a_fig3_mechanism")

if __name__ == "__main__":
    main()
