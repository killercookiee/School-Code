"""Slide version of the predicted Task-5 CH1 trace (slide 16): task5_predicted_trace.png / .pdf in assets.

    /Users/killercookie/neuro_venv/bin/python figs_task5_trace.py

The model result is NOT recomputed here: the trace and its numbers are read (read only) from the study file,
Research/simulations/W1/trace_design.npz and w1_results.json (written by w1_task5_trace.py, chapter W1, checked in
Research/notes/W1_check.md). The study-file plot (Research/simulations/W1/w1_plot_trace.py) is left as it is; this
script only draws the slide picture in the deck's style.

Review round 2 (25 Nov 2026):
  * the spike height is given as the range of the two LRS models of W1 (clamp: 0.9 V / 18 mA; ohmic 300 Ohm:
    0.4 V / 8 mA), because the LRS was never measured above 2 mA;
  * the spike label and the period label sit in a band above the spike tops, inside the panel: neither touches
    a spike or the panel edge;
  * white panel background (style file), T, f and t in italics (mathtext);
  * the canvas has the shape of its slot on slide 16 (5.8 x 3.8 in), so the 13 pt type is shown at about 94 %.
"""
import json
import os

import numpy as np

from style import INK, SLATE, HOT, COLD, GREEN, save, update_assets, plt

HERE = os.path.dirname(os.path.abspath(__file__))
W1 = os.path.normpath(os.path.join(HERE, "..", "..", "..", "Research", "simulations", "W1"))
SCRIPT = "Presentation/build/figures/figs_task5_trace.py"


def fig_task5_trace():
    d = np.load(os.path.join(W1, "trace_design.npz"))
    with open(os.path.join(W1, "w1_results.json"), encoding="utf-8") as fh:
        R = json.load(fh)
    dz, oh = R["design"], R["ohmic_LRS"]
    t = d["t"] * 1e6                      # us
    ch1 = d["I"] * 50 * 1e3               # mV on the 50 Ohm shunt
    T, fk = dz["T_us"], dz["f_kHz"]
    pk_hi, pk_lo = dz["CH1_peak_mV"] / 1e3, oh["CH1_peak_mV"] / 1e3          # V: clamp LRS, ohmic LRS
    leak = dz["CH1_leak_before_set_mV"]
    t0 = dz["first_set_us"]
    tmax = 80
    m = t <= tmax

    f, (a1, a2) = plt.subplots(2, 1, figsize=(6.2, 4.05), sharex=True, gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.16))
    # ---- top: the spikes
    a1.plot(t[m], ch1[m], color=HOT, lw=1.6)
    a1.set_xlim(-3, tmax); a1.set_ylim(-40, 1760)
    a1.set_yticks([0, 500, 1000])
    a1.set_ylabel("CH1 voltage on the\n50 Ω shunt (mV)")
    # all labels sit in the band above the spike tops (0.92 V), so none touches a spike
    a1.text(-1.5, 1710, f"spikes {pk_lo:.1f}–{pk_hi:.1f} V\n(LRS at mA not measured)", ha="left", va="top", fontsize=13,
            color=INK, linespacing=1.25)
    # the period: double arrow between the third and the fourth spike, its label above the arrow, inside the panel
    t1, t2 = t0 + 2 * T, t0 + 3 * T
    a1.annotate("", xy=(t1, 1180), xytext=(t2, 1180),
                arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0))
    # [finishing pass] no symbols here: T is the temperature on the result slides, and f was named nowhere
    a1.text(tmax - 0.5, 1710, f"period {T:.1f} µs: {fk:.0f} kHz", ha="right", va="top", fontsize=13, color=INK)
    # ---- bottom: zoom on the leak ramp between the spikes
    a2.plot(t[m], ch1[m], color=COLD, lw=2.0)
    a2.set_ylim(-0.3, 6.4); a2.set_xlim(-3, tmax)
    a2.set_yticks([0, 2.5, 5.0])
    a2.set_ylabel("CH1, zoom (mV)")
    a2.set_xlabel(r"Time after the burst edge, $t$ (µs)")
    a2.axhline(leak, color=GREEN, ls="--", lw=1.4)
    a2.text(-1.5, 5.45, f"leak before the set: {leak:.1f} mV ({leak / 50 * 1000:.0f} µA)", ha="left", va="center",
            fontsize=13, color=GREEN, bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
    f.align_ylabels()
    save(f, "task5_predicted_trace")

    return [dict(
        file="task5_predicted_trace.png", kind="data", size="half (custom canvas 6.2 x 4.05 in: the slot of slide 16)",
        shows="Model prediction of the CH1 trace of Task 5 for R5C5 (2.0 V entered, 10 kOhm, 1 nF + 0.1 nF of cable): "
              "discharge spikes every 18.6 us (54 kHz) on a 0.3-4.4 mV leak ramp. The spike height is given as the range "
              "of the two LRS models of chapter W1 (the LRS was not measured above 2 mA).",
        quantities=["CH1: voltage on the 50-ohm shunt = 50 ohm x device current (mV)",
                    "t: time after the burst edge (us)"],
        numbers={"frequency": f"{fk:.0f} kHz (model of the manual's bench circuit with 0.1 nF of cable; 40-64 kHz over the "
                              "V_set drift; in one phrase, _settled.md row 1: about 55 kHz, between 40 and 70 kHz)",
                 "period": f"{T:.1f} us",
                 "spike peak": f"{pk_lo:.1f}-{pk_hi:.1f} V ({oh['I_peak_mA']:.0f}-{dz['I_peak_mA']:.0f} mA): ohmic 300 Ohm LRS "
                               f"to clamp LRS; drawn trace: clamp model",
                 "leak before set": f"{leak:.1f} mV ({leak / 50 * 1000:.0f} uA)",
                 "entered amplitude": "2.0 V (EMF 4 V)",
                 "note": "saved scope records of 760 points would under-sample a 110 ns spike (W1): the frequency would be "
                         "accurate, the measured spike heights not"},
        source="own model (chapter W1: G3c device model of R5C5 from the task_2 data), not a measurement; data read from "
               "Research/simulations/W1/trace_design.npz and w1_results.json",
        verified="numbers of chapter W1, arithmetic redone by its checker (Research/notes/W1_check.md)",
        script=SCRIPT)]


if __name__ == "__main__":
    update_assets(fig_task5_trace())
