"""
w2_filament.py : the low resistance state (LRS) of device R5C5 read as a hot metallic filament.

Reads the raw DC data of Task 2 and Task 3 (read only, through the loaders of Research/analysis/G2a/g2a_common.py,
loaded by file path, never edited) and
  1. collects all LRS points of the four loops and the set / reset points,
  2. fits the edge + area heat-loss filament model  V I = P_e + V_inf^2 I / V  (Karpov-type: NDR at low current,
     constant voltage at high current) for lead resistances R_lead = 0, 30, 60 Ohm,
  3. computes the load-line numbers (set landing, reset, oscillator window) for several series resistors,
  4. infers, for an assumed filament temperature step dT = T_IMT,cool - T_amb, the thermal resistance of the
     filament theta = dT / P and its cross-section fraction f = (R_met - R_lead)/(R_LRS - R_lead),
  5. inverts the electrode-sunk (Kohlrausch) limit V_h^2 = 8 kappa rho dT for kappa*rho.
Output: Research/figures/W2/W2_fig_lrs_model.pdf/.png and Research/analysis/W2/results.json
Run:    /Users/killercookie/neuro_venv/bin/python w2_filament.py   (after the G2a scripts have produced results/)
"""
import importlib.util
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G2A = os.path.normpath(os.path.join(HERE, "..", "G2a", "g2a_common.py"))
spec = importlib.util.spec_from_file_location("g2a_common", G2A)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
import matplotlib.pyplot as plt  # noqa: E402  (style already set by g2a_common)

FIGS = os.path.normpath(os.path.join(HERE, "..", "..", "figures", "W2"))
os.makedirs(FIGS, exist_ok=True)

T_COOL = 58.1          # C, R(T) crossing of 1 kOhm on cooling (lab report)
T_HEAT = 60.7
RS = c.RS


def lrs_points():
    V, I, n = [], [], []
    rows = []
    for k, L in enumerate(c.r5c5_loops()):
        d = L["d"]
        idx = np.arange(L["i_set"] + 1, L["i_res"] + 1)
        idx = idx[d[idx, 4] > 0.1]
        V.append(d[idx, 4]); I.append(d[idx, 5]); n.append(np.full(len(idx), k))
        s, r = L["i_set"], L["i_res"]
        rows.append(dict(name=L["name"], Vset=d[s, 4], Iset=d[s, 5] - c.I0, Vdrive_set=d[s, 1],
                         V_land=d[s + 1, 4], I_land=d[s + 1, 5], Vdrive_land=d[s + 1, 1],
                         Vreset=d[r, 4], Ireset=d[r, 5], Vdrive_reset=d[r, 1]))
    return np.concatenate(V), np.concatenate(I), np.concatenate(n), rows


def model_V(I, Pe, Vinf):
    """edge + area loss: V I = Pe + Vinf^2 I / V  ->  V = (Pe + sqrt(Pe^2 + 4 I^2 Vinf^2)) / (2 I)"""
    return (Pe + np.sqrt(Pe ** 2 + 4 * I ** 2 * Vinf ** 2)) / (2 * I)


def fit_model(V, I):
    """linear least squares in P = V I = Pe + b * (I / V), b = Vinf^2"""
    x, y = I / V, V * I
    a, b, sa, sb, *_ = c.linfit(x, y)
    return a, np.sqrt(b), sa, sb / (2 * np.sqrt(b))


def main():
    V, I, n, rows = lrs_points()
    rt = c.load_rt()
    Rmet = float(np.min(rt["R"][rt["T"] > 63]))          # fully metallic resistance of the device (two-wire)
    tm = c.load_result("thermometer")["summary"]
    Tamb = tm["T_amb_mean"]
    dT = T_COOL - Tamb
    res = dict(n_points=int(len(V)), Rmet=Rmet, Tamb=Tamb, dT=dT, loops=rows)
    print(f"LRS points {len(V)}; R_met (T > 63 C) = {Rmet:.1f} Ohm; T_amb = {Tamb:.2f} C; dT = {dT:.1f} K")

    # ---- 2. filament model with lead resistance
    fits = {}
    for Rl in (0.0, 30.0, 60.0):
        Vf = V - I * Rl
        hi = I > 0.9e-3
        Pe, Vinf, sPe, sVinf = fit_model(Vf[hi], I[hi])
        # load-line tangency of the model branch for the series resistor (+ leads): dV/dI = -(RS)
        Ig = np.linspace(0.05e-3, 2e-3, 4000)
        Vm = model_V(Ig, Pe, Vinf)
        slope = np.gradient(Vm, Ig)
        it = int(np.argmin(np.abs(slope + RS)))
        fits[str(int(Rl))] = dict(R_lead=Rl, Pe=Pe, sPe=sPe, Vinf=Vinf, sVinf=sVinf,
                                  I_tangent=float(Ig[it]), V_tangent=float(Vm[it]),
                                  V_reset_corr=float(np.mean([r["Vreset"] - r["Ireset"] * Rl for r in rows if r["name"] != "cycle 2"])),
                                  V_plateau_corr=float(np.mean(Vf[I > 1.2e-3])))
        print(f"  R_lead {Rl:4.0f} Ohm: P_e = {Pe*1e6:.1f} +- {sPe*1e6:.1f} uW, V_inf = {Vinf*1e3:.1f} +- {sVinf*1e3:.1f} mV;"
              f" model tangency with -RS at I = {Ig[it]*1e3:.3f} mA; plateau {fits[str(int(Rl))]['V_plateau_corr']*1e3:.1f} mV,"
              f" V at reset {fits[str(int(Rl))]['V_reset_corr']*1e3:.1f} mV")
    res["fits"] = fits

    # ---- 3. load lines
    good = [r for r in rows if r["name"] != "cycle 2"]
    Vh = float(np.mean(V[I > 1.2e-3]))
    land = [dict(name=r["name"], Vdrive=r["Vdrive_set"], I_pred=(r["Vdrive_set"] - Vh) / RS, I_meas=r["I_land"]) for r in rows]
    for x in land:
        print(f"  set landing {x['name']}: V_drive {x['Vdrive']:.2f} V -> predicted {x['I_pred']*1e3:.3f} mA, measured {x['I_meas']*1e3:.3f} mA")
    Ireset = float(np.mean([r["Ireset"] for r in good])); Vreset = float(np.mean([r["Vreset"] for r in good]))
    Vdr = float(np.mean([r["Vdrive_reset"] for r in good]))
    print(f"  reset: V_drive {Vdr:.3f} V, V {Vreset:.3f} V -> (Vdrive - V)/RS = {(Vdr - Vreset)/RS*1e3:.3f} mA, measured {Ireset*1e3:.3f} mA")
    Vset = 2.79; Iset = float(np.mean([r["Iset"] for r in rows]))
    win = {}
    for R in (2170.0, 4300.0, 4700.0, 10000.0, 22000.0):
        lo, hi_ = Vset + Iset * R, Vreset + Ireset * R
        win[str(int(R))] = dict(V0_min=lo, V0_max=hi_, window=hi_ > lo)
        print(f"  RS = {R/1e3:5.2f} kOhm: oscillation needs {lo:.2f} V < V0 < {hi_:.2f} V  ({'window' if hi_ > lo else 'no window: LRS stable'})")
    Rcrit = (Vset - Vreset) / (Ireset - Iset)
    print(f"  critical RS = (Vset - Vreset)/(Ireset - Iset) = {Rcrit:.0f} Ohm")
    res.update(load_landing=land, reset=dict(Vdrive=Vdr, V=Vreset, I=Ireset, P=Vreset * Ireset), Iset=Iset,
               windows=win, RS_crit=Rcrit, V_plateau=Vh)

    # ---- 4. thermal resistance and cross-section fraction of the filament (inferred)
    P = V * I
    theta0 = dT / P
    th = dict(theta_reset=dT / (Vreset * Ireset), theta_top=dT / P.max(), P_top=float(P.max()),
              theta_reset_lead60=dT / ((Vreset - Ireset * 60) * Ireset),
              theta_top_lead60=dT / float(np.max((V - I * 60) * I)))
    print(f"  theta = dT/P: reset {th['theta_reset']/1e3:.0f} K/mW, top of sweep {th['theta_top']/1e3:.0f} K/mW "
          f"(lead 60 Ohm: {th['theta_reset_lead60']/1e3:.0f} / {th['theta_top_lead60']/1e3:.0f} K/mW)")
    frac = {str(Rl): dict(f_reset=(Rmet - Rl) / (Vreset / Ireset - Rl) if Rmet > Rl else 0.0,
                          f_top=(Rmet - Rl) / (float(np.min(V / I)) - Rl) if Rmet > Rl else 0.0) for Rl in (0.0, 30.0)}
    print(f"  cross-section fraction (R_met - R_lead)/(R - R_lead): lead 0: {frac['0.0']['f_reset']:.2f} at reset, "
          f"{frac['0.0']['f_top']:.2f} at top; lead 30: {frac['30.0']['f_reset']:.2f}, {frac['30.0']['f_top']:.2f}")
    res["theta"] = th; res["fraction"] = frac

    # hemispherical spreading radius r = 1/(2 pi kappa theta), kappa from Posa's FEM parameters (via ch. B8)
    rad = {}
    for k in (0.5, 2.13, 4.0):
        rad[str(k)] = dict(r_reset=1 / (2 * np.pi * k * th["theta_reset"]), r_top=1 / (2 * np.pi * k * th["theta_top"]))
        print(f"  kappa {k} W/mK: hemisphere radius {rad[str(k)]['r_reset']*1e9:.0f} nm at reset, {rad[str(k)]['r_top']*1e9:.0f} nm at top")
    res["radius"] = rad

    # ---- 5. electrode-sunk (Kohlrausch) limit: V_h^2 = 8 kappa rho dT_max
    kr = {}
    for Rl in ("0", "30", "60"):
        v = fits[Rl]["V_plateau_corr"]
        kr[Rl] = v ** 2 / (8 * dT)
    rho = {Rl: kr[Rl] / 3.67 for Rl in kr}
    print(f"  kappa*rho = V^2/(8 dT): " + ", ".join(f"lead {Rl}: {kr[Rl]:.2e} V^2/K (rho = {rho[Rl]*1e2:.2e} Ohm cm at kappa 3.67)" for Rl in kr))
    # substrate-sunk limit for comparison: V^2 = h L^2 rho dT / t  -> h needed
    L, t = 30e-9, 50e-9
    hneed = Vh ** 2 * t / (L ** 2 * rho["0"] * dT)
    ratio = 8 * 3.67 * t / L ** 2     # G_electrode/G_substrate = 8 kappa t / (h L^2) -> equals 1 at h = ratio
    print(f"  substrate-sunk limit would need h = {hneed:.2e} W/m2K with that rho; electrode and substrate paths equal at h = {ratio:.2e}")
    # with rho, width of the metallic strip across the gap: w = rho L / (R t)
    wid = dict(w_met=rho["0"] * L / (Rmet * t), w_reset=rho["0"] * L / ((Vreset / Ireset) * t), w_top=rho["0"] * L / (float(np.min(V / I)) * t))
    print(f"  strip width (L = 30 nm, t = 50 nm, lead 0): full metal {wid['w_met']*1e9:.0f} nm, reset {wid['w_reset']*1e9:.0f} nm, top {wid['w_top']*1e9:.0f} nm")
    # temperature scaling prediction V_h(T0) = V_h * sqrt((T_cool - T0)/(T_cool - Tamb))
    pred = {str(T0): Vh * np.sqrt((T_COOL - T0) / dT) for T0 in (15, 25.9, 35, 45, 55)}
    print("  V_h(T0) prediction: " + ", ".join(f"{k} C: {v*1e3:.0f} mV" for k, v in pred.items()))
    res.update(kappa_rho=kr, rho_kappa367=rho, h_needed=hneed, h_equal=ratio, widths=wid, Vh_T0=pred)

    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(res, f, indent=1, default=float)

    # ---- figure
    fig, axs = plt.subplots(1, 3, figsize=(c.W * 1.45, 4.6), gridspec_kw=dict(width_ratios=[1.25, 1, 1]))
    ax = axs[0]
    cols = [c.BLUE, c.ORANGE, c.GREEN, c.PURPLE]
    names = ["first loop", "cycle 1", "cycle 2", "cycle 3"]
    for k in range(4):
        m = n == k
        ax.plot(I[m] * 1e3, V[m] * 1e3, "o", ms=2.6, color=cols[k], label=f"measured, {names[k]}")
    for Rl, mk in ((30.0, "+"), (60.0, "x")):
        ax.plot(I * 1e3, (V - I * Rl) * 1e3, mk, ms=2.5, color=c.GREY, alpha=0.5,
                label=fr"measured $-\,I\cdot${int(Rl)} $\Omega$ (lead)")
    Ig = np.linspace(0.45e-3, 1.9e-3, 300)
    f0 = fits["0"]
    ax.plot(Ig * 1e3, model_V(Ig, f0["Pe"], f0["Vinf"]) * 1e3, "-", color=c.BLACK, lw=1.4,
            label="filament model (fit $I>0.9$ mA)")
    ax.plot(Ig * 1e3, res["reset"]["P"] / Ig * 1e3, ":", color=c.RED, lw=1.3, label=r"constant power 201 $\mu$W")
    ax.axhline(Vh * 1e3, color=c.GREY, lw=0.8, ls="--")
    # load line through the reset point
    ax.plot(Ig * 1e3, (Vdr - Ig * RS) * 1e3, "-", color=c.RED, lw=0.9, alpha=0.8, label=r"load line $R_\mathrm{S}$ at reset")
    ax.set_xlim(0.45, 1.85); ax.set_ylim(100, 420)
    ax.set_xlabel(r"$I$  (mA)"); ax.set_ylabel(r"$V_\mathrm{bias}$ in the LRS  (mV)")
    h_a, l_a = ax.get_legend_handles_labels()
    c.tag(ax, "a")

    ax = axs[1]
    for Rl, mk, col in ((0.0, "o", c.BLUE), (60.0, "x", c.GREY)):
        Pc = (V - I * Rl) * I
        ax.plot(I * 1e3, dT / Pc / 1e3, mk, ms=2.4, color=col, label=fr"inferred, lead {int(Rl)} $\Omega$")
    for val, lab, ls in ((184, "G3a (LRS)", "-"), (135, r"G2a $\theta_\mathrm{max}$", "--"), (60, "G2a mean (HRS)", ":")):
        ax.axhline(val, color=c.RED, lw=0.9, ls=ls)
        ax.text(0.47, val + 3, lab, ha="left", va="bottom", fontsize=8.5, color=c.RED)
    ax.set_xlim(0.45, 1.85); ax.set_ylim(0, 230)
    ax.set_xlabel(r"$I$  (mA)"); ax.set_ylabel(r"$\theta=\Delta T/P$  (K/mW)")
    ax.legend(fontsize=8.5, loc="lower left")
    c.tag(ax, "b")

    ax = axs[2]
    for Rl, mk, col in ((0.0, "o", c.BLUE), (30.0, "+", c.GREY)):
        f = (Rmet - Rl) / (V / I - Rl)
        ax.plot(I * 1e3, f, mk, ms=2.4, color=col, label=fr"lead {int(Rl)} $\Omega$")
    ax.set_xlim(0.45, 1.85); ax.set_ylim(0, 0.6)
    ax.set_xlabel(r"$I$  (mA)"); ax.set_ylabel(r"$(R_\mathrm{met}-R_\mathrm{lead})/(R-R_\mathrm{lead})$")
    ax.legend(fontsize=8.5, loc="upper left", title="filament fraction", title_fontsize=8.5)
    c.tag(ax, "c")
    fig.tight_layout(rect=(0, 0.17, 1, 1))
    fig.legend(h_a, l_a, loc="lower center", ncol=4, fontsize=8.5, bbox_to_anchor=(0.5, 0.0), markerscale=2)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(FIGS, f"W2_fig_lrs_model.{ext}"), dpi=200)
    print("  saved figures/W2/W2_fig_lrs_model.pdf/.png")


if __name__ == "__main__":
    main()
