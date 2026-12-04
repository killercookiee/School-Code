"""
Analysis scripts for the VO2 lab (Tasks 3-5).

Usage (from a terminal in the neuromorph_phi folder):
    python analysis/analyze.py rt     task_3_measurement/task_3_r5c5_RT.txt
    python analysis/analyze.py relax  task_4_measurement/<saved file>.txt  [--throughput 0.95]
    python analysis/analyze.py osc    task_5_measurement/<saved file>.txt

Each command prints the results and saves a PNG next to the data file (<file>_analysis.png).

  rt     Task 3: R(T) file written by our C# program (R(T) window).
         -> R_HRS, R_LRS, transition temperature on heating and on cooling, hysteresis width.
  relax  Task 4: file saved by VO2_relaxation_tool (SAVE button).
         -> R_HRS (before the pulse), R_LRS (right after it), relaxation times t50/t90, programming pulse FWHM
            (the FWHM is the upper limit for the set time if R is already low at the end of the pulse).
  osc    Task 5: file saved by VO2_relaxation_tool with the oscillator circuit.
         -> number of oscillation peaks during the burst, mean period, frequency (+/- std), current amplitude
            (CH1 is measured on a 50 Ohm shunt: I = V_CH1 / 50 Ohm).
"""
import argparse
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

Z0 = 50.0


# =============================================================================
#  helpers
# =============================================================================
def _is_num(tok):
    try:
        float(tok)
        return True
    except ValueError:
        return tok.strip().lower() in ("nan", "inf", "-inf")


def _split(line):
    return [t for t in re.split(r"\t|;|,(?=\s*[-+0-9.])|\s{2,}", line.strip()) if t != ""] if "\t" not in line \
        else [t for t in line.rstrip("\n").split("\t")]


def read_relaxation_file(path):
    """Parses a VO2_relaxation_tool file (format as described in the lab manual, Sec. II.10).

    Returns dict with 'header' (first line), 'params' (key=value), 'awg' and 'osc' blocks,
    each block = {'meta': marker line, 'columns': [...], 'data': ndarray}.
    """
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.readlines()
    out = {"header": lines[0].strip() if lines else "", "params": {}}
    for m in re.finditer(r"([A-Za-z_][\w .()/|-]*?)\s*=\s*([^;]+)", out["header"]):
        out["params"][m.group(1).strip()] = m.group(2).strip()

    # find block markers
    marks = {}
    for i, ln in enumerate(lines):
        low = ln.strip().lower()
        if low.startswith("awg waveform"):
            marks["awg"] = i
        elif low.startswith("oscilloscope data"):
            marks["osc"] = i
    order = sorted(marks.items(), key=lambda kv: kv[1])
    for k, (name, start) in enumerate(order):
        end = order[k + 1][1] if k + 1 < len(order) else len(lines)
        block = lines[start + 1:end]
        cols, rows = None, []
        for ln in block:
            if not ln.strip():
                continue
            toks = _split(ln)
            if all(_is_num(t) for t in toks):
                rows.append([float(t) for t in toks])
            elif rows == []:
                cols = [t.strip() for t in toks]   # last non-numeric line before the data = column names
        width = max((len(r) for r in rows), default=0)
        arr = np.full((len(rows), width), np.nan)
        for j, r in enumerate(rows):
            arr[j, :len(r)] = r
        out[name] = {"meta": lines[start].strip(), "columns": cols or [f"col{c}" for c in range(width)], "data": arr}
    return out


def find_col(block, *keys, exclude=()):
    """Index of the first column whose name contains one of the keys (case-insensitive)."""
    for key in keys:
        for i, c in enumerate(block["columns"]):
            cl = c.lower()
            if key in cl and not any(x in cl for x in exclude):
                return i
    return None


def segments_above(x, thr):
    """List of (start, end) index pairs where x > thr (end exclusive)."""
    above = x > thr
    edges = np.diff(above.astype(int))
    starts = list(np.where(edges == 1)[0] + 1)
    ends = list(np.where(edges == -1)[0] + 1)
    if above[0]:
        starts = [0] + starts
    if above[-1]:
        ends = ends + [len(x)]
    return list(zip(starts, ends))


def fmt_ohm(r):
    if not np.isfinite(r):
        return "nan"
    a = abs(r)
    return f"{r/1e6:.3g} MOhm" if a >= 1e6 else f"{r/1e3:.3g} kOhm" if a >= 1e3 else f"{r:.3g} Ohm"


def fmt_t(s):
    a = abs(s)
    return f"{s*1e9:.3g} ns" if a < 1e-6 else f"{s*1e6:.3g} us" if a < 1e-3 else f"{s*1e3:.3g} ms" if a < 1 else f"{s:.3g} s"


def osc_columns(rel):
    osc = rel.get("osc")
    if osc is None:
        sys.exit("ERROR: no 'oscilloscope data' block found in the file.")
    print("Oscilloscope columns found:", osc["columns"])
    d = osc["data"]
    it = find_col(osc, "time", "t_", "t (", "t[")
    i2 = find_col(osc, "ch2", "ref")
    i1 = find_col(osc, "ch1", "trans", exclude=("virtual",))
    ir = find_col(osc, "resist", "r_m", "r(", "r_dut", "rm")
    if it is None: it = 0
    if i2 is None or i1 is None:
        sys.exit("ERROR: could not identify the CH1/CH2 columns. Columns: %s" % osc["columns"])
    t = d[:, it]
    # time unit guess: if the whole record is < 1e-3 it is in seconds; if values like 0..4 with 'us' in name -> us
    name = osc["columns"][it].lower()
    if "us" in name or "µs" in name:
        t = t * 1e-6
    elif "ns" in name:
        t = t * 1e-9
    elif "ms" in name:
        t = t * 1e-3
    return t, d[:, i2], d[:, i1], (d[:, ir] if ir is not None else None)


# =============================================================================
#  Task 3: R(T)
# =============================================================================
def cmd_rt(path, args):
    rows, phase_in = [], []
    with open(path) as f:
        for ln in f:
            if ln.startswith("#") or ln.startswith("t_s"):
                continue
            p = ln.rstrip("\n").split("\t")
            rows.append([float(x) for x in p[:11]])
            phase_in.append(p[11] if len(p) > 11 else "heat")
    d = np.array(rows)
    t, T, R = d[:, 0], d[:, 5], d[:, 10]
    ok = np.isfinite(R) & (R > 0)
    print(f"{len(d)} points, t = 0 .. {t[-1]:.0f} s, T = {np.nanmin(T):.1f} .. {np.nanmax(T):.1f} °C")
    # Heating / cooling split at the temperature MAXIMUM (smoothed), not at the Peltier ramp turn-around:
    # the holder keeps heating for a while after the Peltier voltage starts to decrease (thermal lag).
    k = max(1, len(T) // 100)
    Ts = np.convolve(T, np.ones(2 * k + 1) / (2 * k + 1), mode="same")
    imax = int(np.nanargmax(Ts[k:-k]) + k) if len(T) > 2 * k + 2 else int(np.nanargmax(T))
    phase = np.where(np.arange(len(T)) <= imax, "heat", "cool")
    turn = next((i for i, p in enumerate(phase_in) if p == "cool"), None)
    if turn is not None:
        print(f"Peltier ramp turned at t = {t[turn]:.0f} s (T = {T[turn]:.1f} °C); T maximum {T[imax]:.1f} °C at t = {t[imax]:.0f} s"
              f" -> thermal lag ≈ {t[imax] - t[turn]:.0f} s. Split heating/cooling at the T maximum.")

    res = {}
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    for ph, col in (("heat", "firebrick"), ("cool", "royalblue")):
        m = ok & (phase == ph)
        if m.sum() < 5:
            continue
        Tp, lR = T[m], np.log10(R[m])
        axs[0].semilogy(Tp, R[m], ".", ms=3, color=col, label=ph)
        # bin by temperature (0.5 °C), median log R
        bins = np.arange(math.floor(Tp.min()), math.ceil(Tp.max()) + 0.5, 0.5)
        idx = np.digitize(Tp, bins)
        Tb, Lb = [], []
        for k in np.unique(idx):
            s = idx == k
            if s.sum() >= 1:
                Tb.append(np.median(Tp[s])); Lb.append(np.median(lR[s]))
        Tb, Lb = np.array(Tb), np.array(Lb)
        o = np.argsort(Tb); Tb, Lb = Tb[o], Lb[o]
        hi = np.median(Lb[Tb <= Tb.min() + 3])          # low-T plateau (HRS)
        lo = np.median(Lb[Tb >= Tb.max() - 1.5])        # high-T plateau (LRS / metallic)
        drop = hi - lo
        res[ph] = {"R_lowT": 10 ** hi, "R_highT": 10 ** lo, "decades": drop, "T_lowT": Tb.min()}
        if drop > 0.5 and len(Tb) > 4:   # a real transition (> factor ~3)
            dL = np.gradient(Lb, Tb)
            Tst = Tb[np.argmin(dL)]
            res[ph]["T_steepest"] = Tst
            # local midpoint: between R just before the jump (Tst - 4 °C, still insulating) and the metallic plateau
            on = np.interp(Tst - 4, Tb, Lb)
            mid = (on + lo) / 2
            res[ph]["R_onset"] = 10 ** on
            kk = np.where((Lb[:-1] - mid) * (Lb[1:] - mid) <= 0)[0]
            if len(kk):
                k0 = kk[np.argmin(np.abs(Tb[kk] - Tst))]
                Tm = Tb[k0] + (mid - Lb[k0]) * (Tb[k0 + 1] - Tb[k0]) / (Lb[k0 + 1] - Lb[k0])
                res[ph]["T_mid"] = Tm
                axs[0].axvline(Tm, color=col, ls="--", lw=0.8)
        axs[1].plot(t[phase == ph], T[phase == ph], ".", ms=2, color=col)

    axs[0].set_xlabel("T (°C)"); axs[0].set_ylabel("R_sample (Ohm)"); axs[0].legend(); axs[0].grid(alpha=.3, which="both")
    axs[0].set_title("R(T)")
    axs[1].set_xlabel("t (s)"); axs[1].set_ylabel("T (°C)"); axs[1].grid(alpha=.3); axs[1].set_title("Temperature vs time")
    fig.tight_layout()
    png = os.path.splitext(path)[0] + "_analysis.png"
    fig.savefig(png, dpi=150)

    print("\nRESULTS (R(T))")
    for ph, r in res.items():
        line = (f"  {ph:5s}: R({r['T_lowT']:.0f} °C) = {fmt_ohm(r['R_lowT'])}, R(high T) = {fmt_ohm(r['R_highT'])},"
                f" total change = {r['decades']:.2f} decades")
        if "T_mid" in r:
            line += (f"\n         jump {fmt_ohm(r['R_onset'])} -> {fmt_ohm(r['R_highT'])}: T_transition (log-midpoint of the jump)"
                     f" = {r['T_mid']:.1f} °C, steepest drop at {r['T_steepest']:.1f} °C")
        else:
            line += "  -> no clear transition (less than ~3x change) in this branch"
        print(line)
    if "T_mid" in res.get("heat", {}) and "T_mid" in res.get("cool", {}):
        h, c = res["heat"]["T_mid"], res["cool"]["T_mid"]
        print(f"  hysteresis width = {h - c:.1f} °C, centre = {(h + c) / 2:.1f} °C (literature ≈ 68 °C)")
    print("Plot saved:", png)


# =============================================================================
#  Task 4: relaxation
# =============================================================================
def cmd_relax(path, args):
    rel = read_relaxation_file(path)
    t, ref, ch1, R_file = osc_columns(rel)
    # Zero offsets of both scope channels, from the points with no signal (before / after the sequence).
    # The program does not subtract them; in the HRS the CH1 signal (~0.1-1 mV) is comparable to the offset (~-0.25 mV).
    vmax0 = np.nanmax(ref)
    Ph = rel["params"]
    try:   # threshold from the uploaded waveform (robust if CH2 clips during the pulse)
        lvl_min = min(float(Ph["pre_pulse_amplitude_V"]), float(Ph["after_pulse_amplitude_V"]))
        thr_act = 0.4 * lvl_min if lvl_min > 0 else 0.1 * vmax0
    except (KeyError, ValueError):
        thr_act = 0.1 * vmax0
    active = np.where(ref > thr_act)[0]
    clipped = float(rel["osc"]["meta"].split("ch2_clipped_fraction=")[1].split(";")[0]) \
        if "ch2_clipped_fraction=" in rel["osc"]["meta"] else 0.0
    if clipped > 0:
        print(f"WARNING: CH2 clipped on {clipped*100:.1f} % of the points -> R during the pulse is wrong; increase the CH2 range.")
    z = np.zeros(len(t), bool)
    if len(active):
        z[:max(0, active[0] - 5)] = True
        z[min(len(t), active[-1] + 6):] = True
    off1 = np.nanmean(ch1[z]) if z.sum() > 10 else 0.0
    off2 = np.nanmean(ref[z]) if z.sum() > 10 else 0.0
    thr = args.throughput if args.throughput != 1.0 else float(rel["params"].get("analysis_throughput", 1.0))
    ref = ref - off2
    ch1 = ch1 - off1
    with np.errstate(divide="ignore", invalid="ignore"):
        R = np.where(ref > float(rel["params"].get("analysis_min_reference_V", 0.05)),
                     2 * Z0 * (ref * thr / ch1 - 1), np.nan)
    if args.recompute is False and R_file is None:
        pass
    print(f"R(t) recomputed with Eq. III.4.2: throughput {thr}, zero offsets subtracted (CH1 {off1*1e3:+.3f} mV, CH2 {off2*1e3:+.2f} mV,"
          f" from {z.sum()} no-signal points; CH1 noise {np.nanstd(ch1[z])*1e3:.3f} mV)."
          " The delay is taken as already compensated in the AWG.")

    # pulse structure from the reference (CH2)
    vmax = np.nanmax(ref)
    P = rel["params"]
    try:
        base_guess = max(float(P["pre_pulse_amplitude_V"]), float(P["after_pulse_amplitude_V"]))
    except (KeyError, ValueError):
        base_guess = np.nanmedian(ref[ref > 0.1 * vmax])          # the long readout level dominates
    try:   # the header records the uploaded waveform: use it to decide whether there is a programming spike
        pa, pre_a, aft_a = (float(P[k]) for k in ("pulse_amplitude_V", "pre_pulse_amplitude_V", "after_pulse_amplitude_V"))
        no_spike = pa <= 1.2 * max(pre_a, aft_a)
    except (KeyError, ValueError):
        no_spike = vmax < 1.5 * base_guess
    if no_spike:
        sig = ref > 0.1 * vmax
        print("\nRESULTS (relaxation)")
        print(f"  no programming pulse in this shot (max {vmax:.3f} V vs readout {base_guess:.3f} V): readout-only / contact check")
        for lvl_name, msk in (("whole sequence", sig),):
            Rm = R[msk & np.isfinite(R)]
            print(f"  R = {fmt_ohm(np.nanmedian(Rm))} (median of {len(Rm)} points; "
                  f"plateau-average {fmt_ohm(2*Z0*(np.nanmean(ref[msk])*thr/np.nanmean(ch1[msk]) - 1))})")
        try:
            levels = sorted({float(P["pre_pulse_amplitude_V"]), float(P["after_pulse_amplitude_V"])})
        except (KeyError, ValueError):
            levels = [base_guess, vmax]
        for lv in levels:
            msk = sig & (np.abs(ref - 0.985 * lv) < 0.08 * lv)
            if msk.sum() >= 5:
                print(f"    level {np.nanmean(ref[msk]):.3f} V ({msk.sum()} pts): R = {fmt_ohm(2*Z0*(np.nanmean(ref[msk])*thr/np.nanmean(ch1[msk]) - 1))}")
        return
    pulse = segments_above(ref, base_guess + 0.5 * (vmax - base_guess))
    pulse = max(pulse, key=lambda s: s[1] - s[0]) if pulse else None
    if pulse is None:
        sys.exit("ERROR: no programming pulse found in CH2.")
    p0, p1 = pulse
    # readout level: median of the reference outside the pulse where it is clearly > 0
    base = np.nanmedian(ref[np.abs(ref) < 0.5 * vmax][np.abs(ref[np.abs(ref) < 0.5 * vmax]) > 0.05 * vmax]) \
        if np.any((np.abs(ref) < 0.5 * vmax) & (np.abs(ref) > 0.05 * vmax)) else np.nan
    fwhm = t[p1 - 1] - t[p0]
    # readout segments: where the reference is above 50 % of the readout level
    ro = segments_above(ref, 0.5 * base) if np.isfinite(base) else []
    before = [s for s in ro if s[1] <= p0 + 1 or (s[0] < p0 and s[1] <= p1)]
    after_start = p1 + 1
    after_end = max([s[1] for s in ro if s[1] > p1], default=len(t))

    mask_b = np.zeros(len(t), bool)
    for s in ro:
        if s[0] < p0:
            mask_b[s[0]:min(s[1], p0)] = True
    good = np.isfinite(R) & (R > 0)
    R_hrs = np.nanmedian(R[mask_b & good]) if (mask_b & good).any() else np.nan
    ta, Ra = t[after_start:after_end], R[after_start:after_end]
    ga = np.isfinite(Ra) & (Ra > 0)
    ta, Ra = ta[ga], Ra[ga]
    R_lrs = np.nanmedian(Ra[:3]) if len(Ra) >= 3 else np.nan
    R_end = np.nanmedian(Ra[-max(3, len(Ra) // 20):]) if len(Ra) else np.nan

    print("\nRESULTS (relaxation)")
    print(f"  programming pulse: FWHM = {fmt_t(fwhm)}, amplitude (CH2) = {vmax:.3f} V, readout level ≈ {base:.3f} V")
    print(f"  R_HRS (before pulse) = {fmt_ohm(R_hrs)}")
    print(f"  R right after pulse  = {fmt_ohm(R_lrs)}")
    print(f"  R at end of readout  = {fmt_ohm(R_end)}")
    switched = np.isfinite(R_hrs) and np.isfinite(R_lrs) and R_lrs < 0.5 * R_hrs
    if not switched:
        print("  -> no set transition detected (R after the pulse is not < 50 % of R_HRS). Increase the pulse by 25 % (manual).")
    else:
        print(f"  -> SET happened within the pulse: set time < FWHM = {fmt_t(fwhm)} (upper limit)")
        L0, L1, Lh = np.log10(R_lrs), np.log10(R_end), np.log10(R_hrs)
        target_top = Lh if R_end > 0.8 * R_hrs else L1
        if R_end <= 0.8 * R_hrs:
            print("  -> R has NOT recovered to R_HRS by the end of the readout: relaxation longer than the window"
                  f" ({fmt_t(ta[-1] - t[p1 - 1])}); times below refer to the recovery seen so far.")
        tr = {}
        for frac in (0.5, 0.9):
            lvl = L0 + frac * (target_top - L0)
            k = np.where(np.log10(Ra) >= lvl)[0]
            tr[frac] = ta[k[0]] - t[p1 - 1] if len(k) else np.nan
        print(f"  relaxation (log R recovery from R_LRS towards R_HRS): t50 = {fmt_t(tr[0.5])}, t90 = {fmt_t(tr[0.9])}"
              " (non-exponential -> quote t50 / t90 rather than one time constant)")

    fig, axs = plt.subplots(2, 1, figsize=(9, 6.5), sharex=True)
    axs[0].plot(t * 1e6, ref, label="CH2 reference (V_IN)")
    axs[0].plot(t * 1e6, ch1, label="CH1 transmitted")
    axs[0].axvspan(t[p0] * 1e6, t[p1 - 1] * 1e6, color="orange", alpha=0.2, label="programming pulse")
    axs[0].set_ylabel("V"); axs[0].legend(fontsize=8); axs[0].grid(alpha=.3)
    m = np.isfinite(R) & (R > 0)
    axs[1].semilogy(t[m] * 1e6, R[m], ".", ms=2)
    for v, c, lab in ((R_hrs, "k", "R_HRS"), (R_lrs, "g", "R after pulse")):
        if np.isfinite(v):
            axs[1].axhline(v, color=c, ls="--", lw=0.8, label=lab)
    axs[1].set_xlabel("t (µs)"); axs[1].set_ylabel("R_M (Ohm)"); axs[1].legend(fontsize=8); axs[1].grid(alpha=.3, which="both")
    fig.suptitle(os.path.basename(path), fontsize=9); fig.tight_layout()
    png = os.path.splitext(path)[0] + "_analysis.png"
    fig.savefig(png, dpi=150)
    print("Plot saved:", png)


# =============================================================================
#  Task 5: oscillator
# =============================================================================
def cmd_osc(path, args):
    rel = read_relaxation_file(path)
    t, ref, ch1, _ = osc_columns(rel)
    vmax = np.nanmax(ref)
    burst = segments_above(ref, 0.5 * vmax)
    burst = max(burst, key=lambda s: s[1] - s[0]) if burst else (0, len(t))
    b0, b1 = burst
    tb, vb = t[b0:b1], ch1[b0:b1]
    i_ma = ch1 / Z0 * 1e3
    lo, hi = np.nanpercentile(vb, 5), np.nanpercentile(vb, 95)
    amp = hi - lo
    print(f"\nburst: {fmt_t(t[b1-1] - t[b0])} at {vmax:.3f} V (CH2); CH1 range {lo*1e3:.2f} .. {hi*1e3:.2f} mV"
          f" -> current {lo/Z0*1e3:.3f} .. {hi/Z0*1e3:.3f} mA")
    # peak detection with hysteresis: rising crossing of 70 % after falling below 30 %
    up, dn = lo + 0.7 * amp, lo + 0.3 * amp
    peaks, armed = [], True
    for k in range(len(vb)):
        if armed and vb[k] > up:
            # local maximum in the following excursion
            j = k
            while j + 1 < len(vb) and vb[j + 1] >= vb[j]:
                j += 1
            peaks.append(j); armed = False
        elif not armed and vb[k] < dn:
            armed = True
    print("\nRESULTS (oscillator)")
    if amp < 3 * np.nanstd(ch1[:max(5, b0)]) or len(peaks) < 3:
        print(f"  {len(peaks)} peak(s) found -> no clear oscillation. Change V0 (manual step 2) or R_S / C.")
    else:
        tp = tb[peaks]
        per = np.diff(tp)
        f = 1 / per.mean()
        print(f"  {len(peaks)} peaks, mean period = {fmt_t(per.mean())} ± {fmt_t(per.std(ddof=1))}")
        print(f"  frequency f = {f/1e3:.4g} kHz  (± {f * per.std(ddof=1) / per.mean() / 1e3:.2g} kHz from the period scatter)")
        print(f"  first period {fmt_t(per[0])} (often longer: C charges from 0 V), mean without it {fmt_t(per[1:].mean()) if len(per) > 1 else '-'}")
        print(f"  current peak-to-peak ≈ {amp / Z0 * 1e3:.3f} mA (CH1 on the 50 Ohm shunt)")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(t * 1e6, i_ma, lw=0.8, label="I = V_CH1 / 50 Ohm")
    if peaks:
        ax.plot(tb[peaks] * 1e6, vb[peaks] / Z0 * 1e3, "rv", ms=5, label="detected peaks")
    ax2 = ax.twinx(); ax2.plot(t * 1e6, ref, color="gray", lw=0.6, alpha=0.6); ax2.set_ylabel("CH2 drive (V)", color="gray")
    ax.set_xlabel("t (µs)"); ax.set_ylabel("I (mA)"); ax.legend(fontsize=8, loc="upper right"); ax.grid(alpha=.3)
    ax.set_title(os.path.basename(path), fontsize=9); fig.tight_layout()
    png = os.path.splitext(path)[0] + "_analysis.png"
    fig.savefig(png, dpi=150)
    print("Plot saved:", png)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("task", choices=["rt", "relax", "osc", "columns"])
    ap.add_argument("file")
    ap.add_argument("--throughput", type=float, default=1.0, help="probe throughput for recomputing R(t) (relax)")
    ap.add_argument("--recompute", action="store_true", help="recompute R(t) from CH1/CH2 instead of using the file's R")
    a = ap.parse_args()
    if a.task == "columns":
        rel = read_relaxation_file(a.file)
        print("header:", rel["header"][:300])
        for k in ("awg", "osc"):
            if k in rel:
                print(k, rel[k]["meta"][:120], "\n   columns:", rel[k]["columns"], "rows:", rel[k]["data"].shape)
        return
    {"rt": cmd_rt, "relax": cmd_relax, "osc": cmd_osc}[a.task](a.file, a)


if __name__ == "__main__":
    main()
