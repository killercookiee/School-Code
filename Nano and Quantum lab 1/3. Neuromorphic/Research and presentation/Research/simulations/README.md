# Sample programs: what our device would do in a circuit

These are small Python programs that put **our measured VO2 device R5C5** (Tasks 2-4 of the lab) into circuits
we did not build: a relaxation oscillator, pairs and networks of coupled oscillators that solve small problems,
spiking neurons and a tiny classifier, and a prediction of the Task-5 oscilloscope trace. Each program belongs to a
chapter of the study file (`Research/neuromorphic_research.pdf`), and that chapter was checked by an independent
checker (`Research/notes/<ID>_check.md`). The re-analyses of the lab data themselves are in
[`../analysis/README.md`](../analysis/README.md).

## What is measured and what is simulated

**Measured** (on R5C5, by us, raw files in `neuro_lab/neuromorph_phi/`, read only): the DC switching loop
(set at **V_set = 2.79 +- 0.09 V** at **I_set ~ 0.09 mA**, mean and SD of 4 loops, drifting 2.90 -> 2.67 V;
reset at **V_reset = 0.29 +- 0.03 V**, **I_hold ~ 0.67 mA**, 0.96 mA in one loop), the insulating resistance
(**52 kOhm** at low bias, **~31 kOhm** just before the set), the low-resistance state (a voltage clamp at
**0.23-0.30 V**, 0.13-0.45 kOhm chord, measured only up to 1.7 mA), the R(T) loop (**T_IMT 60.7 C** heating,
58.1 C cooling), and one 9 V, 333 ns pulse that did **not** switch the device. The relaxation time t50 = 0.12 us
was measured on the supervisor's device 2p2, not on R5C5.

**Simulated** (everything in this folder): every frequency, waveform, synchronisation, colouring, cut, recall and
classification number. **No oscillator, network or neuron was built or measured; Task 5 was not done.** The device
enters the programs as an idealised switch (two-state, instantaneous, ohmic or clamped LRS, no or one thermal node).
Several programs predict the same Task-5 circuit (R_S = 10 kOhm, C = 1 nF, V0 = 4 V EMF) and agree at
**53-62 kHz**; `C1_consolidated.py` combines them into **58 kHz (SD 3.9 kHz, range 45-70 kHz over the V_set drift)**,
against the lab report's ~89-100 kHz estimate (which ignored the leak through the insulating device). That number
is a prediction to test on the bench, not a result.

Run time below = wall-clock time in a full `run_all.sh` run from a clean shell on 25 Nov 2026, with the computer
shared with other jobs (load average about 15), so a quiet machine is somewhat faster. Every program can be started
from any folder. **Good first programs:** `W1/w1_task5_trace.py` (what the scope would show), `G3b/l2_coloring.py`
(a network colouring a map, a few seconds) and `G3c/g3c_5_classifier.py` (a spiking classifier, ~10 s); each starts
with a "READ ME FIRST" paragraph that explains the model and what to change.

## All programs at a glance

| Program | What it shows | Run time |
|---|---|---|
| `G3a/run_dc.py` | calibrates an electro-thermal model of R5C5 on the measured DC loop | 35 s |
| `G3a/run_osc.py` | predicted Task-5 oscillator: waveforms, f vs C (53 or 27 kHz) | 14 s |
| `G3a/run_map.py` | where the circuit oscillates in the (V0, R_S) plane | 26 s |
| `C1_oscillator.py` | quasi-static two-state oscillator: waveform, f vs C, V0, R_S (53.5 kHz) | 29 s |
| `C1_consolidated.py` | one consolidated Task-5 frequency: 58 kHz (45-70), bench corrections | < 2 s |
| `C2_pa_neuron.py` | the Pearson-Anson circuit as a neuron (51.6 kHz, energy per cycle) | < 2 s |
| `E1/E1_oscillator_estimate.py` | piecewise-linear frequency and energy estimate (50-69 kHz) | < 2 s |
| `G3b/l1_waveforms.py` | two coupled oscillators: waveforms, coupling constant K | 5 s |
| `G3b/l1_coupling_type.py` | capacitor gives anti-phase, small resistor in-phase | 7 s |
| `G3b/l1_mismatch.py` | locking range against V_set mismatch and jitter | 26 s |
| `G3b/l2_coloring.py` | 13 oscillators colour the map of South America (96.5 %) | 6 s |
| `G3b/l2_maxcut.py` | oscillator Ising machine solves Max-Cut, 8-64 nodes | 82 s |
| `G3b/l2_memory.py` | 25-oscillator associative memory vs Hopfield | 13 s |
| `C4_coupled_oscillators.py` | two detuned R5C5 oscillators with a coupling capacitor | 17 s |
| `C5_oim_phase_model.py` | Max-Cut phase model: annealed vs sudden injection (93 % vs 8 %) | 44 s |
| `G3c/g3c_1_lif.py` | one-switch LIF neuron with the measured leak; f-I curve, energy | 14 s |
| `G3c/g3c_2_stochastic.py` | random threshold: ISI spread, firing probability sigmoid | 4 s |
| `G3c/g3c_3_coincidence.py` | coincidence detection of two input pulses | 6 s |
| `G3c/g3c_4_two_device.py` | two-device spike generator (Yi 2018): tonic, block, bursts | 16 s |
| `G3c/g3c_5_classifier.py` | 40-neuron spiking classifier, two moons (0.97 with 3 % noise) | 10 s |
| `W1/w1_task5_trace.py` | predicted CH1 trace of the Task-5 bench circuit (54 kHz) | 48 s |
| `W1/w1_plot_trace.py` | slide plots of that trace | 3 s |
| `A2_thermal_memristor_sim.py` | the device as a thermal memristor: loops at three frequencies | < 2 s |
| `A3_plots.py` | LIF vs Izhikevich neurons; Task-5 circuit as a LIF neuron | < 2 s |
| `B4/B4_lumped_delay.py` | lumped delay law: why the 9 V pulse did not switch R5C5 | < 2 s |
| `E4_vo2_delay_reservoir.py` | toy single-node delay reservoir on NARMA-10 | 4 s |
| `C5_maher_temperature.py` | plot of Maher 2024 Table S1 (not a simulation) | < 2 s |

Run everything with `zsh /Users/killercookie/neuro_ws/Research/simulations/run_all.sh` (about 7 min; one status
line per program; a failure does not stop the others; full output in `simulations/run_logs/`). A full run rewrites
the chapter figures (identically) and copies the W1 trace figures into `Presentation/assets/`.

---

## 1. One device as an oscillator (the Pearson-Anson circuit)

The device in parallel with a capacitor C, fed from V0 through R_S: C charges through R_S until the device voltage
reaches V_set, the device switches to its low-resistance state and empties C down to V_reset, then switches back.
It oscillates only if the load line misses both stable branches, which for R5C5 needs R_S > 4.3 kOhm
((2.79-0.29) V / (0.67-0.09) mA).

### G3a: an electro-thermal model of R5C5 and the oscillator it predicts (`G3a/`, chapter G3a)
`G3a/vo2model.py` (the importable model: one thermal node, Arrhenius insulating resistance from the measured
R(T), a constant-voltage filament for the metallic state), `params.py` (the calibrated device) and `common.py`
(paths, plot style) are helpers; the three programs below use them. Chapter: `sections/G3a_simulation_oscillator.tex`.

**`G3a/run_dc.py`: calibrate the model on the DC loop.**
Fits the model to the measured I(V) loop of Task 2 (R_S = 2.17 kOhm, 0 -> 4 -> 0 V staircase) and compares the
simulated loop with the measurement. It shows that a uniformly heated device can reproduce the set voltage only with
a tuned thermal resistance, and then draws twice the measured set current.
- Starts from: R(T) heating branch (Ea = 0.26 +- 0.03 eV), V_set 2.79 V, V_reset 0.29 V, I_reset 0.67 mA, LRS
  0.23-0.30 V, R_S 2.17 kOhm; T0 = 22 C assumed.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3a/run_dc.py` (run time 35 s)
- Figure: `figures/G3a/G3a_dc_loop.png` (+ .pdf); numbers in `G3a/results/dc.json`.
- Result: R_th = 83 K/mW (78-91 for V_set +- 0.09 V) reproduces V_set = 2.79 V, but the model then sets at
  0.17 mA / 0.46 mW against the measured 0.09 mA / 0.26 mW; (T_IMT - T0)/P_set = 143 K/mW gives a set at only
  2.1 V; holding the metallic state needs a second R_th of 184 K/mW.
- Caveat (G3a checker): the uniform model heats quasi-statically to T_IMT with no early runaway (fold factor 0.79),
  so it can match V_set or P_set, not both; both R_th values are fit parameters of a model known to fail just before
  the set, not measured device properties.

**`G3a/run_osc.py`: the predicted Task-5 oscillator.**
Puts the calibrated device into R_S = 10 kOhm, C = 1 nF (+ 0.1 nF cable), V0 = 4 V and computes waveforms, frequency
against C from 100 pF to 1 uF, energy per period and the temperature sensitivity. Two cooling speeds are tried
because R5C5's thermal time constant was never measured.
- Starts from: the run_dc calibration (measured HRS loop, V_set 2.79 V, LRS 0.27 V, R_th,LRS 184 K/mW); tau_th
  0.1 us ("fast", like device 2p2) or 10 us ("slow"); C_p = 100 pF and T0 = 22 C assumed.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3a/run_osc.py` (run time 14 s)
- Figures: `figures/G3a/G3a_waveforms.png`, `figures/G3a/G3a_freq_vs_C.png` (+ .pdf); `G3a/results/osc.json`.
- Result: **53 kHz** for tau_th = 0.1 us (43-63 kHz over the observed V_set drift 2.90 -> 2.67 V), **27 kHz**
  for 10 us; the simple charging-time formula gives 81 kHz (89 kHz without cable). The device dissipates 6.4 nJ per
  period (15.6 nJ from the source; capacitor energy 4.2 nJ); f scales as 1/C from 1 nF to 1 uF.
- Caveat (checker): the 53 kHz is marginal, 4 V is only about 0.4 V above the lower window edge; tau_th of R5C5,
  C_p and T0 are assumed; the model's peak current and peak temperature are unphysical. Nothing was measured.

**`G3a/run_map.py`: where does the circuit oscillate at all?**
Maps oscillation and frequency over the supply V0 and the series resistor R_S (C = 1 nF) and compares the window
with the load-line limits of the lab report.
- Starts from: the same calibrated device; the report's load-line rule.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3a/run_map.py` (run time 26 s)
- Figure: `figures/G3a/G3a_freq_map.png` (+ .pdf); `G3a/results/map.json`.
- Result: at R_S = 10 kOhm the circuit oscillates for V0 = 3.75-7.0 V (0.25 V grid; the formula gives 3.6 V; the
  report says 3.7-7.0 V) if the set is a voltage threshold, and only for 4.5-7.0 V if the set is purely thermal
  (tuned model). Nothing oscillates at R_S = 3.3 kOhm.
- Caveat (checker): the thermal-set window inherits the tuned R_th and the uniform HRS; the 4.7 kOhm row shows only
  a narrow window near 3.5 V.

### C1: the quasi-static oscillator and one consolidated frequency (chapter C1)
**`C1_oscillator.py`: two-state switch model of the Task-5 oscillator.**
The device is insulating with a resistance that falls linearly from 52 kOhm (0 V) to 30.3 kOhm (at V_set) and
metallic with 0.30 kOhm; RK4 with event detection. Gives the waveform, f against C, V0 and R_S, and a map of
published VO2 oscillators (f against C).
- Starts from: V_set 2.79 V, V_reset 0.29 V, I_set 0.092 mA, I_reset 0.67 mA, R_HRS 52 kOhm, R_LRS 0.30 kOhm.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C1_oscillator.py` (run time 29 s)
- Figures: `figures/C1/C1_model_waveform.png`, `figures/C1/C1_map_f_vs_C.png`; printed numbers stored in
  `C1_oscillator_output.txt` (from the checker's run).
- Result (stored output): 53.5 kHz numerically, 50.6-66.8 kHz for R_HRS 30-52 kOhm, 89 kHz from the ideal formula;
  onset near 3.7 V, 99 kHz at 5 V; peak device current 9.3 mA; 15 nJ from the source per cycle, 6.5 nJ in the device.
- Caveat (C1 checker): quasi-static, no thermal dynamics; the stuck-LRS edge near 7 V is not modelled well.

**`C1_consolidated.py`: one number for the Task-5 frequency.**
Collects the seven estimates of chapters C1, C2, C4, E1, G3a, G3b and G3c, adds the bench corrections (50 Ohm
generator source, 50 Ohm CH1 shunt, cable) and the generator amplitude convention, and prints what CH1 should show.
- Starts from: the lab report's R5C5 numbers only (V_set drift 2.90 -> 2.67 V, R_HRS 31/40/52 kOhm, I_reset 0.67 mA).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C1_consolidated.py` (run time < 2 s)
- Figure: `figures/C1/C1_consolidated.png`; printed arithmetic = `C1_consolidated_output.txt`.
- Result: **58.2 kHz, SD 3.9 kHz, range 45-70 kHz** (dominated by the V_set drift, dlnT/dlnV_set = 3.3); bench
  topology -0.7 %, a 100 pF cable -9.7 %. The generator's entered amplitude is the voltage into 50 Ohm, so
  **4 V EMF = enter 2.0 V**; window 3.69-7.06 V EMF = 1.85-3.53 V entered; entering 4 V would probably latch the LRS.
  CH1: 4.5 mV before the set, spikes 0.28-0.91 V.
- Caveat (C1 checker): the SD is model spread over shared inputs, not an independent uncertainty; the 45 kHz end
  may be "no oscillation"; the CH1 spike heights rest on an LRS at 5-18 mA that was never measured.

### Two quick estimates
**`C2_pa_neuron.py`: the Pearson-Anson circuit as a neuron (chapter C2).** Explicit-Euler two-state switch with the
insulating resistance fixed at its lowest value (31 kOhm, just before the set) and an ohmic 0.3 kOhm metallic state;
prints frequency and supply energy for C = 1 nF, 100 pF and 10 pF.
- Starts from: V_set 2.79 V, V_reset 0.29 V, R_H 31 kOhm, R_L 0.3 kOhm; R_S 10 kOhm, V0 4 V.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C2_pa_neuron.py` (run time < 2 s);
  optional argument: output file.
- Figure: `figures/C2/own_pa_neuron.png`.
- Result: 51.6 kHz and about 16.5 nJ from the supply per cycle at 1 nF; f scales as 1/C (5.2 MHz and 159 pJ at 10 pF).
- Caveat (C2 checker): energy-per-spike numbers are not comparable across papers (different definitions); the
  31 kOhm choice gives the low end of the frequency range.

**`E1/E1_oscillator_estimate.py`: piecewise-linear frequency and energy (chapter E1).** Analytic charging through the
Thevenin equivalent of R_S and the insulating device, discharge through the metallic state, for three
(R_HRS, R_LRS) pairs.
- Starts from: V_set 2.79 V, V_reset 0.29 V, R_HRS 31-52 kOhm, R_LRS 0.13-0.45 kOhm; R_S 10 kOhm, C 1 nF, V0 4 V.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/E1/E1_oscillator_estimate.py` (run time < 2 s)
- Figure: `figures/E1/E1_own_oscillator_estimate.png`.
- Result: 62 kHz central (61.8 kHz for 40 / 0.2 kOhm), 50-69 kHz over all combinations of the measured ranges;
  3.85 nJ capacitor energy and about 14 nJ from the supply per cycle (0.84 mW).
- Caveat (E1 checker): ignores the temperature dependence of V_set and the device capacitance; C = 1 nF is a design
  choice; the "few MHz" speed ceiling in the chapter is a rough estimate.

## 2. Coupled oscillators that solve problems

Two oscillators joined by a small capacitor or resistor pull each other into a fixed phase relation. A network of
them settles into a phase pattern that lowers an energy of the Ising / Kuramoto type, which is how oscillator
hardware colours maps and cuts graphs. Level 1 programs simulate the actual circuit with R5C5 numbers; Level 2
programs use the phase (Kuramoto) model, whose time unit is turned into oscillation cycles with the coupling
K = 0.076 rad per cycle that Level 1 measured. Chapter: `sections/G3b_simulation_coupled_oscillators.tex`.
`G3b/common.py` (parameters, plot style), `G3b/vo2_circuit.py` (Level 1 integrator) and `G3b/phase_model.py`
(Level 2 integrator, graph tools) are helpers.

**Shared device numbers (G3b/common.py):** V_set 2.79 V, V_reset 0.29 V, R_HRS 40 kOhm (52 at 0 V, 31 at V_set),
R_LRS 0.3 kOhm, R_S 10 kOhm, C 1 nF, V0 4 V; switching time 20 ns assumed.
**Main caveat for all of G3b (checker):** an idealised switch (ohmic LRS, constant HRS, instantaneous reset, no
thermal crosstalk); none of it is measured, and the model's 9 mA discharge current is five times anything R5C5
carried. K = 0.08 rad/cycle comes from one fit; every cycle count and time-to-solution scales with 1/K (+-30 % is a
guess).

**`G3b/l1_waveforms.py`: two coupled oscillators, waveforms.** Simulates one oscillator and two coupled ones
(50 pF = 5 % capacitor, or 5 kOhm resistor) and extracts the effective phase coupling K used by Level 2.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l1_waveforms.py` (run time 5 s)
- Figure: `figures/G3b/G3b_two_osc_waveforms.png` (+ .pdf); `G3b/results/l1_waveforms.json`.
- Result: period 16.47 us (60.7 kHz analytic, 60.5 kHz simulated), 19.4 / 15.0 us for R_HRS 31 / 52 kOhm, against
  11.2 us of the report's formula; dlnT/dlnV_set = 3.3, so a 3 % V_set spread is a 10 % frequency spread.
  Capacitive coupling locks in anti-phase (0.507 cycles, 58.6 kHz); 5 kOhm locks in phase. K = 0.076 rad/cycle.

**`G3b/l1_coupling_type.py`: which coupling gives which phase?** Ten random starts per value of a coupling
capacitor (2-100 pF) or resistor (2-200 kOhm).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l1_coupling_type.py` (run time 7 s)
- Figure: `figures/G3b/G3b_coupling_type.png` (+ .pdf); `G3b/results/l1_coupling_type.json`.
- Result: capacitors give anti-phase (8/10 at 2 %, 10/10 from 5 % of C); resistors give in-phase only at
  2 kOhm (10/10) and 5 kOhm (5/10), and anti-phase for 10-50 kOhm (10/10).
- Caveat (checker): the resistive anti-phase result is robust within the model but contradicts Dutta 2021's
  measured in-phase preference; the model omits their injection locking and transistor load.

**`G3b/l1_mismatch.py`: does locking survive device-to-device spread?** Static V_set mismatch of 0-14 % and a 3 %
cycle-to-cycle V_set jitter, for coupling capacitors of 10-200 pF.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l1_mismatch.py` (run time 26 s)
- Figure: `figures/G3b/G3b_locking_mismatch.png` (+ .pdf); `G3b/results/l1_mismatch.json`.
- Result: locking range (frequency detuning) < 3.3 % at C_c/C = 1 %, 3.3-6.7 % at 2 %, 6.7-10 % at 5 %, 10-17 % at
  10 %, 17-24 % at 20 %; so a 3 % V_set mismatch (10 % detuning) needs C_c/C >= 10 %. With 3 % jitter the anti-phase
  is smeared to 82 +- 17, 65 +- 20, 52 +- 13, 35 +- 7 deg s.d. for 2, 5, 10, 20 % coupling.
- Caveat (checker): the measured 3 % is a drift over 4 loops, not proven cycle-to-cycle noise.

**`G3b/l2_coloring.py`: colour the map of South America.** Thirteen repulsively coupled phase oscillators (one per
country, one coupling per land border) relax from 200 random starts; colours are read from the order of the phases
around the circle.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l2_coloring.py` (run time 6 s)
- Figure: `figures/G3b/G3b_map_coloring.png` (+ .pdf); `G3b/results/l2_coloring.json`.
- Result: **valid 4-colouring in 96.5 +- 1.3 % of 200 starts** (193 with 4 colours, 7 with 5) with the
  circular-ordering read-out; naive phase clusters are valid in only 88.5 % (median cluster width 46 deg). On the
  manual's 6-node graph two neighbours always merge (200/200): the plain sine model cannot separate them.
- Caveat (checker): phase model with identical oscillators; the border list is from general geography (marked
  unverified in the chapter).

**`G3b/l2_maxcut.py`: Max-Cut with an oscillator Ising machine.** Random 3-regular graphs of 8-64 nodes (8 graphs x
100 runs per size), antiferromagnetic coupling plus a slowly ramped second-harmonic injection that forces the phases
to 0 or 180 deg; compared with the exact optimum (N <= 20) or the best of a simulated-annealing baseline (N >= 32).
Reads K from `results/l1_waveforms.json` (run l1_waveforms.py first; it falls back to 0.076).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l2_maxcut.py` (run time 82 s)
- Figure: `figures/G3b/G3b_maxcut.png` (+ .pdf); `G3b/results/l2_maxcut.json`.
- Result: success probability **0.999 at N = 8** (799/800), 0.82 / 0.79 / 0.61 / 0.32 / 0.21 / 0.06 at
  N = 12 / 16 / 20 / 32 / 48 / 64 (mean cut ratio still 0.96-0.99); time to solution (99 %) about 5e2 cycles at
  N = 8 and 5e4 cycles at N = 64 (0.5 s at 100 kHz); without the injection only 0.46 at N = 16.
- Caveat (checker): it is 99.9 %, not 100 %; time-to-solution scales with 1/K.

**`G3b/l2_memory.py`: a 25-oscillator associative memory.** Three 5x5 patterns (T, L, X) stored with the Hebbian
rule; a corrupted pattern is written as phases and the network relaxes; compared with a discrete Hopfield network
with the same weights (200 trials per number of flipped pixels).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3b/l2_memory.py` (run time 13 s)
- Figure: `figures/G3b/G3b_memory.png` (+ .pdf); `G3b/results/l2_memory.json`.
- Result: perfect recall up to 3 flipped pixels for both (4 for the oscillators; Hopfield 0.995 at 4); at 8 flips
  0.80 (oscillators) against 0.73 (Hopfield).
- Caveat (checker): the oscillator "advantage" is 1.7-2.1 standard errors and the inputs are not like for like
  (phase noise, noise schedule).

### Two smaller coupled-oscillator programs
**`C4_coupled_oscillators.py`: two capacitively coupled R5C5 oscillators (chapter C4).** Piecewise-linear
hysteretic switch (as in Parihar et al.); oscillator 2 has R_S = 10.5 kOhm (5 % detuning).
- Starts from: V_set 2.79 V, V_reset 0.29 V, R_HRS 40 kOhm, R_LRS 0.3 kOhm, R_S 10 kOhm, C 1 nF, V0 4 V.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C4_coupled_oscillators.py` (run time 17 s);
  optional argument: output file.
- Figure: `figures/C4/C4_own_coupled_pair_sim.png`.
- Result: single oscillator 60.7 kHz, 14.0 nJ from the supply per cycle (0.85 mW); 20 pF coupling does not lock
  the detuned pair, 100 pF locks at about 250 deg, 500 pF at 201 deg (46.8 kHz).
- Caveat (C4 checker): one set of assumed R_H, R_L; the locking thresholds (20 vs 100 pF) depend on them; the 14 nJ
  is a model supply energy, not a measurement.

**`C5_oim_phase_model.py`: an oscillator Ising machine in the phase model (chapter C5).** Max-Cut on one random
14-node, 31-edge graph, 150 runs with the second-harmonic injection switched on at once against ramped (annealed).
- Starts from: no device numbers (a pure phase model; K = 1, noise 0.3).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C5_oim_phase_model.py` (run time 44 s);
  optional argument: output file.
- Figure: `figures/C5/own_oim_sim.png`. Prints: edges, best cut, cut of the shown run, success without / with ramp.
- Result: optimal cut 23; found in 8 % of runs with the injection at full strength at once, 93 % with the ramp.
- Caveat (C5 caption): a toy model, not a circuit simulation.

## 3. Spiking neurons and a small classifier

A capacitor parallel to the device, fed by a current, is a leaky integrate-and-fire (LIF) neuron: the capacitor
integrates, the insulating device leaks, the set is the spike and the metallic state is the reset. These programs
use the **measured** non-ohmic leak of R5C5 instead of a constant resistor. Chapter:
`sections/G3c_simulation_neurons.tex`. `G3c/vo2dev.py` is the shared device model: the HRS up-branch of the Task-2
three-cycle file fitted as I = V/R0 exp((V/V1)^p) (R0 49 kOhm), set at V_set = 2.785 V (mean of 4 loops,
SD 0.09 V), LRS clamp V = 0.23 V + 90 Ohm x I, reset below I_hold = 0.67 mA, dead time 0.12 us (device 2p2).
Each program prints its numbers; the stored copies are `G3c/g3c_*.out` (this run reproduced them exactly).
**Main caveat for all of G3c (checker):** instant switching, an LRS clamp at tens of mA that was never measured,
a dead time borrowed from device 2p2, and a DC threshold assumed to hold on the microsecond scale (Task 4's 333 ns
pulse contradicts it). Nothing was measured.

**`G3c/g3c_1_lif.py`: the one-switch LIF neuron and the bench oscillator.** f-I curve, firing window, time
constants and energy per spike against C (1 pF-1 nF), plus the voltage-driven bench version (= Task 5).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3c/g3c_1_lif.py` (run time 14 s)
- Figures: `figures/G3c/G3c_lif_fI.png`, `figures/G3c/G3c_energy.png` (+ .pdf).
- Result: fires from the rheobase **92 +- 4 uA** (constant-40-kOhm picture: 70 uA, 25 % low) up to the latch-up at
  0.67 mA; 21-168 kHz for 0.1-0.5 mA at 1 nF (max 207 kHz). Bench R_S 10 kOhm, 1 nF, 4 V: **59.7 kHz** (45.1-70.4 kHz
  over the V_set drift). Energy per spike 3.84 nJ x C/nF stored, 1.6-2.8 times that in total.
- Caveat (checker): the 45 kHz end rests on an extrapolated leak and could be "no oscillation" at V_set = 2.90 V.

**`G3c/g3c_2_stochastic.py`: a neuron with a random threshold.** V_set drawn anew in every cycle from
N(2.79 V, sigma) with sigma = 1, 3, 10 %: interval statistics and the probability to fire within 20 us.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3c/g3c_2_stochastic.py` (run time 4 s)
- Figure: `figures/G3c/G3c_stochastic.png` (+ .pdf).
- Result: ISI coefficient of variation 0.088 / 0.047 / 0.037 at 0.12 / 0.2 / 0.4 mA for 3 %; firing probability is
  a sigmoid centred at **I_50 = 164.5 uA** with 10-90 % widths 5.8 / 17.0 / 58.6 uA for 1 / 3 / 10 %.
- Caveat (checker): the measured 3 % is mostly drift over 4 loops; i.i.d. noise is an assumption. (The checker fixed
  a bug in this script: it printed I_50 = 50 uA before.)

**`G3c/g3c_3_coincidence.py`: coincidence detection.** At rest under 60 uA, two 1-us current pulses Delta t apart
make it fire only if they arrive close enough together.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3c/g3c_3_coincidence.py` (run time 6 s)
- Figure: `figures/G3c/G3c_coincidence.png` (+ .pdf).
- Result: rest at 2.397 V, differential leak 19.8 kOhm; one pulse fires alone from 405 uA; coincidence windows 8 / 18
  / 34 us for 250 / 300 / 350 uA pulses, 29-48 % shorter than the linear-leak formula (11.8 / 24.3 / 44.0 us).

**`G3c/g3c_4_two_device.py`: a two-device spike generator (Yi et al. 2018 topology).** Two copies of our device,
one per "ion channel", with Yi's capacitor values.
- Starts from: our device model; C1 5 nF, C2 2 nF (+1 nF stray), R_L2 4.7 kOhm; supply E = 2.65 V chosen by us.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3c/g3c_4_two_device.py` (run time 16 s)
- Figure: `figures/G3c/G3c_two_device.png` (+ .pdf).
- Result: tonic spiking with ISI 37.8 -> 29.2 us for 40-120 uA (onset 33-35 uA, 25.3 kHz), excitation block from
  150 uA, bursting with Yi's burst capacitors (7 spikes per burst at 100 uA, 2.36 V swing).
- Caveat (checker): E and the capacitors are chosen or borrowed; Yi's Class-1 onset is not reproduced.

**`G3c/g3c_5_classifier.py`: a small spiking classifier.** Forty of the LIF neurons receive the two inputs of the
"two moons" problem through fixed random weights; their spike counts in 200 us feed a linear read-out trained in
software; tested with ideal rates, integer counts and 3 % or 10 % threshold noise (10 seeds).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/G3c/g3c_5_classifier.py` (run time 10 s)
- Figure: `figures/G3c/G3c_classifier.png` (+ .pdf).
- Result: test accuracy **0.984 +- 0.009** ideal, 0.972 +- 0.025 counted spikes, **0.968 +- 0.034 with 3 % noise**,
  0.929 +- 0.086 with 10 %, against 0.876 +- 0.015 for a linear classifier on the raw inputs (mean +- SD, 10 seeds).
- Caveat (checker): a toy (two moons, read-out trained in software); it says nothing about scale.

## 4. The Task-5 bench prediction

What should the oscilloscope show if Task 5 of the manual is built (Fig. III.5.1: AWG -> R_S -> node with C to
ground -> device -> 50 Ohm shunt on CH1)? Chapter: `sections/W1_task5_bench_oscillator.tex`.

**Generator convention (important at the bench):** the relaxation program sets the AWG load to 50 Ohm
(`awg_load_ohm=50` in every saved file), so the entered amplitude is the voltage into 50 Ohm and the circuit sees an
EMF of twice that. **To get V0 = 4 V EMF, enter 2.0 V.** Entering 4 V gives 8 V EMF, above the upper edge of the
oscillation window (7.0 V for the 0.67 mA reset current), and the device would probably latch in the metallic state.

**`W1/w1_task5_trace.py`: the predicted CH1 trace.** Simulates the manual's circuit element by element (50 Ohm
generator source, R_S, C plus an assumed 0.1 nF cable, the device, the 50 Ohm shunt), driven by one burst of the
generator, with the G3c device model (measured HRS leak, V_set, LRS clamp, I_hold) imported unchanged. CH1 sees only
the device current: a few-mV leak ramp between narrow discharge spikes.
- Starts from: V_set 2.785 V (drift 2.67-2.90 V), V_reset 0.29 V, I_hold 0.67 mA, HRS I(V) fit, LRS 0.23 V + 90 Ohm;
  design point entered 2.0 V (4 V EMF), R_S 10 kOhm, C 1 nF; 15000-sample burst at 30 MSa/s (500 us).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/W1/w1_task5_trace.py` (run time 48 s)
- Writes `W1/trace_design.npz` and `W1/w1_results.json` (no figure; the next program plots them). Stored output:
  `W1/w1_task5_trace.out`.
- Result: spikes every **18.6 us (54 kHz; 40-64 kHz over the V_set drift)**, 59 kHz without the cable capacitance;
  CH1 peaks 0.9 V (18 mA, clamped LRS) or 0.4 V (8 mA, ohmic 300 Ohm LRS), FWHM 110-280 ns; 0.3-4.4 mV between spikes;
  2.9 nC and about 3 nJ into the device per spike, 15 nJ from the generator per period; oscillation for entered
  1.9-3.5 V; 26 periods in the burst.
- Caveat (W1 checker): everything labelled "own model" rests on the G3c quasi-static model with an assumed 0.1 nF
  cable, an LRS at 8-18 mA that was never measured, and no thermal memory: an estimate, not a prediction to 10 %.

**`W1/w1_plot_trace.py`: slide-style plots of the trace.** Reads `trace_design.npz` and `w1_results.json` (run the
first program before it).
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/W1/w1_plot_trace.py` (run time 3 s)
- Figures: `figures/W1/task5_predicted_trace.png` and `figures/W1/task5_predicted_trace_wide.png` (+ .pdf; the wide
  one is in the chapter); it also copies all four into `Presentation/assets/` for the slides.
- `W1/circuit_task5_manual.png/.svg` is a hand-made schematic, not produced by a script.

## 5. Other programs

**`A2_thermal_memristor_sim.py`: the device as a thermal memristor (chapter A2).** One thermal node with the
measured R(T) (insulating branch fitted to 41.8 kOhm at 33 C and 19.9 kOhm at 55 C, metallic 60 Ohm, IMT at 60.7 C
heating / 58.1 C cooling), driven by a slow 0-4-0 V sweep through R_S = 2.17 kOhm and by +-4 V sines at three
frequencies: switching jumps, snapback (S-type negative differential resistance) and a pinched loop that collapses
at high frequency.
- Starts from: R_th = 1.3e5 K/W, tau_th = 0.12 us (taken equal to t50 of device 2p2), T0 = 25 C.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/A2_thermal_memristor_sim.py` (run time < 2 s)
- Figure: `figures/A2/thermal_memristor_sim.png`.
- Result: a qualitative loop, set well below the measured 2.79 V (caption: about 2.1 V across the device); it prints
  the set at 2.38 V drive / 1.81 V across the device and the reset at 1.43 V drive. Open question for you: the
  printed "set" point may be the first point after the snapback, where the bias has already dropped, which would
  explain 1.81 V against the caption's 2.1 V.
- Caveat (A2 checker): an order-of-magnitude illustration, not a fit; R_th and C_th are crude.

**`A3_plots.py`: model neurons for comparison (chapter A3).** Draws (1) a textbook LIF neuron and four Izhikevich
(2003) neurons under the same step current and (2) the Task-5 circuit as a LIF neuron with the R5C5 numbers.
- Starts from: V_set 2.79 V, V_reset 0.29 V, R_H ~40 kOhm, R_L ~0.3 kOhm; R_S 10 kOhm, C 1 nF, V0 4 V.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/A3_plots.py` (run time < 2 s); optional
  argument: output folder (default `figures/A3/`).
- Figures: `figures/A3/own_lif_vs_izhikevich.png`, `figures/A3/own_vo2_oscillator_r5c5.png`.
- Result: charge 15.7 us, discharge 0.8 us, f = 61 kHz; peak current ~9 mA.
- Caveat (A3 caption): ideal two-state switch, ohmic LRS, no thermal delay; the 9 mA peak would be limited by the
  non-ohmic LRS and contact resistance.

**`B4/B4_lumped_delay.py`: why did the 9 V pulse not switch R5C5? (chapter B4).** Lumped heat balance
t_d = tau ln[P/(P - P_th)] with the DC set power as threshold.
- Starts from: P_set = 2.79 V x 0.09 mA, T0 = 22 C, T_IMT 60.7 C, pulse 9 V on 51 kOhm.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/B4/B4_lumped_delay.py` (run time < 2 s)
- Figure: `figures/B4/B4_lumped_delay.png`.
- Result: P/P_th = 6.3, so the model expects a set after only 0.17 tau; to see no set in 333 ns needs
  tau > 1.9 us, and no visible heating needs tau > 27 us (a heated volume of ~50 um^3, far larger than the gap).
- Caveat (B4 checker): R_th differs tenfold between DC and pulses, so tau is an order of magnitude only. The
  repaired chapter uses powers recomputed from the raw files (1.49 mW, `analysis/B4/b4_delay_law.py`), not this
  script's 1.59 mW.

**`E4_vo2_delay_reservoir.py`: a single-node delay reservoir (chapter E4).** One VO2-like sigmoid node with delayed
feedback and 50 virtual nodes (Appeltant 2011 scheme) on the NARMA-10 benchmark, scanning the virtual-node spacing
theta against the node time T.
- Starts from: T = t50 = 0.12 us (device 2p2, not R5C5); everything else is generic.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/E4_vo2_delay_reservoir.py` (run time 4 s);
  optional argument: output file.
- Figure: `figures/E4/toy_delay_reservoir.png`.
- Result: error (NRMSE) minimum 0.483 at theta/T = 0.5 (0.497 at 0.3), against 0.579 for a linear shift-register
  baseline; best theta 36-60 ns, one to two samples of our generator.
- Caveat (E4 checker): a toy, not a device model; do not present it as a VO2 reservoir.

**`C5_maher_temperature.py`: why Maher et al. ran their oscillators cold (chapter C5).** Not a simulation: plots
Table S1 of Maher et al. 2024 (thresholds and frequencies of two VO2 oscillators at 220-300 K) and puts R5C5 at
room temperature next to it.
- Run: `/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/simulations/C5_maher_temperature.py` (run time < 2 s)
- Figure: `figures/C5/own_maher_temperature.png`.
- Result: their V_TH falls by 18.5 mV/K, the window shrinks from 2.14 V to 0.83 V between 220 and 300 K; our
  V_set (2.79 V) is 2.5 times theirs at 300 K, with the same V_reset.
- Caveat (C5 checker): the temperatures of several of Maher's runs are unknown (frozen file headers).

---

## Changes made on 25 Nov 2026 to make the programs runnable from any folder

Six programs could not be run from another folder without arguments, only because of how they found their output
file. Each now writes to the figure its chapter uses, found relative to the script's own location; an output path
given as the first argument still works as before. Nothing else in them was changed.
- `A3_plots.py`, `C2_pa_neuron.py`, `C4_coupled_oscillators.py`, `C5_oim_phase_model.py`: required the output
  path as an argument (A3 and C2 crashed with IndexError in the first run; C4 and C5_oim read `sys.argv[1]` the same
  way and were patched before being run).
- `C5_maher_temperature.py`: wrote to `Research/figures/...` relative to the working folder (crashed elsewhere).
- `E4_vo2_delay_reservoir.py`: ran, but wrote `E4_toy.png` into whatever folder it was started from.

Every program was then run once from a clean shell in `/tmp`. All 27 ran. Every figure they rewrote is identical to
the version the chapters use (PNG files byte for byte, PDF files pixel for pixel), every `results/*.json` is byte
for byte the same, and the printed numbers match the stored outputs (`G3c/*.out`, `W1/w1_task5_trace.out`,
`C1_*_output.txt`, `G3a/results/*.log`). `C1_oscillator.py` once stopped at the 3-minute limit while the computer was
heavily loaded; on a second run it finished in under 30 s with identical output.

Three programs got a "READ ME FIRST" paragraph at the top of their docstring (model in words, measured inputs,
what to change): `W1/w1_task5_trace.py`, `G3b/l2_coloring.py`, `G3c/g3c_5_classifier.py`. Their output did not
change.
