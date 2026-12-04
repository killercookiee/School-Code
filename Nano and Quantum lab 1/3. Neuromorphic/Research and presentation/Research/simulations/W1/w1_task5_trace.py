"""
READ ME FIRST (for the student): the oscillator of Task 5, built from our measured loop.
The generator (EMF E = 2 x the entered amplitude, 50 Ohm source) charges C through R_S. While R5C5 is insulating it
leaks a current that grows faster than linearly with voltage (the measured HRS branch of Task 2), so
    (C + C_P) dV/dt = (E - V)/(R_S + 50 Ohm) - I_HRS(V).
When the device voltage reaches V_set it turns metallic, holds about 0.23 V + 90 Ohm x I, and empties C in a spike of
~0.1-0.3 us, the only current that the 50 Ohm shunt on CH1 sees; when the current drops below I_hold it turns
insulating again and the cycle repeats. Measured inputs (R5C5): V_set 2.785 V (mean of 4 loops, drift 2.67-2.90 V),
V_reset 0.29 V, I_hold 0.67 mA, the HRS I(V); assumed: 0.1 nF cable, 0.12 us dead time (device 2p2).
Prediction to check on the bench: spikes every 18.6 us (54 kHz, 40-64 kHz over the V_set drift), 0.4-0.9 V on CH1.
Things to try: the arguments of simulate(): Ve (entered amplitude; 2.0 V = 4 V EMF), RS, C, CP, vset, ron.
Entering 4 V (8 V EMF) should latch the device in the metallic state.
Caveat: quasi-static two-state model, LRS at mA currents never measured, no thermal memory; nothing was measured.

w1_task5_trace.py : predicted CH1 trace of Task 5 in the circuit of the lab manual (Fig. III.5.1).

Circuit (manual Fig. III.5.1, element by element, plus the parts the manual does not draw):
    AWG (EMF E, source resistance R_G = 50 Ohm)  ->  R_S  ->  node A
    node A -> C -> ground                     (C in the BNC box; C_P = cable capacitance on node A, ASSUMED)
    node A -> VO2 device -> node B
    node B -> 50 Ohm shunt -> ground          (the 50 Ohm on the T-piece of OSC CH1; OSC input HighZ)
    CH1 = 50 Ohm * I_device                   (the capacitor current does NOT pass the shunt)

Drive: the pre-pulse of the relaxation program used as a burst of entered amplitude V_e and length N samples
at 30 MSa/s.  The program sets the AWG load to 50 Ohm (awg_load_ohm=50 in every saved file), so the entered
amplitude is the voltage INTO 50 Ohm and the EMF is E = 2 V_e (checked on the CH2 reference of the saved
Task-4 files: 0.40 V entered -> 0.398 V on CH2; 5.0 V entered -> 5.05 V on CH2 into 50 Ohm).

Device: the G3c quasi-static two-state model of R5C5 (Research/simulations/G3c/vo2dev.py, imported unchanged):
    HRS  I = i_hrs(V_dev)  (fit to the measured insulating branch, 3 cycles)
    set when V_dev >= V_set (mean of 4 loops 2.785 V; drift 2.67-2.90 V)
    LRS  V_dev = V_H + r_on I  (V_H = 0.23 V, r_on = 90 Ohm, chosen in G3c to land on the measured reset point)
    reset when I < I_hold = 0.67 mA; no new set for a dead time 0.12 us (t50 of device 2p2).
Variant "ohmic LRS" (as in chapter C1): V_H = 0, r_on = 300 Ohm.
Everything here is a model; nothing in Task 5 was measured.
"""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "G3c"))
import vo2dev as vd  # noqa: E402  (G3c device model, unchanged)

R_G = 50.0       # AWG output impedance (Siglent data sheet: 50 Ohm typ.)
R_SH = 50.0      # shunt on the OSC CH1 T-piece
FS = 30e6        # AWG effective sampling rate (program default)


def i_hrs_node(VA):
    """device current in the HRS for node voltage VA (device + 50 Ohm shunt in series); 3 fixed-point steps"""
    I = vd.i_hrs(VA)
    for _ in range(4):
        I = vd.i_hrs(VA - R_SH * I)
    return I


def simulate(Ve=2.0, RS=10e3, C=1e-9, CP=0.1e-9, nsamp=15000, vset=vd.VSET, vh=vd.V_H, ron=vd.R_ON,
             ihold=vd.I_HOLD, dead=vd.T_TH, t_end=None, dt=2e-9):
    E0 = 2.0 * Ve
    Tb = nsamp / FS
    t_end = Tb + 20e-6 if t_end is None else t_end
    n = int(t_end / dt)
    t = np.arange(n) * dt
    VA = np.zeros(n); I = np.zeros(n); state = np.zeros(n, int)
    Ct = C + CP
    v = 0.0; s = 0; t_last_reset = -1.0
    sets, resets = [], []
    for k in range(n):
        E = E0 if t[k] < Tb else 0.0
        if s == 0:
            idev = i_hrs_node(v)
            vdev = v - R_SH * idev
            if vdev >= vset and (t[k] - t_last_reset) > dead:
                s = 1; sets.append(t[k])
        if s == 1:
            idev = max((v - vh) / (ron + R_SH), 0.0)
            if idev < ihold:
                s = 0; resets.append(t[k]); t_last_reset = t[k]
                idev = i_hrs_node(v)
        VA[k] = v; I[k] = idev; state[k] = s
        dv = ((E - v) / (RS + R_G) - idev) / Ct * dt
        if s == 1:   # stiff discharge: exact exponential step for the LRS branch
            g = 1.0 / (RS + R_G) + 1.0 / (ron + R_SH)
            vinf = (E / (RS + R_G) + vh / (ron + R_SH)) / g
            v = vinf + (v - vinf) * np.exp(-g * dt / Ct)
        else:
            v = v + dv
    return dict(t=t, VA=VA, I=I, state=state, sets=np.array(sets), resets=np.array(resets), E0=E0, Tb=Tb,
                Ve=Ve, RS=RS, C=C, CP=CP, ron=ron, vh=vh, vset=vset, ihold=ihold)


def analyse(r):
    t, I, VA, st = r["t"], r["I"], r["VA"], r["state"]
    dt = t[1] - t[0]
    sets = r["sets"]
    out = dict(Ve=r["Ve"], E0=r["E0"], n_spikes=len(sets))
    if len(sets) < 3:
        out["oscillates"] = False
        out["I_end_mA"] = 1e3 * I[(t < r["Tb"]) & (t > r["Tb"] - 2e-6)].mean()
        out["CH1_end_mV"] = out["I_end_mA"] * 50
        out["first_set_us"] = 1e6 * sets[0] if len(sets) else None
        return out
    T = np.diff(sets)
    Tss = T[1:] if len(T) > 2 else T          # drop the first interval? (first interval = first-to-second set)
    out.update(oscillates=True, first_set_us=1e6 * sets[0], T1_us=1e6 * T[0], T_us=1e6 * Tss.mean(),
               f_kHz=1e-3 / Tss.mean(), T_sd_ns=1e9 * Tss.std())
    # one full period after the second set
    a, b = sets[1], sets[2]
    m = (t >= a - 1e-9) & (t < b - 1e-9)
    Ip, Vp, sp = I[m], VA[m], st[m]
    vdev = np.where(sp == 1, r["vh"] + r["ron"] * Ip, Vp - R_SH * Ip)
    out["I_peak_mA"] = 1e3 * Ip.max()
    out["CH1_peak_mV"] = 50 * out["I_peak_mA"]
    lrs = sp == 1
    out["t_LRS_us"] = 1e6 * lrs.sum() * dt
    out["duty_pct"] = 100 * lrs.sum() * dt / (b - a)
    half = Ip > 0.5 * Ip.max()
    out["FWHM_ns"] = 1e9 * half.sum() * dt
    out["Q_spike_nC"] = 1e9 * Ip[lrs].sum() * dt
    out["E_dev_spike_nJ"] = 1e9 * (vdev[lrs] * Ip[lrs]).sum() * dt
    out["E_shunt_spike_nJ"] = 1e9 * (R_SH * Ip[lrs] ** 2).sum() * dt
    out["E_dev_period_nJ"] = 1e9 * (vdev * Ip).sum() * dt
    out["E_src_period_nJ"] = 1e9 * (r["E0"] * (r["E0"] - Vp) / (r["RS"] + R_G)).sum() * dt
    hr = ~lrs
    out["CH1_leak_after_reset_mV"] = 50e3 * Ip[hr][:50].mean()
    out["CH1_leak_before_set_mV"] = 50e3 * Ip[hr][-20:].mean()
    out["VA_min_V"] = Vp.min(); out["VA_max_V"] = Vp.max()
    Ct = r["C"] + r["CP"]
    out["E_C_nJ"] = 1e9 * 0.5 * Ct * (out["VA_max_V"] ** 2 - out["VA_min_V"] ** 2)
    out["E_C_1nF_nominal_nJ"] = 1e9 * 0.5 * 1e-9 * (2.79 ** 2 - 0.29 ** 2)
    out["periods_in_burst"] = len(sets)
    return out


def main():
    res = {}
    print("== design point: entered 2.0 V (EMF 4.0 V), RS 10 kOhm, C 1 nF, CP 0.1 nF, 15000 samples (500 us)")
    base = simulate(Ve=2.0)
    res["design"] = analyse(base)
    for k, v in res["design"].items():
        print(f"  {k:26s} {v}")
    np.savez_compressed(os.path.join(HERE, "trace_design.npz"), t=base["t"][::5], I=base["I"][::5],
                        VA=base["VA"][::5], st=base["state"][::5], Tb=base["Tb"], E0=base["E0"])

    print("== same, CP = 0 (to compare with G3c's 60 kHz)")
    res["design_CP0"] = analyse(simulate(Ve=2.0, CP=0.0, nsamp=6000))
    print("  f_kHz", res["design_CP0"].get("f_kHz"))

    print("== ohmic LRS variant (C1): V_H = 0, r_on = 300 Ohm")
    r2 = simulate(Ve=2.0, vh=0.0, ron=300.0, nsamp=6000)
    res["ohmic_LRS"] = analyse(r2)
    for k in ("f_kHz", "I_peak_mA", "CH1_peak_mV", "FWHM_ns", "duty_pct", "E_dev_spike_nJ", "E_shunt_spike_nJ"):
        print(f"  {k:26s} {res['ohmic_LRS'].get(k)}")

    print("== V_set drift 2.67 / 2.90 V")
    for vs in (2.673, 2.896):
        a = analyse(simulate(Ve=2.0, vset=vs, nsamp=6000))
        res[f"vset_{vs}"] = a
        print(f"  V_set {vs}: oscillates {a['oscillates']} f_kHz {a.get('f_kHz')} spikes {a['n_spikes']}")

    print("== drive sweep (entered amplitude V_e; EMF = 2 V_e)")
    sweep = []
    for Ve in np.arange(1.7, 3.81, 0.1):
        a = analyse(simulate(Ve=Ve, nsamp=3000, dt=4e-9))
        sweep.append(dict(Ve=round(Ve, 2), E0=round(2 * Ve, 2), f_kHz=a.get("f_kHz"), osc=a["oscillates"],
                          n=a["n_spikes"], CH1_end_mV=a.get("CH1_end_mV")))
        print("  ", sweep[-1])
    res["sweep"] = sweep

    print("== entered 4.0 V by mistake (EMF 8 V), I_hold 0.67 mA and 0.96 mA (loop 2)")
    for ih in (0.67e-3, 0.964e-3):
        a = analyse(simulate(Ve=4.0, ihold=ih, nsamp=3000))
        res[f"Ve4_ihold_{ih*1e3:.2f}"] = a
        print(f"  I_hold {ih*1e3:.2f} mA:", {k: a.get(k) for k in ('oscillates', 'n_spikes', 'f_kHz', 'CH1_end_mV')})

    print("== capacitance: C = 0.47, 2.2 nF at design point")
    for Cx in (0.47e-9, 2.2e-9):
        a = analyse(simulate(Ve=2.0, C=Cx, nsamp=6000))
        res[f"C_{Cx*1e9:.2f}nF"] = a
        print(f"  C {Cx*1e9:.2f} nF: f_kHz {a.get('f_kHz')} I_peak {a.get('I_peak_mA')}")

    # burst budget and jitter statistics
    Tp = res["design"]["T_us"]
    res["budget"] = dict(max_samples=16384, max_burst_us=16384 / FS * 1e6,
                         periods_in_max_burst=16384 / FS * 1e6 / Tp,
                         samples_per_period=Tp * 1e-6 * FS,
                         rel_err_of_SD_N29=1 / np.sqrt(2 * 28))
    print("== budget", res["budget"])

    # what the program would record: 760 points over the view window (seen in every saved file)
    for win in (100e-6, 300e-6):
        dts = win / 760
        res[f"record_{int(win*1e6)}us"] = dict(dt_ns=dts * 1e9)
        print(f"  760 points over {win*1e6:.0f} us: one point every {dts*1e9:.0f} ns")
    with open(os.path.join(HERE, "w1_results.json"), "w") as f:
        json.dump(res, f, indent=1, default=float)
    print("saved w1_results.json")


if __name__ == "__main__":
    main()
