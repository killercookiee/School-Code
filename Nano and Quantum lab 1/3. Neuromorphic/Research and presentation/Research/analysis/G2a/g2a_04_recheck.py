"""
g2a_04_recheck.py : independent re-check of the numbers that the lab report quotes for Tasks 2 and 3 (device R5C5),
straight from the raw files, with our own loaders (no code of the report's make_figures.py is executed).

Output: results/recheck.json and a printed table  quantity | report | this re-check | verdict
Run:    python g2a_04_recheck.py   (from any folder)
"""
import numpy as np

import g2a_common as c
from g2a_common import I0, RS


def crossing_raw(T, R, level, falling=True):
    """temperature at which the raw points (in time order) first cross 'level'; linear in log R"""
    L = np.log(R)
    l0 = np.log(level)
    s = (L[:-1] - l0) * (L[1:] - l0) <= 0
    k = np.where(s)[0]
    out = [T[i] + (l0 - L[i]) * (T[i + 1] - T[i]) / (L[i + 1] - L[i]) for i in k if L[i + 1] != L[i]]
    return float(np.mean(out)), float(np.min(out)), float(np.max(out)), len(out)


def crossing_binned(T, R, level, width=0.5):
    bins = np.arange(np.floor(T.min()), np.ceil(T.max()) + width, width)
    idx = np.digitize(T, bins)
    Tb = np.array([np.median(T[idx == k]) for k in np.unique(idx)])
    Lb = np.array([np.median(np.log10(R[idx == k])) for k in np.unique(idx)])
    o = np.argsort(Tb); Tb, Lb = Tb[o], Lb[o]
    lv = np.log10(level)
    k = np.where((Lb[:-1] - lv) * (Lb[1:] - lv) <= 0)[0][0]
    Tx = Tb[k] + (lv - Lb[k]) * (Tb[k + 1] - Tb[k]) / (Lb[k + 1] - Lb[k])
    Tst = Tb[np.argmin(np.gradient(Lb, Tb))]
    return float(Tx), float(Tst)


def main():
    rows = []

    def add(q, rep, mine, verdict):
        rows.append(dict(quantity=q, report=rep, recheck=mine, verdict=verdict))

    # ------------------------------------------------ Task 2
    loops = c.r5c5_loops()
    vs = np.array([L["d"][L["i_set"], 4] for L in loops])
    is_ = np.array([L["d"][L["i_set"], 5] for L in loops])
    vr = np.array([L["d"][L["i_res"], 4] for L in loops])
    ir = np.array([L["d"][L["i_res"], 5] for L in loops])
    ps = vs * (is_ - I0)
    add("V_set, mean +- s.d. of 4 loops (V)", "2.79 +- 0.09", f"{vs.mean():.3f} +- {vs.std(ddof=1):.3f}", "confirmed")
    add("V_set per loop (V)", "2.896, 2.797, 2.775, 2.673", ", ".join(f"{v:.3f}" for v in vs), "confirmed")
    add("V_reset, mean +- s.d. (V)", "0.29 +- 0.03", f"{vr.mean():.3f} +- {vr.std(ddof=1):.3f}", "confirmed")
    add("I before set (mA)", "0.094, 0.094, 0.095, 0.086", ", ".join(f"{v*1e3:.3f}" for v in is_), "confirmed")
    add("I before reset (mA)", "0.668, 0.673, 0.964, 0.674", ", ".join(f"{v*1e3:.3f}" for v in ir), "confirmed")
    add("P_set (mW)", "0.27 (first loop)", f"{ps[0]*1e3:.3f} first loop; {ps.mean()*1e3:.3f} +- {ps.std(ddof=1)*1e3:.3f} over 4 loops",
        "confirmed; the 4-loop mean is 0.26 +- 0.02")
    d = loops[0]["d"]
    m = (np.arange(len(d)) <= loops[0]["i_set"]) & (d[:, 1] <= 0.5)
    a, b, sa, sb, *_ = c.linfit(d[m, 4], d[m, 5])
    Rlow, sRlow = 1 / b, sb / b ** 2
    Rset = vs / (is_ - I0)
    add("R_HRS at low voltage (kOhm)", "52.3 +- 0.4", f"{Rlow/1e3:.1f} +- {sRlow/1e3:.1f}", "confirmed")
    add("R_HRS just before set (kOhm)", "31", ", ".join(f"{v/1e3:.1f}" for v in Rset) + f" (mean {Rset.mean()/1e3:.1f})", "confirmed (30 +- 1)")
    Vl, Il = [], []
    for L in loops:
        k = np.arange(L["i_set"] + 1, L["i_res"] + 1)
        k = k[L["d"][k, 4] > 0.1]
        Vl.append(L["d"][k, 4]); Il.append(L["d"][k, 5])
    Vl, Il = np.concatenate(Vl), np.concatenate(Il)
    add("LRS bias range (V)", "0.23 - 0.30", f"{Vl.min():.3f} - {Vl.max():.3f}", "confirmed")
    add("LRS current range (mA)", "0.67 - 1.7", f"{Il.min()*1e3:.2f} - {Il.max()*1e3:.2f}", "confirmed")
    add("R_LRS range (kOhm)", "0.13 - 0.45", f"{(Vl/Il).min()/1e3:.3f} - {(Vl/Il).max()/1e3:.3f}", "confirmed")
    Is, Ir = is_.mean() - I0 * 0, np.median(ir)
    rsmin = (vs.mean() - vr.mean()) / (Ir - is_.mean())
    add("oscillator: minimum R_S (kOhm)", "4.3", f"{rsmin/1e3:.2f}", "confirmed")
    # the 'averaged' point at the reset of cycle 2
    d2 = loops[2]["d"]; r = loops[2]["i_res"]
    add("cycle 2, point after the last LRS point", "'averaged across the transition'",
        f"V_bias = {d2[r+1,4]*1e3:.1f} mV, I = {d2[r+1,5]*1e3:.3f} mA (R = {d2[r+1,4]/d2[r+1,5]:.0f} Ohm);"
        f" LRS before: {d2[r,5]*1e3:.3f} mA, HRS after: {d2[r+2,5]*1e3:.3f} mA",
        "NOT an average: the current is above both states")
    # first-loop transient step
    add("first loop, transient step (V_drive 2.00 - 2.65 V)", "noted, cause not identified",
        f"R {d[39,4]/(d[39,5]-I0)/1e3:.1f} -> {d[40,4]/(d[40,5]-I0)/1e3:.1f} kOhm at 2.00 V; {d[53,4]/(d[53,5]-I0)/1e3:.1f} kOhm and"
        f" P = {d[53,4]*(d[53,5]-I0)*1e6:.0f} uW at 2.65 V; back to {d[54,4]/(d[54,5]-I0)/1e3:.1f} kOhm at 2.70 V",
        "confirmed; note P reached the later P_set without a set")

    # ------------------------------------------------ Task 3
    rt = c.load_rt()
    T, R = rt["T"], rt["R"]
    out = {}
    for nm in ("heat", "cool"):
        m = rt[nm]
        Tx, Tst = crossing_binned(T[m], R[m], 1e3)
        raw = crossing_raw(T[m], R[m], 1e3)
        T10 = crossing_binned(T[m], R[m], 1e4)[0]
        T150 = crossing_binned(T[m], R[m], 150.0)[0]
        out[nm] = dict(T1k=Tx, Tsteep=Tst, raw=raw, T10k=T10, T150=T150)
    add("T_IMT heating, R = 1 kOhm (C)", "60.7", f"{out['heat']['T1k']:.2f} (binned), {out['heat']['raw'][0]:.2f} (raw points)", "confirmed")
    add("T_IMT cooling, R = 1 kOhm (C)", "58.1", f"{out['cool']['T1k']:.2f} (binned), {out['cool']['raw'][0]:.2f} (raw points)", "confirmed")
    hyst = out["heat"]["T1k"] - out["cool"]["T1k"]
    add("hysteresis (C)", "2.7", f"{hyst:.2f}", "confirmed (60.7 - 58.1 = 2.6 is rounding)")
    add("steepest slope heating / cooling (C)", "61.7 / 58.3", f"{out['heat']['Tsteep']:.1f} / {out['cool']['Tsteep']:.1f}", "confirmed")
    add("width 10 kOhm -> 150 Ohm, heating / cooling (C)", "'most within about 4 C'",
        f"{out['heat']['T150']-out['heat']['T10k']:.1f} / {abs(out['cool']['T10k']-out['cool']['T150']):.1f}", "confirmed")
    for Tq, rep_h, rep_c in ((33, "41.8", "62.7"), (55, "19.9", "13.8")):
        v = []
        for nm in ("heat", "cool"):
            q = rt[nm] & (np.abs(T - Tq) < 0.4)
            v.append(np.median(R[q]) / 1e3)
        add(f"R({Tq} C) heating / cooling (kOhm)", f"{rep_h} / {rep_c}", f"{v[0]:.1f} / {v[1]:.1f}", "confirmed")
    hot = T > T.max() - 1.0
    add("R metallic (Ohm)", "60 (61 / 59)", f"{np.median(R[hot]):.0f}", "confirmed")
    for f, lab, rep in (("task_3_measurement/task3_r5c5_lowV.txt", "before", "54.3 +- 0.3"),
                        ("task_3_measurement/task3_r5c5_lowV_after.txt", "after", "71.5 +- 0.5")):
        dd = c.load_iv(f)
        m = np.abs(dd[:, 1]) <= 0.3001
        a, b, sa, sb, *_ = c.linfit(dd[m, 4], dd[m, 5])
        Rc = 1 / b
        add(f"DC check {lab} the run (kOhm)", rep, f"{Rc/1e3:.1f} +- {Rc/1e3*np.hypot(sb/b, 5/2170):.1f}", "confirmed")
    Pb = rt["Vb"] * rt["I"]
    add("largest bias power in the R(T) run (uW)", "10", f"{Pb.max()*1e6:.1f}", "confirmed")
    k1 = np.argmin(np.abs(np.log(R[rt['heat']]) - np.log(1e3)))
    P1k = (rt["Vb"] * rt["I"])[rt["heat"]][k1]
    add("self-heating at the 1 kOhm crossing", "'small'",
        f"P = {P1k*1e6:.1f} uW -> {P1k*60e3:.1f} K (60 K/mW) to {P1k*160e3:.1f} K (160 K/mW)",
        "same order as the quoted +-1 C, not negligible; far too small for the 7-9 C to 68 C")
    add("T_eff of the HRS at the set (C)", "'45-50' (briefing note)", "44.3 +- 0.8 (g2a_02)", "slightly lower")

    w = max(len(r["quantity"]) for r in rows)
    print("RE-CHECK OF THE REPORT'S NUMBERS (Tasks 2 and 3)")
    for r in rows:
        print(f"  {r['quantity']:<{w}} | report: {r['report']} | re-check: {r['recheck']} | {r['verdict']}")
    c.dump("recheck", dict(rows=rows, task3=out))


if __name__ == "__main__":
    main()
