"""
g2a_03_lrs_vset.py : (a) the low resistance state of R5C5 as a metallic filament, (b) the holding power at the
reset compared with the power that keeps a region at the transition temperature, (c) the predicted dependence
of the set voltage on the stage temperature.

Models (assumptions are stated in the chapter)
  LRS filament: a metallic strip of conductance G bridges the gap; keeping it metallic costs a power
      P = P_edge + b G        (b G: loss through the area of the strip, P_edge: loss through its ends/edges)
      with P = V_f^2 G and V_f = V_bias - I R_lead.   For P_edge = 0 the voltage is constant, V_f = sqrt(b).
      On the down-sweep the reset comes where the load line V_drive = V + I R_S becomes tangent to V(I).
  V_set(T0): electro-thermal instability of the one-temperature and of the two-temperature model of g2a_02,
      with the measured R(T) and R_S = 2170 Ohm; and the closed estimate
      V_set = sqrt((T_IMT - T0) R_set(T0) / theta_max).
Output: figures/G2a/G2a_fig4_lrs and G2a_fig5_vset_T0 (pdf, png), results/lrs_vset.json
Run:    python g2a_03_lrs_vset.py   (after g2a_01 and g2a_02; from any folder)
"""
import numpy as np
import matplotlib.pyplot as plt

import g2a_common as c
from g2a_common import RS
import g2a_02_thermometer as th

T_IMT_HEAT, T_IMT_COOL = th.T_IMT_HEAT, th.T_IMT_COOL
R_METAL = 60.0          # Ohm: whole circuit with the film metallic (R(T) run), upper bound of the lead resistance


def main():
    arr = c.load_result("arrhenius")
    tm = c.load_result("thermometer")
    T_interp, T_arr, R_of_T = th.make_thermometer(arr)
    Tamb = tm["summary"]["T_amb_mean"]
    loops = c.r5c5_loops()
    res = {}
    print("LOW RESISTANCE STATE OF R5C5")
    Vl, Il, nl, up = [], [], [], []
    rows = []
    for n, L in enumerate(loops):
        d = L["d"]
        k = np.arange(L["i_set"] + 1, L["i_res"] + 1)
        k = k[d[k, 4] > 0.1]                       # drops a point averaged across a jump
        Vl.append(d[k, 4]); Il.append(d[k, 5]); nl.append(np.full(len(k), n))
        up.append(k <= np.argmax(d[:, 1]))
        s, r = L["i_set"], L["i_res"]
        rows.append(dict(name=L["name"], Vset=d[s, 4], Iset=d[s, 5] - c.I0, Pset=d[s, 4] * (d[s, 5] - c.I0),
                         Vreset=d[r, 4], Ireset=d[r, 5], Preset=d[r, 4] * d[r, 5], Rreset=d[r, 4] / d[r, 5],
                         V_after_set=d[s + 1, 4], I_after_set=d[s + 1, 5], P_after_set=d[s + 1, 4] * d[s + 1, 5],
                         Imax=d[k, 5].max(), V_at_Imax=d[k, 4][np.argmax(d[k, 5])],
                         P_at_Imax=(d[k, 4] * d[k, 5]).max(), Vdrive_reset=d[r, 1]))
        o = rows[-1]
        print(f"  {o['name']}: set {o['Vset']:.3f} V, {o['Iset']*1e6:.1f} uA, {o['Pset']*1e6:.0f} uW -> LRS {o['V_after_set']:.3f} V,"
              f" {o['I_after_set']*1e3:.3f} mA, {o['P_after_set']*1e6:.0f} uW | top of the sweep {o['V_at_Imax']:.3f} V,"
              f" {o['Imax']*1e3:.3f} mA, {o['P_at_Imax']*1e6:.0f} uW | reset {o['Vreset']:.3f} V, {o['Ireset']*1e3:.3f} mA,"
              f" {o['Preset']*1e6:.0f} uW, {o['Rreset']:.0f} Ohm")
    res["loops"] = rows
    V, I, nn, up = map(np.concatenate, (Vl, Il, nl, up))
    G, P = I / V, V * I
    # constant voltage? exponent of G ~ I^n and the spread of V
    a, b, sa, sb, *_ = c.linfit(np.log(I), np.log(G))
    hi = I > 1.2e-3
    res["G_exponent"] = dict(n=float(b), s=float(sb))
    res["V_plateau"] = dict(mean=float(V[hi].mean()), std=float(V[hi].std(ddof=1)), n=int(hi.sum()),
                            Vmin=float(V.min()), Vmax=float(V.max()), Imin=float(I.min()), Imax=float(I.max()),
                            Rmin=float((V / I).min()), Rmax=float((V / I).max()))
    a2, b2, sa2, sb2, *_ = c.linfit(I[hi], V[hi])
    res["dVdI_plateau_Ohm"] = dict(value=float(b2), s=float(sb2))
    print(f"  all LRS points (n = {len(V)}): I = {I.min()*1e3:.2f} .. {I.max()*1e3:.2f} mA, V_bias = {V.min():.3f} .. {V.max():.3f} V,"
          f" R = {(V/I).min():.0f} .. {(V/I).max():.0f} Ohm")
    print(f"  G ~ I^n: n = {b:.3f} +- {sb:.3f} (n = 1 is a constant voltage; n > 1 a voltage that falls with current)")
    print(f"  plateau I > 1.2 mA: V_bias = {V[hi].mean()*1e3:.1f} +- {V[hi].std(ddof=1)*1e3:.1f} mV (n = {hi.sum()}),"
          f" dV/dI = {b2:.1f} +- {sb2:.1f} Ohm")
    # hysteresis inside the LRS (up-sweep against down-sweep at the same current)?
    for n in range(4):
        m = nn == n
        if (m & up).sum() > 3 and (m & ~up).sum() > 3:
            o1, o2 = np.argsort(I[m & up]), np.argsort(I[m & ~up])
            Ic = np.linspace(max(I[m & up].min(), I[m & ~up].min()), min(I[m & up].max(), I[m & ~up].max()), 20)
            dv = np.interp(Ic, I[m & up][o1], V[m & up][o1]) - np.interp(Ic, I[m & ~up][o2], V[m & ~up][o2])
            print(f"     {loops[n]['name']}: V(up) - V(down) at equal current = {dv.mean()*1e3:.1f} +- {dv.std()*1e3:.1f} mV")

    # filament model P = P_edge + b G, with V_f = V - I R_lead, for R_lead = 0 and 60 Ohm
    fil = {}
    for Rl in (0.0, 30.0, R_METAL):
        Vf = V - I * Rl
        Gf, Pf = I / Vf, Vf * I
        mfit = I > 0.9e-3                       # fit above 0.9 mA only: the reset region is then a prediction
        a, b, sa, sb, cab, rms, _ = c.linfit(Gf[mfit], Pf[mfit])
        af, bf, saf, sbf, *_ = c.linfit(Gf, Pf)
        # model curve V(I) = lead drop + root of I V^2 - a V - b I = 0, and the tangency with the load line
        Ii = np.linspace(0.2e-3, 1.9e-3, 3000)
        Vm = (a + np.sqrt(a ** 2 + 4 * b * Ii ** 2)) / (2 * Ii) + Ii * Rl
        Vd = Vm + Ii * RS
        k = int(np.argmin(Vd))                  # minimum of the drive voltage along the branch = reset point
        fil[f"{Rl:.0f}"] = dict(R_lead=Rl, P_edge=float(a), s_P_edge=float(sa), b=float(b), s_b=float(sb),
                                V_inf=float(np.sqrt(b)), s_V_inf=float(sb / (2 * np.sqrt(b))), rms_W=float(rms),
                                P_edge_allpts=float(af), V_inf_allpts=float(np.sqrt(bf)),
                                I_reset_model=float(Ii[k]), V_reset_model=float(Vm[k]), Vdrive_reset_model=float(Vd[k]),
                                P_reset_model=float(Vm[k] * Ii[k]))
        f = fil[f"{Rl:.0f}"]
        print(f"  filament model, R_lead = {Rl:.0f} Ohm (fit I > 0.9 mA): P_edge = {a*1e6:.0f} +- {sa*1e6:.0f} uW,"
              f" V_inf = sqrt(b) = {np.sqrt(b)*1e3:.0f} +- {f['s_V_inf']*1e3:.0f} mV, rms {rms*1e6:.1f} uW;"
              f" predicted reset: I = {Ii[k]*1e3:.2f} mA, V_bias = {Vm[k]:.3f} V, V_drive = {Vd[k]:.2f} V, P = {Vm[k]*Ii[k]*1e6:.0f} uW")
    res["filament"] = fil
    pr = np.array([o["Preset"] for o in rows]); ps = np.array([o["Pset"] for o in rows])
    ir = np.array([o["Ireset"] for o in rows]); vr = np.array([o["Vreset"] for o in rows])
    typ = np.array([0, 1, 3])                   # the three loops with the regular reset (cycle 2 resets early)
    res["reset"] = dict(P_mean3=float(pr[typ].mean()), P_std3=float(pr[typ].std(ddof=1)), P_cycle2=float(pr[2]),
                        I_mean3=float(ir[typ].mean()), V_mean3=float(vr[typ].mean()), Vdrive_mean3=float(np.mean([rows[i]["Vdrive_reset"] for i in typ])),
                        P_set_mean=float(ps.mean()), P_set_std=float(ps.std(ddof=1)),
                        ratio=float(pr[typ].mean() / ps.mean()),
                        P_lead_at_reset=float(R_METAL * ir[typ].mean() ** 2))
    # thermal holding power: (T_MIT(cooling) - T_amb) / theta for the three thermal resistances of g2a_02
    dT_hold, dT_set = T_IMT_COOL - Tamb, T_IMT_HEAT - Tamb
    thetas = dict(mean=tm["summary"]["Rth_mean"], peak_from_Pset=tm["summary"]["theta_max"],
                  hot_modelB=tm["two_temperature_B"]["theta_h"])
    res["holding"] = {k: dict(theta=float(v), P_hold=float(dT_hold / v)) for k, v in thetas.items()}
    res["holding"]["theta_from_reset"] = float(dT_hold / pr[typ].mean())
    res["holding"]["theta_from_reset_leadcorr"] = float(dT_hold / (pr[typ].mean() - R_METAL * ir[typ].mean() ** 2))
    print(f"  reset (first loop, cycles 1 and 3): I = {ir[typ].mean()*1e3:.3f} mA, V = {vr[typ].mean():.3f} V,"
          f" P_reset = {pr[typ].mean()*1e6:.0f} +- {pr[typ].std(ddof=1)*1e6:.0f} uW (cycle 2: {pr[2]*1e6:.0f} uW);"
          f" P_set = {ps.mean()*1e6:.0f} +- {ps.std(ddof=1)*1e6:.0f} uW; P_reset/P_set = {pr[typ].mean()/ps.mean():.2f};"
          f" up to {R_METAL*ir[typ].mean()**2*1e6:.0f} uW of P_reset in the leads (R_lead <= 60 Ohm)")
    print(f"  thermal expectation P_reset/P_set = (T_MIT - T_amb)/(T_IMT - T_amb) = {dT_hold/dT_set:.2f} for an unchanged thermal resistance")
    for k, v in thetas.items():
        print(f"     holding power for theta = {v/1e3:.0f} K/mW ({k}): {dT_hold/v*1e6:.0f} uW")
    print(f"     thermal resistance of the filament from P_reset: {res['holding']['theta_from_reset']/1e3:.0f} K/mW"
          f" ({res['holding']['theta_from_reset_leadcorr']/1e3:.0f} K/mW with 60 Ohm leads)")

    # ---------------------------------------------------------------- V_set against the stage temperature
    print("PREDICTED V_set(T0)")
    R0bar = float(np.mean([o["R0"] for o in tm["loops"][1:]]))
    a_ref = float(R_of_T(Tamb))
    B = tm["two_temperature_B"]
    th1 = tm["lumped_fits"]["thermal only"]["Rth"]
    theta_max = tm["summary"]["theta_max"]
    Vset_meas = float(np.mean([o["Vset"] for o in tm["loops"]]))
    sVset = float(np.std([o["Vset"] for o in tm["loops"]], ddof=1))
    rho = (tm["summary"]["Teff_set_mean"] - Tamb) / (T_IMT_HEAT - Tamb)

    def instab(T0, fun):
        Pp = np.linspace(1e-7, 1.2e-3, 6000)
        Rr = R0bar * fun(T0, Pp)
        Vv, Ii = np.sqrt(Pp * Rr), np.sqrt(Pp / Rr)
        Vd = Vv + Ii * RS                         # same rule as in g2a_02: maximum before a fall of more than 0.3 %
        run = np.maximum.accumulate(Vd)
        k = np.where(Vd < 0.997 * run)[0]
        k = int(np.argmax(Vd[:k[0]])) if len(k) else len(Pp) - 1
        return Vv[k], Pp[k], Ii[k]
    f_uni = lambda T0, Pp: R_of_T(T0 + th1 * Pp) / a_ref
    f_B = lambda T0, Pp: (B["w"] * R_of_T(T0 + B["theta_h"] * Pp) + (1 - B["w"]) * R_of_T(T0 + B["theta_c"] * Pp)) / a_ref
    T0s = np.arange(15.0, 58.1, 1.0)
    # two-temperature model: the set is taken where its hot part reaches T_IMT, P = (T_IMT - T0)/theta_hot
    PB = np.clip(T_IMT_HEAT - T0s, 0, None) / B["theta_h"]
    VB = np.sqrt(PB * R0bar * np.array([f_B(t, np.array([p_]))[0] for t, p_ in zip(T0s, PB)]))
    cur = {"one temperature": np.array([instab(t, f_uni) for t in T0s])[:, 0],
           "two temperatures": VB}
    # closed estimate: the hot spot reaches T_IMT; the mean rise is the fraction rho of the hot-spot rise
    V_closed = np.sqrt(np.clip(T_IMT_HEAT - T0s, 0, None) / theta_max * R0bar * R_of_T(T0s + rho * (T_IMT_HEAT - T0s)) / a_ref)
    # empirical scaling of Posa et al. 2023 (read from their Fig. 2b,d): V_set and P_set fall linearly and
    # extrapolate to zero about 14 K above their T_c (80 C against 66.2 C)
    Tstar = T_IMT_HEAT + (80.0 - 66.22)
    V_emp = Vset_meas * (Tstar - T0s) / (Tstar - Tamb)
    out = {}
    i0 = int(np.argmin(np.abs(T0s - np.round(Tamb))))
    for lab, Vc in (("one temperature", cur["one temperature"]), ("two temperatures", cur["two temperatures"]),
                    ("closed estimate", V_closed), ("empirical (Posa scaling)", V_emp)):
        m = (T0s >= Tamb - 6) & (T0s <= Tamb + 6)
        _, sl, _, ssl, *_ = c.linfit(T0s[m], Vc[m])
        V_at = float(np.interp(Tamb, T0s, Vc))
        out[lab] = dict(V_at_Tamb=V_at, dVdT=float(sl), rel_pct_per_K=float(sl / V_at * 100),
                        dVdT_scaled_to_measured=float(sl / V_at * Vset_meas))
        print(f"  {lab:26s}: V_set({Tamb:.1f} C) = {V_at:.2f} V, dV_set/dT0 = {sl*1e3:.0f} mV/K = {sl/V_at*100:.2f} %/K"
              f" -> {sl/V_at*Vset_meas*1e3:.0f} mV/K at the measured V_set")
    rel = np.array([out[k]["rel_pct_per_K"] for k in out])
    res["vset_T"] = dict(models=out, rel_mean=float(rel.mean()), rel_min=float(rel.min()), rel_max=float(rel.max()),
                         dVdT_mean_mV=float(rel.mean() / 100 * Vset_meas * 1e3),
                         dVdT_min_mV=float(rel.max() / 100 * Vset_meas * 1e3), dVdT_max_mV=float(rel.min() / 100 * Vset_meas * 1e3),
                         Vset_meas=Vset_meas, sVset=sVset, rho=float(rho), Tstar=float(Tstar),
                         posa_slope_V_per_K=-1.71 / (80.0 - 30.4), posa_rel_pct_per_K=-100 / (80.0 - 30.4))
    v = res["vset_T"]
    print(f"  ==> dV_set/dT0 near {Tamb:.0f} C: {v['rel_mean']:.1f} %/K (models span {v['rel_max']:.1f} .. {v['rel_min']:.1f} %/K),"
          f" i.e. {v['dVdT_mean_mV']:.0f} mV/K ({v['dVdT_min_mV']:.0f} .. {v['dVdT_max_mV']:.0f}) for V_set = {Vset_meas:.2f} V")
    print(f"      cycle-to-cycle scatter of V_set = {sVset*1e3:.0f} mV  -> one switching event resolves"
          f" {sVset/abs(v['dVdT_mean_mV']/1e3):.1f} K;  the low-bias resistance ({abs(arr['heating']['tcr25_pct_per_K']):.1f} %/K,"
          f" 0.3 % scatter) resolves {0.3/abs(arr['heating']['tcr25_pct_per_K']):.2f} K")
    print(f"      Posa 2023 (read from Fig. 2b: 1.71 V at 30.4 C, line reaching zero near 80 C): {v['posa_slope_V_per_K']*1e3:.0f} mV/K"
          f" = {v['posa_rel_pct_per_K']:.1f} %/K")
    c.dump("lrs_vset", res)

    # ---------------------------------------------------------------- figure 4: the LRS
    cols = (c.GREY, c.BLUE, c.ORANGE, c.GREEN)
    mks = ("x", "o", "s", "^")
    fig, axs = plt.subplots(1, 2, figsize=(c.W, 3.7))
    ax = axs[0]
    for n, (L, col, mk) in enumerate(zip(loops, cols, mks)):
        m = nn == n
        ax.plot(I[m] * 1e3, V[m] * 1e3, mk, color=col, ms=3.0, mfc="none", mew=0.7)
    f0 = fil["0"]
    Ii = np.linspace(0.3e-3, 1.85e-3, 300)
    Vm = (f0["P_edge"] + np.sqrt(f0["P_edge"] ** 2 + 4 * f0["b"] * Ii ** 2)) / (2 * Ii)
    ax.plot(Ii * 1e3, Vm * 1e3, "--", color=c.GREY, lw=1.4)
    ax.text(0.36, 345, "loss\nmodel", color=c.GREY, ha="left", va="bottom")
    ax.axhline(res["V_plateau"]["mean"] * 1e3, color="k", lw=1.2, ls=":")
    ax.text(1.88, 207, f"plateau {res['V_plateau']['mean']*1e3:.0f} mV", ha="right")
    Ir_, Vr_ = res["reset"]["I_mean3"], res["reset"]["V_mean3"]
    Il_ = np.array([Ir_ - 0.05e-3, Ir_ + 0.012e-3])
    ax.plot(Il_ * 1e3, (Vr_ + (Ir_ - Il_) * RS) * 1e3, "-", color=c.RED, lw=1.6)
    ax.text(0.70, 395, "load line", color=c.RED, ha="left")
    ax.annotate("reset", (Ir_ * 1e3, Vr_ * 1e3), xytext=(0.95, 330), arrowprops=dict(arrowstyle="-", lw=0.8, color="k"))
    ax.set_xlabel(r"$I$  (mA)"); ax.set_ylabel(r"$V_\mathrm{bias}$ in the LRS  (mV)")
    ax.set_xlim(0.3, 1.9); ax.set_ylim(190, 420); ax.set_xticks([0.5, 1.0, 1.5])
    c.tag(ax, "a")

    ax = axs[1]
    for n, (L, col, mk) in enumerate(zip(loops, cols, mks)):
        m = nn == n
        ax.plot(I[m] * 1e3, P[m] * 1e6, mk, color=col, ms=3.0, mfc="none", mew=0.7)
    ax.axhspan((ps.mean() - ps.std(ddof=1)) * 1e6, (ps.mean() + ps.std(ddof=1)) * 1e6, color=c.RED, alpha=0.15, lw=0)
    ax.text(0.34, (ps.mean() + ps.std(ddof=1)) * 1e6 + 10, r"$P_\mathrm{set}$", color=c.RED)
    ph = res["holding"]["mean"]["P_hold"] * 1e6
    ax.axhline(ph, color=c.PURPLE, ls="--", lw=1.4)
    ax.text(0.34, ph + 12, f"hold, {res['holding']['mean']['theta']/1e3:.0f} K/mW", color=c.PURPLE)
    ph = res["holding"]["hot_modelB"]["P_hold"] * 1e6
    ax.axhline(ph, color=c.PURPLE, ls="-.", lw=1.4)
    ax.text(1.88, ph - 48, f"hold, {res['holding']['hot_modelB']['theta']/1e3:.0f} K/mW", color=c.PURPLE, ha="right")
    ax.set_xlabel(r"$I$  (mA)"); ax.set_ylabel(r"$V_\mathrm{bias} I$ in the LRS  ($\mu$W)")
    ax.set_xlim(0.3, 1.9); ax.set_ylim(100, 620); ax.set_xticks([0.5, 1.0, 1.5])
    c.tag(ax, "b")
    fig.tight_layout(w_pad=0.8)
    c.save(fig, "G2a_fig4_lrs")

    # ---------------------------------------------------------------- figure 5: V_set(T0); 5.3 in wide, included at 0.77 text width
    fig, ax = plt.subplots(figsize=(5.3, 3.7))
    ax.plot(T0s, cur["one temperature"], "--", color=c.BLUE, lw=1.8, label="one temperature")
    ax.plot(T0s, cur["two temperatures"], "-", color=c.GREEN, lw=1.8, label="two temperatures")
    ax.plot(T0s, V_closed, "-.", color=c.ORANGE, lw=1.8, label="closed form")
    ax.plot(T0s, V_emp, ":", color=c.GREY, lw=2.0, label="linear law (ref.)")
    ax.errorbar([Tamb], [Vset_meas], yerr=[sVset], xerr=[0.5], fmt="D", color="k", ms=6, capsize=3, label="measured")
    ax.axvline(T_IMT_HEAT, color=c.RED, lw=1.2, ls=":")
    ax.text(T_IMT_HEAT + 0.6, 1.3, r"$T_\mathrm{IMT}$", color=c.RED, rotation=90)
    ax.set_xlabel(r"stage temperature $T_0$  ($^\circ$C)"); ax.set_ylabel(r"predicted $V_\mathrm{set}$  (V)")
    ax.set_xlim(15, 64); ax.set_ylim(0, 3.9)
    ax.legend(loc="upper right", bbox_to_anchor=(0.93, 1.0))
    fig.tight_layout()
    c.save(fig, "G2a_fig5_vset_T0")

if __name__ == "__main__":
    main()
