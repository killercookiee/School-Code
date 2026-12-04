"""Reading and evaluation of the raw data (logic copied from Lab Report/make_figures.py, read only).

Every function returns plain arrays and numbers; check_against_report() asserts that the numbers
equal those printed by make_figures.py / quoted in main.tex.
"""
import functools
import glob
import os

import numpy as np

DATA = "/Users/killercookie/neuro_lab/neuromorph_phi"
RS = 2170.0          # series resistor (Ohm)
Z0 = 50.0            # wave impedance (Ohm)
I0 = -0.33e-6        # current offset of the set-up (zero offset of AI1)


# ------------------------------------------------------------------ helpers (from make_figures.py)
def load_iv(rel):
    """t, V_set, V_AI0, V_AI1, V_bias, I"""
    return np.loadtxt(os.path.join(DATA, rel), comments="#", skiprows=3)


def linfit(V, I):
    A = np.vstack([V, np.ones_like(V)]).T
    p = np.linalg.lstsq(A, I, rcond=None)[0]
    r = I - A @ p
    cov = (r @ r) / (len(V) - 2) * np.linalg.inv(A.T @ A)
    g, dg = p[0], np.sqrt(cov[0, 0])
    return 1 / g, dg / g ** 2, p[1], r.std(), r


def read_pulse(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        L = f.read().split("\n")
    io = [i for i, l in enumerate(L) if l.startswith("oscilloscope data")][0]
    P = dict(m.split("=", 1) for m in (L[0] + "; " + L[io]).split("; ") if "=" in m)
    rows = [l.split("\t") for l in L[io + 2:] if l.count("\t") >= 2]
    d = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows])
    return P, d[:, 0], d[:, 1], d[:, 2]


def zeroed(t, c2, c1):
    m = t < -0.15
    return c2 - c2[m].mean(), c1 - c1[m].mean(), c2[m].mean(), c1[m].mean(), c2[m].std(), c1[m].std()


def R_of(v2, v1, eta):
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * Z0 * (eta * v2 / v1 - 1)


def smooth(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def find_jumps(d, thr):
    return [i for i in range(len(d) - 1) if abs(d[i + 1, 5] - d[i, 5]) > thr]


def edge_time(t, x, lvl):
    i = np.where((x[:-1] < lvl) & (x[1:] >= lvl))[0][0]
    return t[i] + (lvl - x[i]) * (t[i + 1] - t[i]) / (x[i + 1] - x[i])


def crossing(T, logR, lvl):
    k = np.where((logR[:-1] - lvl) * (logR[1:] - lvl) <= 0)[0][0]
    return T[k] + (lvl - logR[k]) * (T[k + 1] - T[k]) / (logR[k + 1] - logR[k])


# ------------------------------------------------------------------ Task 1
@functools.lru_cache(None)
def task1():
    res = []
    for f in ("task_1_measurement/task_1_sweep.txt", "task_1_measurement/task_1_sweep2.txt"):
        d = load_iv(f)
        res.append(linfit(d[:, 4], d[:, 5])[0])
    Rm = np.mean(res)
    return dict(R_dc=Rm, dR_dc=Rm * 5 / 2170)


# ------------------------------------------------------------------ Task 2
@functools.lru_cache(None)
def devices():
    """up-sweeps of the five devices; R5C5 up to and including the first point after the set"""
    out = []
    for key, lab in (("r3c2", "R3C2"), ("r1c3", "R1C3"), ("r1c2", "R1C2"), ("r1c1", "R1C1"), ("r5c5", "R5C5")):
        d = load_iv(f"task_2_measurement/task_2_switch_sweep_{key}.txt")
        up = np.arange(len(d)) <= np.argmax(d[:, 1])
        m = up & (d[:, 1] <= (1.0 if key != "r5c5" else 0.5))
        Rl, dRl, *_ = linfit(d[m, 4], d[m, 5])
        if key == "r5c5":
            k = np.arange(len(d)) <= np.argmax(d[:, 5] > 2e-4)      # through the set
        else:
            k = up
        out.append(dict(key=key, lab=lab, V=d[k, 4], I=d[k, 5], R_low=Rl, dR_low=dRl,
                        I4=d[np.argmax(d[:, 1]), 5]))
    return out


@functools.lru_cache(None)
def loops():
    """the four switching loops of R5C5: list of dicts with V, I, Vdrive, i_set, i_res (indices into V)"""
    d = load_iv("task_2_measurement/task_2_switch_sweep_r5c5.txt")
    js = find_jumps(d, 2e-4)
    L = [dict(V=d[:, 4], I=d[:, 5], Vd=d[:, 2], Vs=d[:, 1], i_set=js[0], i_res=js[1])]
    d3 = load_iv("task_2_measurement/task_2_switch_sweep_r5c5_3cyc.txt")
    zero = np.where(d3[:, 1] == 0)[0]
    bounds = sorted(set([zero[0]] + [z for z in zero[1:] if z - 1 not in zero] + [len(d3)]))
    cyc = [(a, b) for a, b in zip(bounds[:-1], bounds[1:]) if b - a > 50]
    for a, b in cyc:
        c = d3[a:b + 1]
        j = find_jumps(c, 1.5e-4)
        good = np.ones(len(c), bool)
        good[[i for i in j if c[i, 4] < 0.1]] = False          # point averaged across the transition (cycle 2)
        s, r = j[0], j[-1]
        if c[r, 4] < 0.1:
            r -= 1
        # re-index set/reset into the good-masked arrays
        gi = np.cumsum(good) - 1
        L.append(dict(V=c[good, 4], I=c[good, 5], Vd=c[good, 2], Vs=c[good, 1], i_set=int(gi[s]), i_res=int(gi[r])))
    for l in L:
        l["V_set"], l["I_set"] = l["V"][l["i_set"]], l["I"][l["i_set"]]
        l["V_reset"], l["I_reset"] = l["V"][l["i_res"]], l["I"][l["i_res"]]
    return L


@functools.lru_cache(None)
def loop_stats():
    L = loops()
    vs = np.array([l["V_set"] for l in L]); vr = np.array([l["V_reset"] for l in L])
    Is = np.array([l["I_set"] for l in L]); Ir = np.array([l["I_reset"] for l in L])
    return dict(vs=vs, vr=vr, Vset=vs.mean(), dVset=vs.std(ddof=1), Vreset=vr.mean(), dVreset=vr.std(ddof=1),
                Iset=Is.mean(), Ireset=np.median(Ir), RSmin=(vs.mean() - vr.mean()) / (np.median(Ir) - Is.mean()))


def branches(V, I, thr):
    """split a sweep into its stable segments at the jumps |dI| > thr; returns list of (V, I), list of jump index"""
    j = np.where(np.abs(np.diff(I)) > thr)[0]
    edges = [0] + list(j + 1) + [len(V)]
    return [(V[a:b], I[a:b]) for a, b in zip(edges[:-1], edges[1:])], list(j)


# ------------------------------------------------------------------ Task 3
@functools.lru_cache(None)
def dc_checks():
    out = []
    for f in ("task_3_measurement/task3_r5c5_lowV.txt", "task_3_measurement/task3_r5c5_lowV_after.txt"):
        d = load_iv(f)
        m = np.abs(d[:, 1]) <= 0.3001
        R, dR, *_ = linfit(d[m, 4], d[m, 5])
        out.append((R, R * np.hypot(dR / R, 5 / 2170)))
    return out


@functools.lru_cache(None)
def rt():
    rows = []
    with open(os.path.join(DATA, "task_3_measurement/task_3_r5c5_RT.txt")) as f:
        for ln in f:
            if ln[0] in "#t":
                continue
            p = ln.split("\t")
            rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
    d = np.array(rows)
    t, T = d[:, 0], d[:, 5]
    R = d[:, 8] / (d[:, 9] - I0)
    imax = int(np.argmax(smooth(T, 9)[5:-5]) + 5)
    heat, cool = np.arange(len(d)) <= imax, np.arange(len(d)) > imax
    out = dict(t=t, T=T, R=R, heat=heat, cool=cool)
    for m, lab in ((heat, "heating"), (cool, "cooling")):
        bins = np.arange(np.floor(T[m].min()), np.ceil(T[m].max()) + 0.5, 0.5)
        idx = np.digitize(T[m], bins)
        Tb = np.array([np.median(T[m][idx == k]) for k in np.unique(idx)])
        Lb = np.array([np.median(np.log10(R[m][idx == k])) for k in np.unique(idx)])
        o = np.argsort(Tb); Tb, Lb = Tb[o], Lb[o]
        out[lab] = dict(Tb=Tb, Lb=Lb, Tmid=crossing(Tb, Lb, 3.0),
                        Rmet=10 ** np.median(Lb[Tb >= Tb.max() - 1.0]),
                        Rq={Tq: np.median(R[m & (np.abs(T - Tq) < 0.4)]) for Tq in (25, 33, 40, 50, 55)
                            if (m & (np.abs(T - Tq) < 0.4)).any()})
    return out


def arrhenius_fit(T_C, R, lo, hi):
    """ln R = E_a/(k_B T) + c on lo <= T <= hi (C); returns E_a (eV), its fit error, slope, intercept"""
    kB = 8.617333e-5
    m = (T_C >= lo) & (T_C <= hi)
    x = 1 / (T_C[m] + 273.15); y = np.log(R[m])
    A = np.vstack([x, np.ones_like(x)]).T
    p, res, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ p
    cov = (r @ r) / (m.sum() - 2) * np.linalg.inv(A.T @ A)
    return p[0] * kB, np.sqrt(cov[0, 0]) * kB, p, m.sum()


@functools.lru_cache(None)
def arrhenius():
    d = rt()
    out = {}
    windows = {"heating": [(30, 45), (30, 50), (35, 50), (28, 48), (33, 45)],
               "cooling": [(32, 45), (32, 48), (35, 48), (33, 50), (32, 42)]}
    main = {"heating": (30, 50), "cooling": (32, 48)}
    for lab, m in (("heating", d["heat"]), ("cooling", d["cool"])):
        T, R = d["T"][m], d["R"][m]
        Ea, dEa_fit, p, n = arrhenius_fit(T, R, *main[lab])
        alt = [arrhenius_fit(T, R, *w)[0] for w in windows[lab]]
        spread = max(abs(a - Ea) for a in alt)
        out[lab] = dict(Ea=Ea, dEa_fit=dEa_fit, dEa=max(spread, dEa_fit), p=p, n=n, window=main[lab],
                        alt=alt, Tmin=T.min())
    return out


# ------------------------------------------------------------------ Task 4
def T4(f):
    return os.path.join(DATA, "task_4_measurement", f)


@functools.lru_cache(None)
def probe():
    P, t, c2, c1 = read_pulse(T4("task4_same_pad.txt"))
    v2, v1, *_ = zeroed(t, c2, c1)
    m = (t >= 0.25) & (t <= 2.05)
    eta = v1[m].mean() / v2[m].mean()
    e = eta * np.hypot(c1[m].std() / np.sqrt(m.sum()) / v1[m].mean(), c2[m].std() / np.sqrt(m.sum()) / v2[m].mean())
    h = 0.5 * v2[(t > 0.03) & (t < 0.12)].mean()
    dly = (edge_time(t, v1, h * 0.98) - edge_time(t, v2, h)) * 1e3
    return dict(t=t, v2=v2, v1=v1, eta=eta, deta_stat=e, delay=dly, half=h)


@functools.lru_cache(None)
def smd_pulsed():
    out = {}
    for f, key in (("task_4_opposite_pad_pulse.txt", "4V"), ("task4_opposite_pad_proper_setup.txt", "80mV")):
        P, t, c2, c1 = read_pulse(T4(f))
        v2, v1, *_ = zeroed(t, c2, c1)
        step1 = np.min(np.diff(np.unique(c1))); step2 = np.min(np.diff(np.unique(c2)))
        m = (t >= 0.25) & (t <= 2.05)
        V2, V1 = v2[m].mean(), v1[m].mean()
        R = R_of(V2, V1, 0.98)
        res = (R + 100) * np.sqrt((step1 / V1) ** 2 + (step2 / V2) ** 2 + (0.01 / 0.98) ** 2)
        Rp = R_of(v2[m], v1[m], 0.98)
        p16, p84 = np.percentile(Rp, 16), np.percentile(Rp, 84)
        out[key] = dict(t=t[m], Rp=Rp, R=R, dR=res, p16=p16, p84=p84, halfwidth=(p84 - p16) / 2 / R, n=m.sum())
    return out


@functools.lru_cache(None)
def r5c5_pulse():
    P, t, c2, c1 = read_pulse(T4("task4_vo2_r5c5_pulse.txt"))
    vp = 4.5
    seg = {"pre": (0.03, 0.12), "pulse": (0.20, 0.42), "readout": (1.0, 2.35)}
    v2, v1, *_ = zeroed(t, c2, c1)
    clip = float(P["ch2_clipped_fraction"])
    Rs, dRs, Vdev = {}, {}, {}
    for lab, (a, b) in seg.items():
        m = (t >= a) & (t <= b); n = m.sum()
        V2, V1 = v2[m].mean(), v1[m].mean()
        if lab == "pulse" and clip > 0:
            V2 = vp * v2[(t >= seg["pre"][0]) & (t <= seg["pre"][1])].mean() / float(P["pre_pulse_amplitude_V"])
        R = R_of(V2, V1, 0.98)
        Rs[lab] = R
        dRs[lab] = (R + 100) * c1[m].std() / np.sqrt(n) / V1
        Vdev[lab] = 2 * V2 * R / (R + 100)
    vin = v2.copy()
    if clip > 0:
        vin[c2 >= c2.max() - 1e-6] = vp
    expected = 0.98 * vin * 100 / (Rs["pre"] + 100)
    return dict(t=t, v2=v2, vin=vin, v1=v1, expected=expected, R=Rs, dR=dRs, Vdev=Vdev,
                length_ns=int(P["pulse_length_samples"]) * 1e3 / 30, vp=vp)


def supervisor_files():
    files = sorted(glob.glob(os.path.join(DATA, "**", "chip4_2p2_*.txt"), recursive=True))
    assert files, "supervisor's files not found"
    return files


@functools.lru_cache(None)
def sup_set():
    files = supervisor_files()
    get = lambda key: [f for f in files if key in f][0]
    out = {}
    for key, lab in (("11_49_46", "4V"), ("11_52_29", "5V")):
        P, t, c2, c1 = read_pulse(get(key))
        eta = float(P["analysis_throughput"])
        v2, v1, *_ = zeroed(t, c2, c1)
        flat = np.where(v2 > 0.97 * np.max(v2))[0]
        m = (t >= t[flat[0]]) & (t <= t[flat[-1]])
        if key == "11_49_46":
            m &= t < t[flat[-1]]
        R = R_of(v2[m], v1[m], eta)
        pre = (t > 0.04) & (t < 0.10)
        Vd = 2 * v2[m] * R / (R + 100)                  # voltage on the device (high-impedance limit: 2 x entered)
        out[lab] = dict(tp=(t[m] - t[flat[0]]) * 1e3, R=R, Rpre=R_of(v2[pre].mean(), v1[pre].mean(), eta),
                        Vdev=Vd[:4].mean(), clip=float(P.get("ch2_clipped_fraction", 0)),
                        amp=float(P["pulse_amplitude_V"]), nsamp=int(P["pulse_length_samples"]))
    return out


@functools.lru_cache(None)
def sup_relax():
    files = supervisor_files()
    sel = [f for f in files if ("ToProcess" in f or "bestdata" in f)]
    shots = {}
    for f in sel:
        P, t, c2, c1 = read_pulse(f)
        if float(P["ch1_range_V"]) < 0.16:
            continue
        shots[float(P["after_pulse_amplitude_V"])] = (P, t, c2, c1)
    table, curves = [], {}
    for ro in sorted(shots):
        P, t, c2, c1 = shots[ro]
        eta = float(P["analysis_throughput"])
        v2, v1, *_ = zeroed(t, c2, c1)
        pa = float(P["pulse_amplitude_V"])
        hi = np.where(v2 > (pa + ro) / 2)[0]
        t_end = t[hi[-1]]
        t_stop = t_end + 60 / 30 - 0.08
        R = R_of(smooth(v2, 5), smooth(v1, 5), eta)
        m = (t > t_end + 0.03) & (t < t_stop)
        tr, Rr = t[m] - t_end, R[m]
        Rend = np.median(Rr[tr > tr[-1] - 0.4])
        imin = int(np.argmin(Rr[:40])); Rmin = Rr[imin]
        L0, L1 = np.log10(Rmin), np.log10(Rend)
        tq = []
        for fr in (0.5, 0.9):
            k = np.where((np.log10(Rr) >= L0 + fr * (L1 - L0)) & (np.arange(len(Rr)) > imin))[0]
            tq.append(tr[k[0]] * 1e3)
        mm = (t > t_end - 0.16) & (t < t_stop)
        curves[ro] = dict(t=(t[mm] - t_end) * 1e3, R=R[mm], t50=tq[0], t90=tq[1], Rmin=Rmin, Rend=Rend,
                          R50=10 ** (L0 + 0.5 * (L1 - L0)))
        table.append((ro, Rmin, Rend, tq[0], tq[1]))
    tb = np.array(table)
    low = tb[:, 0] <= 1.0
    return dict(table=tb, curves=curves, t50_low=tb[low, 3].mean(), dt50_low=tb[low, 3].std(ddof=1), n_low=low.sum(),
                Rend=tb[:, 2].mean(), dRend=tb[:, 2].std(ddof=1))


# ------------------------------------------------------------------ Task 5
def loadline_points(V0, Rs):
    """stable operating points of R5C5 (first loop) on the load line I = (V0 - V)/Rs.
    returns dict with 'hrs' (V, I) or None, 'lrs' (V, I) or None"""
    l = loops()[0]
    V, I = l["V"], l["I"]
    up = np.arange(len(V)) <= l["i_set"]
    Vh, Ih = V[up], I[up]
    f = (V0 - Vh) / Rs - Ih                       # > 0 below the crossing
    k = np.where((f[:-1] > 0) & (f[1:] <= 0))[0]
    hrs = None
    if len(k):
        k = k[0]; a = f[k] / (f[k] - f[k + 1])
        hrs = (Vh[k] + a * (Vh[k + 1] - Vh[k]), Ih[k] + a * (Ih[k + 1] - Ih[k]))
    lr = np.arange(l["i_set"] + 1, l["i_res"] + 1)
    Vl, Il = V[lr], I[lr]
    lrs = None
    g = Vl + Il * Rs - V0
    s = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    if len(s):
        k = s[0]; a = g[k] / (g[k] - g[k + 1])
        lrs = (Vl[k] + a * (Vl[k + 1] - Vl[k]), Il[k] + a * (Il[k + 1] - Il[k]))
    elif np.abs(g).min() < 0.03:                 # the sweep turned exactly on this load line (RS of the sweep)
        k = int(np.argmin(np.abs(g)))
        lrs = (Vl[k], Il[k])
    return dict(hrs=hrs, lrs=lrs)


def osc_window(Rs):
    s = loop_stats()
    return s["Vset"] + s["Iset"] * Rs, s["Vreset"] + s["Ireset"] * Rs


def osc_period(Rs=10e3, C=1e-9, V0=4.0):
    s = loop_stats()
    return Rs * C * np.log((V0 - s["Vreset"]) / (V0 - s["Vset"]))


# ------------------------------------------------------------------ check
def check_against_report():
    """assert that the numbers equal those of make_figures.py / main.tex"""
    ok = []

    def eq(name, val, ref, nd):
        assert round(val, nd) == ref, f"{name}: {val} != {ref}"
        ok.append(name)

    t1 = task1(); eq("R_SMD_DC kOhm", t1["R_dc"] / 1e3, 5.17, 2)
    devs = {d["lab"]: d for d in devices()}
    for lab, ref in (("R3C2", 91.2), ("R1C3", 87.2), ("R1C2", 86.7), ("R1C1", 82.8), ("R5C5", 52.3)):
        eq(f"R_low {lab}", devs[lab]["R_low"] / 1e3, ref, 1)
    s = loop_stats()
    eq("V_set", s["Vset"], 2.79, 2); eq("dV_set", s["dVset"], 0.09, 2)
    eq("V_reset", s["Vreset"], 0.29, 2); eq("dV_reset", s["dVreset"], 0.03, 2)
    for v, ref in zip(s["vs"], (2.896, 2.797, 2.775, 2.673)):
        eq("V_set loop", v, ref, 3)
    for v, ref in zip(s["vr"], (0.302, 0.300, 0.248, 0.297)):
        eq("V_reset loop", v, ref, 3)
    eq("I_set mA", s["Iset"] * 1e3, 0.092, 3); eq("I_reset mA", s["Ireset"] * 1e3, 0.673, 3)
    eq("RS_min kOhm", s["RSmin"] / 1e3, 4.30, 2)
    dc = dc_checks(); eq("DC before", dc[0][0] / 1e3, 54.33, 2); eq("DC after", dc[1][0] / 1e3, 71.50, 2)
    r = rt()
    eq("T_IMT heat", r["heating"]["Tmid"], 60.7, 1); eq("T_IMT cool", r["cooling"]["Tmid"], 58.1, 1)
    eq("R_met heat", r["heating"]["Rmet"], 61, 0)
    eq("R(33C) heat kOhm", r["heating"]["Rq"][33] / 1e3, 41.8, 1); eq("R(55C) heat kOhm", r["heating"]["Rq"][55] / 1e3, 19.9, 1)
    p = probe(); eq("eta", p["eta"], 0.983, 3); eq("delay ns", p["delay"], 7.4, 1)
    sm = smd_pulsed(); eq("R_SMD 80mV", sm["80mV"]["R"], 5041, 0); eq("R_SMD 4V", sm["4V"]["R"], 4509, 0)
    eq("dR_SMD 80mV", sm["80mV"]["dR"], 64, 0)
    v = r5c5_pulse()
    eq("R pre", v["R"]["pre"] / 1e3, 50.9, 1); eq("R pulse", v["R"]["pulse"] / 1e3, 51.0, 1)
    eq("R after", v["R"]["readout"] / 1e3, 66.9, 1); eq("V dev", v["Vdev"]["pulse"], 8.96, 2)
    sr = sup_relax()
    eq("t50 low ns", sr["t50_low"], 120, 0); eq("dt50 low ns", sr["dt50_low"], 25, 0)
    eq("t50 2V ns", sr["curves"][2.0]["t50"], 1050, 0); eq("R end kOhm", sr["Rend"] / 1e3, 32.7, 1)
    ss = sup_set()
    eq("R 5V last kOhm", ss["5V"]["R"][-1] / 1e3, 5.9, 1)
    eq("T osc us", osc_period() * 1e6, 11.2, 1)
    print(f"  check_against_report: {len(ok)} numbers equal to the report")
    return len(ok)


if __name__ == "__main__":
    check_against_report()
    a = arrhenius()
    for k, v in a.items():
        print(k, f"Ea = {v['Ea']:.3f} +- {v['dEa']:.3f} eV (fit {v['dEa_fit']:.4f}), n = {v['n']}, window {v['window']},"
              f" alternatives {np.round(v['alt'], 3)}, Tmin {v['Tmin']:.1f}")
    sm = smd_pulsed()
    for k, v in sm.items():
        print(k, f"R {v['R']:.0f} 16-84 {v['p16']:.0f}..{v['p84']:.0f} halfwidth {v['halfwidth']*100:.1f} %, n {v['n']},"
              f" Rp range {v['Rp'].min():.0f}..{v['Rp'].max():.0f}")
    for Rs in (2170, 4.7e3, 10e3, 22e3):
        print(Rs, loadline_points(4.0, Rs), osc_window(Rs))
