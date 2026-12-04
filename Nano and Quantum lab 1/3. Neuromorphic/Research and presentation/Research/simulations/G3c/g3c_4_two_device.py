"""
g3c_4_two_device.py : two-device VO2 spike generator in the spirit of Yi et al., Nat. Commun. 9, 4661 (2018).

Topology (BORROWED from Yi 2018, Fig. 1c / 2a; also Pickett 2013):
    I_in -> node 1 ("Na" channel): C1 to ground, device X1 to the negative supply -E
    node 1 -- R_L2 -- node 2 ("K" channel, output): C2 to ground, device X2 to the positive supply +E
  (With an ideal current-source input, Yi's input resistor R_L1 drops out of the equations.)
  X1 and X2 are two copies of OUR device model (vo2dev: measured leak, V_set 2.79 V, LRS clamp, reset at
  I_hold 0.67 mA, symmetric in polarity).
Element values:
  * C1 = 5 nF, C2 = 2 nF and the ~1 nF cable stray capacitance added to each: Yi Supplementary Table 2,
    'tonic spike' row (BORROWED).  Bursting: C2 = 0 (+1 nF stray), C1 = 20 nF, R_L2 = 10 kOhm: Yi's
    'tonic burst' row (C1 5-30 nF, BORROWED).
  * R_L2 = 4.7 kOhm (lab set; Yi used 5 kOhm).
  * E = 2.65 V: CHOSEN BY US.  Yi used +-1.5 V for devices with 0.4-1.3 V thresholds; we scale E so that at
    rest each of our devices sits at about 90 % of its set voltage.
Nothing here was tuned to match a measured waveform (there is none for our devices).
Run:  python g3c_4_two_device.py   (any folder; < 1 min)
Writes: figures/G3c/G3c_two_device.{pdf,png}
"""
import numpy as np
import matplotlib.pyplot as plt
import vo2dev as m

E = 2.65
STRAY = 1e-9


def dev_current(u, on):
    """current through a device with voltage u across it; on = metallic"""
    if on:
        a = abs(u)
        return np.sign(u) * max(a - m.V_H, 0.0) / m.R_ON
    return float(m.i_hrs(u))


def simulate(I_in_fn, C1, C2, RL2=4.7e3, T=400e-6, dt=8e-9, rec=5):
    n = int(T / dt)
    v1 = v2 = 0.0
    # start from the resting point: relax a little first with no input
    on1 = on2 = False
    out = np.empty((n // rec + 1, 4))
    for k in range(n):
        t = k * dt
        u1 = v1 + E                     # across X1 (node 1 to -E)
        u2 = v2 - E                     # across X2 (node 2 to +E)
        # switching rules
        if not on1 and abs(u1) >= m.VSET:
            on1 = True
        if not on2 and abs(u2) >= m.VSET:
            on2 = True
        i1 = dev_current(u1, on1)
        i2 = dev_current(u2, on2)
        if on1 and abs(i1) < m.I_HOLD:
            on1 = False; i1 = float(m.i_hrs(u1))
        if on2 and abs(i2) < m.I_HOLD:
            on2 = False; i2 = float(m.i_hrs(u2))
        icpl = (v1 - v2) / RL2
        v1 += dt * (I_in_fn(t) - icpl - i1) / C1
        v2 += dt * (icpl - i2) / C2
        if k % rec == 0:
            out[k // rec] = (t, v1, v2, on1 + 2 * on2)
    return out[: n // rec]


def spikes(tr, thr=1.0):
    """spike times = upward crossings of the output (node 2) through 1.0 V (about mid-swing)"""
    v = tr[:, 2]
    idx = np.where((v[:-1] < thr) & (v[1:] >= thr))[0]
    return tr[idx, 0]


if __name__ == "__main__":
    C1, C2 = 5e-9 + STRAY, 2e-9 + STRAY
    rest = simulate(lambda t: 0.0, C1, C2, T=100e-6)
    print("rest (no input): V1 = %.3f V, V2 = %.3f V, |u1| = %.2f V, |u2| = %.2f V (V_set %.2f V)"
          % (rest[-1, 1], rest[-1, 2], rest[-1, 1] + E, E - rest[-1, 2], m.VSET))
    res = {}
    for I in (0.0, 20e-6, 30e-6, 40e-6, 60e-6, 80e-6, 100e-6, 120e-6, 150e-6, 300e-6):
        step = lambda t, I=I: I if t > 20e-6 else 0.0
        tr = simulate(step, C1, C2, T=400e-6)
        sp = spikes(tr[tr[:, 0] > 25e-6])
        isi = np.diff(sp)
        res[I] = (tr, sp)
        print("tonic set: I_in = %3.0f uA: %d spikes in 375 us, median ISI %s, output swing %.2f..%.2f V"
              % (I * 1e6, len(sp), ("%.1f us" % (np.median(isi) * 1e6)) if len(isi) else "-",
                 tr[tr[:, 0] > 25e-6, 2].min(), tr[tr[:, 0] > 25e-6, 2].max()))
    # onset of tonic firing in fine steps (class of excitability), long window
    for I in (31e-6, 33e-6, 35e-6, 37e-6, 39e-6):
        step = lambda t, I=I: I if t > 20e-6 else 0.0
        tr = simulate(step, C1, C2, T=1.5e-3, dt=1e-8)
        sp = spikes(tr[tr[:, 0] > 25e-6])
        r = (len(sp) - 1) / (sp[-1] - sp[0]) / 1e3 if len(sp) > 2 else 0.0
        print("onset sweep: I_in = %.0f uA: %d spikes in 1.5 ms, rate %.1f kHz" % (I * 1e6, len(sp), r))
    # bursting attempt with Yi's tonic-burst element ratio
    Cb1, Cb2 = 20e-9 + STRAY, 0.0 + STRAY
    burst = {}
    for I in (60e-6, 100e-6, 200e-6):
        step = lambda t, I=I: I if t > 20e-6 else 0.0
        trb = simulate(step, Cb1, Cb2, RL2=10e3, T=600e-6)
        spb = spikes(trb[trb[:, 0] > 25e-6])
        isi = np.diff(spb)
        cvb = isi.std() / isi.mean() if len(isi) > 2 else np.nan
        burst[I] = (trb, spb)
        if len(isi) > 2:
            gap = isi > 3 * isi.min()
            nb = np.diff(np.r_[0, np.where(gap)[0] + 1, len(spb)])
            print("     spikes per burst %s, intra-burst ISI %.1f us, inter-burst gaps %s us"
                  % (nb.tolist(), np.median(isi[~gap]) * 1e6, np.round(isi[gap] * 1e6).tolist()))
        print("burst set (C1 = 21 nF, C2 = 1 nF stray, R_L2 = 10 k): I_in = %.0f uA: %d spikes, ISI min %.1f max %.1f us, CV %.2f"
              % (I * 1e6, len(spb), isi.min() * 1e6 if len(isi) else np.nan, isi.max() * 1e6 if len(isi) else np.nan, cvb))

    # ---------------- figure ----------------
    fig, ax = m.grid_2_1()
    Ishow = 100e-6
    tr, sp = res[Ishow]
    ax[0].plot(tr[:, 0] * 1e6, tr[:, 2], "-", color="k", label="output $V_2$ (K node)")
    ax[0].plot(tr[:, 0] * 1e6, tr[:, 1], "--", color=m.C_VERM, lw=1.2, label="$V_1$ (Na node)")
    ax[0].axvline(20, color=m.C_GREY, ls=":")
    ax[0].set_xlim(0, 200); ax[0].set_xlabel(r"Time ($\mu$s)"); ax[0].set_ylabel("Node voltage (V)")
    # zoom on one spike
    if len(sp) > 2:
        t0 = sp[1]
        mk = (tr[:, 0] > t0 - 6e-6) & (tr[:, 0] < t0 + 26e-6)
        ax[1].plot((tr[mk, 0] - t0) * 1e6, tr[mk, 2], "-", color="k", label="$V_2$")
        ax[1].plot((tr[mk, 0] - t0) * 1e6, tr[mk, 1], "--", color=m.C_VERM, lw=1.2, label="$V_1$")
        st = tr[mk, 3].astype(int)
        y0 = ax[1].get_ylim()[0]
        ax[1].fill_between((tr[mk, 0] - t0) * 1e6, -3.2, -3.0, where=(st & 1) > 0, color=m.C_ORANGE, lw=0,
                           label="X1 metallic")
        ax[1].fill_between((tr[mk, 0] - t0) * 1e6, -3.45, -3.25, where=(st & 2) > 0, color=m.C_BLUE, lw=0,
                           label="X2 metallic")
    ax[1].set_xlabel(r"Time from spike ($\mu$s)"); ax[1].set_ylabel("Node voltage (V)")
    ax[1].set_ylim(-5.6, 2.8); ax[1].legend(loc="lower center", ncol=2, fontsize=11, columnspacing=0.8, handlelength=1.4)
    trb, spb = burst[100e-6]
    ax[2].plot(trb[:, 0] * 1e6, trb[:, 2], "-", color=m.C_PURPLE, lw=1.3)
    ax[2].axvline(20, color=m.C_GREY, ls=":")
    ax[2].set_xlim(0, 600); ax[2].set_xlabel(r"Time ($\mu$s)"); ax[2].set_ylabel("Output $V_2$ (V)")
    for a, l in zip(ax, "abc"):
        m.panel(a, l)
    fig.tight_layout(w_pad=1.2)
    m.save(fig, "G3c_two_device")
