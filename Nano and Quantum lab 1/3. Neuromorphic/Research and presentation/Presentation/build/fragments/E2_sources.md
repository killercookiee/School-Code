# Sources of slide E2 ("Simulated: our switch spikes, rate‑codes and classifies")

Everything on the slide is SIMULATION (own model, chapter G3c), built from the measured loops of R5C5 (Task 2).
Figure: `Presentation/assets/exp_E2_neuron_sim.png`, script `Presentation/build/figures/exp_E2.py` (panel a computed
with `Research/simulations/G3c/vo2dev.py`; panel b read from `Research/simulations/G3c/g3c_5_classifier.out`).

| Number / claim on the slide | Where it comes from | Agrees with _settled.md |
|---|---|---|
| Simulation, not measured | G3c takeaways ("Everything in this chapter is simulation"); G3c "What not to claim: that we measured any spiking" | yes (no spiking measured; Task 5 not done) |
| C = 1 nF across R5C5, current-source input | G3c §"The device model", Program 1 (Eq. G3c:eq:lif); `g3c_1_lif.py` (C = 1e-9) | — |
| V_set = 2.79 V | G3c §Threshold and reset (2.79 ± 0.09 V, 4 loops); `g3c_1_lif.out` "V_set = 2.785 +- 0.091 V" | row 15: mean 2.79 V, s.d. 0.09 V |
| V_reset = 0.29 V | G3c §Threshold and reset (0.29 ± 0.03 V) | consistent with rows 11 / 16 |
| I_hold = 0.67 mA ("latched above 0.67 mA") | G3c §Threshold and reset and Program 1 ("upper edge ... 0.67 mA, 0.96 mA in one loop"); `g3c_1_lif.out` | row 11: reset at 0.67 mA (0.96 mA in loop 2) |
| "silent below 92 µA" (rheobase = measured set current 92 ± 4 µA) | G3c takeaways and §Rheobase; `g3c_1_lif.out` "measured I just before set: 92.2 +- 4.2 uA"; `exp_E2.py` prints 92 ± 4 µA | consistent with row 10 (0.26 mW / 2.79 V ≈ 93 µA) |
| 207 kHz maximum rate (at 0.66 mA, 1 nF) | G3c §f–I curve; `g3c_1_lif.out` "max rate 207 kHz at I_in = 0.66 mA"; recomputed by `exp_E2.py` | — |
| Instant switching (model assumption) | G3c §Switching times (dead time 0.12 µs from device 2p2) | row 5/6: 0.12 µs is 2p2's, not R5C5's |
| 88 ± 2 % (linear read-out, no neurons) | `g3c_5_classifier.out` "accuracy linear : 0.876 +- 0.015"; G3c Program 5 | — |
| 98.4 ± 0.9 % (40 neurons, ideal rates) | `g3c_5_classifier.out` "accuracy ideal : 0.984 +- 0.009" | — |
| 97 ± 2 % (spike counts in 200 µs) | `g3c_5_classifier.out` "accuracy count : 0.972 +- 0.025"; counting window TW = 200 µs in `g3c_5_classifier.py` | — |
| 97 ± 3 % (+3 % threshold spread) | `g3c_5_classifier.out` "accuracy 3 % : 0.968 +- 0.034" | row 15: the 3 % is mostly drift, i.i.d. noise is an assumption (said in G3c) |
| 93 ± 9 % (+10 % threshold spread) | `g3c_5_classifier.out` "accuracy 10 % : 0.929 +- 0.086" | — |
| 40 neurons, two-moons task, mean ± SD of 10 seeds | G3c §Program 5 Set-up / Results; `g3c_5_classifier.py` header (N = 40, 10 seeds) | — |
| Error bars cut at 100 % | drawing choice in `exp_E2.py` (accuracy cannot exceed 100 %; 0.968 + 0.034 and 0.929 + 0.086 pass it) | — |
| 10 % = device-to-device spread of Yi et al. [4] | `g3c_5_classifier.py` header ("10 % (the device-to-device scale of Yi et al. 2018)"); C2 / E3 key numbers: threshold CV 7–13 % (yi2018biological, p.4 and Methods) | — |
| ≥ 3.85 nJ per spike at 1 nF (capacitor energy C(V_set² − V_reset²)/2, a lower bound) | _settled.md row 16 (3.85 nJ); G3c takeaways ("the energy per spike is at least the capacitor energy ... 3.8 nJ"; with the leak 1.6 to 2.8 times this); `exp_E2.py` prints 3.84 nJ | row 16: 3.85 nJ is the capacitor energy; device ≈ 6 nJ and supply 14–15 nJ are other quantities |
| "(capacitor)": energy set by the capacitor, not by the VO₂ | G3c §Comparison with literature ("rates and energies are set by the external C and by our high V_set and leak, not by the material"); C2 summary | — |
| Suits event-driven edge sensing | E2 chapter (sensing_and_edge): VO₂ oscillator as stimulus-to-frequency converter (yuan2022calibratable), the group's cochlear front end (torok2026memristor) | — |
| Suits coincidence detection | G3c §Program 3 (two 0.25 mA pulses fire only within 8 µs; `g3c_3_coincidence.out`) — named in the notes only | — |
| Suits small classifiers | G3c §Program 5; D4 summary (VO₂ LIF neurons in simulated LSNNs, yuan2023neuromorphic) | — |

| Notes Caveat "our 3 % is mostly drift, assumed random" | _settled.md row 15; G3c §Program 2 caution; E3 summary | row 15 |
| Notes "97 to 98 %" for the green rows | `g3c_5_classifier.out`: 0.984, 0.972, 0.968 | — |

Not on the slide but behind the caveat: E3 (threshold spread as resource / drift, rank test p = 0.08), E4 (VO₂
reservoirs only simulated so far, zhang2024collective) — consistent with settled row 15.
