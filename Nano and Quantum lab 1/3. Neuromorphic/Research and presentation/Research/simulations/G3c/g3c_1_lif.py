"""
g3c_1_lif.py : leaky integrate-and-fire neuron from ONE volatile VO2 switch (device R5C5).

Circuit: input current I_in into a node with a capacitor C to ground and the device to ground.
  insulating device = leak (measured nonlinear I(V)), fire = set at V_set, the metallic device then
  discharges C to the reset point (V_reset, I_hold), then the device is insulating again.
Compares (i) the textbook LIF with a constant 40 kOhm leak and (ii) the measured leak, gives the
f-I curve (rheobase, excitation block), the bench version (voltage V0 through a series resistor R_S,
i.e. the Task-5 oscillator of the lab manual), time constants and energy per spike versus C.

Run:  python g3c_1_lif.py      (any folder; about 10 s)
Writes: figures/G3c/G3c_lif_fI.{pdf,png}, figures/G3c/G3c_energy.{pdf,png}
"""
import numpy as np
import matplotlib.pyplot as plt
import vo2dev as m

print("HRS fit (pooled 3 cycles): R0 = %.1f kOhm, V1 = %.2f V, p = %.2f" % (m.HRS_P[0] / 1e3, m.HRS_P[1], m.HRS_P[2]))
print("   per cycle R0 (kOhm):", np.round(m.HRS_PER[:, 0] / 1e3, 1), " V1:", np.round(m.HRS_PER[:, 1], 2),
      " p:", np.round(m.HRS_PER[:, 2], 2))
print("V_set = %.3f +- %.3f V (mean, SD of 4 loops)" % (m.VSET, m.VSET_SD))
print("R_on (derived) = %.0f Ohm" % m.R_ON)

# ---------- rheobase: the smallest DC current that ever reaches V_set ----------
irh_const = m.VSET / m.R_CONST
irh_meas = float(m.i_hrs(m.VSET))
print("rheobase: constant 40 kOhm leak: %.1f uA ; measured leak (fit at V_set): %.1f uA ;"
      " measured I just before set: %.1f +- %.1f uA (mean, SD of 4 loops)"
      % (irh_const * 1e6, irh_meas * 1e6, m.ISET_LOOPS.mean() * 1e6, m.ISET_LOOPS.std(ddof=1) * 1e6))
print("chord resistance at set: %.1f kOhm ; differential resistance at set (fit): %.1f kOhm"
      % (m.VSET / irh_meas / 1e3, 1 / ((m.i_hrs(m.VSET + 1e-3) - m.i_hrs(m.VSET - 1e-3)) / 2e-3) / 1e3))
print("upper edge of the firing window (latch-up, I_in > I_hold): %.2f mA (0.96 mA in one loop)" % (m.I_HOLD * 1e3))

C = 1e-9
I = np.linspace(20e-6, 0.8e-3, 600)
f_meas = np.array([1 / m.isi(i, C) for i in I])
f_const = np.array([1 / m.isi(i, C, leak="const") for i in I])
k = np.nanargmax(f_meas)
print("C = 1 nF: max rate %.0f kHz at I_in = %.2f mA (measured leak); rate at 2x rheobase: %.1f kHz"
      % (f_meas[k] / 1e3, I[k] * 1e3, 1e-3 / m.isi(2 * irh_meas, C)))
for i in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3, 0.5e-3):
    print("   I_in = %.2f mA: t_charge = %.2f us, t_discharge = %.3f us, f = %.1f kHz (const-R model %.1f kHz)"
          % (i * 1e3, m.t_charge(i, C) * 1e6, m.t_discharge(i, C) * 1e6, 1e-3 / m.isi(i, C),
             1e-3 / m.isi(i, C, leak="const")))

# ---------- bench version: V0 through R_S (Task 5 of the manual) ----------
V0 = np.linspace(2.8, 9.0, 400)
bench = {}
for RS in (4.7e3, 10e3, 22e3):
    bench[RS] = np.array([1 / m.isi(v / RS, C, R_par=RS) for v in V0])
for RS, v in ((10e3, 4.0), (10e3, 5.0), (22e3, 6.0), (4.7e3, 3.2)):
    tc = m.t_charge(v / RS, C, R_par=RS); td = m.t_discharge(v / RS, C, R_par=RS)
    # sensitivity to the drift of V_set: first loop (2.90 V) and last loop (2.67 V)
    fh = 1 / m.isi(v / RS, C, vset=2.896, R_par=RS); fl = 1 / m.isi(v / RS, C, vset=2.673, R_par=RS)
    print("bench R_S = %.1f kOhm, C = 1 nF, V0 = %.1f V: t_charge %.2f us, t_dis %.3f us -> f = %.1f kHz"
          " (V_set 2.90 V: %.1f kHz, 2.67 V: %.1f kHz)" % (RS / 1e3, v, tc * 1e6, td * 1e6,
                                                          1e-3 / (tc + td + m.T_TH), fh / 1e3, fl / 1e3))
# Thevenin check of the threshold: V0 needed so that the node can reach V_set at all
for RS in (4.7e3, 10e3, 22e3):
    v0min = m.VSET + RS * irh_meas
    v0max = m.VRESET + RS * m.I_HOLD
    print("   R_S = %.1f kOhm: oscillates for %.2f V < V0 < %.2f V" % (RS / 1e3, v0min, v0max))

# ---------------- figure 1: leak, f-I, bench ----------------
fig, ax = m.grid_2_1()
for (V, Ib), col, ls, lab in zip(m.hrs_branches(), (m.C_BLUE, m.C_ORANGE, m.C_GREEN), ("o", "s", "^"),
                                 ("cycle 1", None, None)):
    ax[0].plot(V[::4], Ib[::4] * 1e6, ls, ms=3, mfc="none", color=col, label=("data, 3 cycles" if lab else None))
vv = np.linspace(0, 3.0, 300)
ax[0].plot(vv, m.i_hrs(vv) * 1e6, "-", color="k", lw=1.4, label="fit")
ax[0].plot(vv, vv / m.R_CONST * 1e6, "--", color=m.C_VERM, label=r"40 k$\Omega$")
ax[0].axvline(m.VSET, color=m.C_GREY, ls=":", lw=1.2)
ax[0].text(m.VSET - 0.05, 4, r"$V_\mathrm{set}$", ha="right", color=m.C_GREY)
ax[0].set_xlabel("Device bias $V$ (V)"); ax[0].set_ylabel(r"HRS current $I$ ($\mu$A)")
ax[0].set_xlim(0, 3.0); ax[0].set_ylim(0, 130); ax[0].legend(loc="upper left")

ax[1].plot(I * 1e3, f_meas / 1e3, "-", color="k", label="measured leak")
ax[1].plot(I * 1e3, f_const / 1e3, "--", color=m.C_VERM, label=r"40 k$\Omega$")
ax[1].axvspan(0, irh_meas * 1e3, color=m.C_SKY, alpha=0.25, lw=0)
ax[1].axvspan(m.I_HOLD * 1e3, 0.8, color=m.C_ORANGE, alpha=0.25, lw=0)
ax[1].set_xlabel(r"Input current $I_\mathrm{in}$ (mA)"); ax[1].set_ylabel("Firing rate (kHz)")
ax[1].set_xlim(0, 0.8); ax[1].set_ylim(0, None); ax[1].legend(loc="lower right", bbox_to_anchor=(0.86, 0.0), handlelength=1.6)

for (RS, f), col, ls in zip(bench.items(), (m.C_BLUE, m.C_GREEN, m.C_PURPLE), ("-", "--", "-.")):
    ax[2].plot(V0, f / 1e3, ls, color=col, label=r"$R_\mathrm{S}$ = %.1f k$\Omega$" % (RS / 1e3))
ax[2].set_xlabel(r"Drive voltage $V_0$ (V)"); ax[2].set_ylabel("Frequency (kHz)")
ax[2].set_xlim(2.8, 9); ax[2].set_ylim(0, 230); ax[2].legend(loc="upper left", ncol=1)
for a, l in zip(ax, "abc"):
    m.panel(a, l)
fig.tight_layout(w_pad=1.5)
m.save(fig, "G3c_lif_fI")

# ---------------- figure 2: time constants and energy per spike vs C ----------------
Cs = np.logspace(-12, -9, 40)
i_op = 1.5 * irh_meas
E_tot, E_cap, tm_hi, tm_lo, td_, isi_ = [], [], [], [], [], []
for c in Cs:
    e, ec = m.energy_per_spike(i_op, c)
    E_tot.append(e); E_cap.append(ec)
    td_.append(m.t_discharge(i_op, c)); isi_.append(m.isi(i_op, c))
E_tot, E_cap = np.array(E_tot), np.array(E_cap)
for c in (1e-12, 1e-11, 1e-10, 1e-9):
    e, ec = m.energy_per_spike(i_op, c)
    print("C = %6.0f pF: tau_m = %.2f-%.2f us (chord 49-31 kOhm), E_cap = %.3g J, E_total(1.5 x rheobase) = %.3g J,"
          " ratio %.1f, ISI %.3g s" % (c * 1e12, c * 31e3 * 1e6, c * 49e3 * 1e6, ec, e, e / ec, m.isi(i_op, c)))
e3, _ = m.energy_per_spike(3 * irh_meas, 1e-9)
print("C = 1 nF, I_in = 3 x rheobase: E_total = %.3g J" % e3)
Pleak = m.VSET * irh_meas
print("leak power at threshold: %.2f mW" % (Pleak * 1e3))

fig, ax = plt.subplots(2, 1, figsize=(8.0, 8.0))
ax[0].loglog(Cs * 1e12, Cs * 49e3 * 1e6, "-", color=m.C_BLUE, label=r"$R_\mathrm{HRS}C$, 49 k$\Omega$ (low bias)")
ax[0].loglog(Cs * 1e12, Cs * 31e3 * 1e6, "--", color=m.C_BLUE, label=r"$R_\mathrm{HRS}C$, 31 k$\Omega$ (at set)")
ax[0].loglog(Cs * 1e12, np.array(td_) * 1e6, "-.", color=m.C_VERM, label="discharge (spike) time")
ax[0].loglog(Cs * 1e12, np.array(isi_) * 1e6, ":", color="k", lw=2, label=r"ISI at 1.5$\times$ rheobase")
ax[0].axhspan(0.12, 1.05, color=m.C_GREY, alpha=0.2, lw=0)
ax[0].text(35, 0.25, "measured $t_{50}$ (device 2p2)", fontsize=12)
ax[0].set_xlabel("Capacitance $C$ (pF)"); ax[0].set_ylabel(r"Time ($\mu$s)")
ax[0].set_ylim(1e-4, 3e3); ax[0].legend(loc="upper left", ncol=2, fontsize=12, columnspacing=1.0)
ax[1].loglog(Cs * 1e12, E_tot, "-", color="k", label=r"from source, 1.5$\times$ rheobase")
ax[1].loglog(Cs * 1e12, E_cap, "--", color=m.C_VERM, label=r"$C(V_\mathrm{set}^2-V_\mathrm{reset}^2)/2$")
ax[1].axhline(5.6e-15, color=m.C_GREEN, ls="-.", label="brain, 5.6 fJ (Yi 2018)")
ax[1].axhline(0.1e-12, color=m.C_PURPLE, ls=":", lw=2, label="target 0.1 pJ (Yi 2018)")
ax[1].axvspan(1, 30, color=m.C_GREY, alpha=0.2, lw=0)
ax[1].text(1.2, 1e-12, "outside model", fontsize=12)
ax[1].set_xlabel("Capacitance $C$ (pF)"); ax[1].set_ylabel("Energy per spike (J)")
ax[1].set_ylim(1e-15, 1e-5); ax[1].legend(loc="upper left", ncol=2, fontsize=12, columnspacing=1.0)
ax[0].axvspan(1, 30, color=m.C_GREY, alpha=0.12, lw=0)
for a, l in zip(ax, "ab"):
    m.panel(a, l)
fig.tight_layout(h_pad=1.0)
m.save(fig, "G3c_energy")
