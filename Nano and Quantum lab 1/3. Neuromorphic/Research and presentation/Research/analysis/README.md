# Re-analyses of our lab data: what each script asks and what it found

These scripts go back to the **raw files of our measurement** (device R5C5 and the supervisor's device 2p2,
`/Users/killercookie/neuro_lab/neuromorph_phi/`, read only, never written) and recompute, test or extend the numbers
of the lab report. Each belongs to a chapter of the study file (`Research/sections/<ID>_*.tex`), and each chapter was
checked by an independent checker who re-ran the scripts (`Research/notes/<ID>_check.md`). The circuit simulations
built on these numbers are in [`../simulations/README.md`](../simulations/README.md).

## What is measured and what is derived

**Measured** (our raw files): the DC I(V) loops of Task 2 (4 loops of R5C5 through R_S = 2.17 kOhm; four other
devices did not switch), the R(T) run of Task 3 (R5C5, heating and cooling at about 5 C/min, Pt1000 beside the
chip), and the pulsed shots of Task 4 (one 9 V, 333 ns pulse on R5C5 that did not switch it, a reference SMD
resistor, and the supervisor's 20 files on device 2p2 that did switch). **Derived here:** activation energies,
thermal resistances, hot-spot arguments, pulse powers, relaxation laws and uncertainty budgets. They are only as good
as their models; the main assumptions are listed per script. Four scripts at the end only **plot literature values**
(no lab data).

Run time = wall-clock time in a full `run_all.sh` run from a clean shell on 25 Nov 2026 (the computer was shared
with other jobs, load average about 12). Every script can be started from any folder:
`/Users/killercookie/neuro_venv/bin/python /Users/killercookie/neuro_ws/Research/analysis/<path>`.
Run everything in dependency order with `zsh /Users/killercookie/neuro_ws/Research/analysis/run_all.sh` (about
4 min; one status line per script; a failure does not stop the others; full output in `analysis/run_logs/`). A full
run rewrites the chapter figures (identically) and copies the H2 timeline into `Presentation/assets/`.

## All scripts at a glance

| Script | Question about our data | Run time |
|---|---|---|
| `G2a/g2a_01_arrhenius.py` | activation energy of the insulating R(T) | 3 s |
| `G2a/g2a_02_thermometer.py` | device as its own thermometer: R_th, T at the set, heating vs field | 8 s |
| `G2a/g2a_03_lrs_vset.py` | LRS voltage plateau, holding power, V_set vs stage temperature | 6 s |
| `G2a/g2a_04_recheck.py` | re-check of every Task 2/3 number of the report | < 2 s |
| `G2a/g2a_05_checks.py` | checker's tests: field term bounds, exponent, pulse factor 2 | < 2 s |
| `B8/b8_rth_reconcile.py` | mean (60) vs hot-spot (135) thermal resistance | < 2 s |
| `W2/w2_filament.py` | why the LRS holds 0.23 V: hot-filament model | 3 s |
| `W3/w3_rt_loop.py` | our R(T) loop vs Posa 2023; sensor-lag test | 4 s |
| `B1_arrhenius.py` | quick Arrhenius fits of R(T) for several windows | < 2 s |
| `B3/b3_thermal_test.py` | uniform-equivalent temperature at the set (43-44 C) | 3 s |
| `G1/G1_rt_definitions.py` | T_IMT by two definitions | 2 s |
| `E2/E2_osc_tempco.py` | temperature coefficient of an R5C5 oscillator (model) | < 2 s |
| `E3_firing_probability.py` | V_set spread as randomness: CI, drift, sigmoid | 4 s |
| `G2b/g2b_01_resistance.py` | R of R5C5 before/during its 9 V pulse; chip parasitic | 3 s |
| `G2b/g2b_02_set_thermal.py` | set of device 2p2: incubation time, energy, heating vs field | 57 s |
| `G2b/g2b_03_relaxation.py` | relaxation of 2p2 after the set (t50) | 76 s |
| `G2b/g2b_04_r5c5_outcome.py` | what amplitude R5C5 would have needed | 4 s |
| `G1/G1_pulse_voltage.py` | voltage really delivered to R5C5 (9.05 V); 50 Ohm setting | < 2 s |
| `B4/b4_delay_law.py` | all pulse outcomes on the thermal delay law | 5 s |
| `G1/G1_transmission.py` | sensitivity of the 50 Ohm transmission method | 2 s |
| `X2/x2_budgets.py` | uncertainty budgets of all lab results | 4 s |
| `X2/x2_extra.py` | zero-level drift of the pulsed SMD shot | 4 s |
| `C3/C3_energy_map.py` | literature: energy per spike vs frequency | 2 s |
| `D1_adc_bits.py` | literature/arithmetic: ADC bits for crossbar read-out | < 2 s |
| `F1/timescales.py` | literature: time scales, VO2 vs quantum neuromorphic | < 2 s |
| `H2/timeline.py` | literature: timeline 1940-2026 | < 2 s |

---

## 1. DC data: is the set thermal? (chapter G2a, `sections/G2a_analysis_dc_thermal.tex`)
`G2a/g2a_common.py` holds the loaders (current offset I0 = -0.33 uA, R_S = 2170 Ohm), paths and plot style. Run the
five scripts in order (`G2a/run_all.sh` does this too, and stops at the first failure). Results in
`G2a/results/*.json`. **Caveat for all of G2a (checker):** E_a and R_th rest on one R(T) run taken at twice the
recommended ramp with the sensor beside the chip; the hot-spot size and temperature are not fixed by the data, only
the need for one; a weak field term (V_c ~ 20 V) is not excluded.

**`G2a/g2a_01_arrhenius.py`: how does the insulating resistance depend on temperature?**
- Result: Arrhenius on the heating branch 28-42 C: **E_a = 243 +- 6 meV** (dlnR/dT = -3.2 %/K at 25 C); cooling
  225 +- 21 meV; the report's two-point value 292 meV is a range artefact (28-55 C gives 261 meV).
- Figure: `figures/G2a/G2a_fig1_arrhenius.pdf` (+ .png). Time: run time 3 s.

**`G2a/g2a_02_thermometer.py`: the device as its own thermometer.** Uses R(T) as a calibration to turn the HRS
branch of each I(V) loop into an effective temperature against dissipated power, then tests heating against field
models and a two-temperature (hot-spot) model.
- Result: **R_th = 60 +- 6 K/mW** (mean of the current path), T_amb = 25.9 +- 0.5 C; at the last point before the
  set **T_eff = 44.3 +- 0.8 C, 16 K below T_IMT = 60.7 C**, so a thermal set needs a hot spot with about 135 K/mW
  (1.9 x the mean rise). The HRS non-linearity scales with power (rms 0.9 %), not with V (5.2 %) or sqrt(V) (7.4 %).
  A Zener-like field term of the published size is excluded (V_c > 15 V fit-free).
- Figures: `figures/G2a/G2a_fig2_thermometer.pdf`, `figures/G2a/G2a_fig3_mechanism.pdf` (+ .png). Time: run time 8 s.

**`G2a/g2a_03_lrs_vset.py`: the low-resistance state, the holding power, and V_set against stage temperature.**
- Result: LRS plateau **230.6 mV** (s.d. of 223 points 1.2 mV) while R_LRS falls; reset at 0.671 mA, 0.300 V,
  **201 +- 1 uW**; the hot-spot value predicts a holding power of 239 uW (mean value: 540 uW); predicted
  dV_set/dT0 = **-2.2 %/K** (-2.0 to -2.6), about -60 mV/K.
- Figures: `figures/G2a/G2a_fig4_lrs.pdf`, `figures/G2a/G2a_fig5_vset_T0.pdf` (+ .png). Time: run time 6 s.
- Caveat (checker): the V_set(T0) slope is a prediction from models two of which are pinned to the single measured point.

**`G2a/g2a_04_recheck.py`: are the report's numbers right?** Recomputes every Task 2/3 number of the report from the
raw files with independent loaders and prints a table (report | re-check | verdict).
- Result: all confirmed (V_set 2.785 +- 0.092 V, V_reset 0.287 +- 0.026 V, R_HRS 52.3 kOhm, T_IMT 60.74 / 58.06 C,
  hysteresis 2.68 K, R_S,min 4.30 kOhm ...); P_set over 4 loops is 0.258 +- 0.018 mW (the report's 0.27 mW is the
  first loop); one point of cycle 2 that the report averaged across the transition is not confirmed.
- Output: `G2a/results/recheck.json` (no figure). Time: run time < 2 s.

**`G2a/g2a_05_checks.py`: the checker's extra tests.** Field term without the offset correction, sensitivity of the
exponent alpha, and the pulse cross-check (the factor 2 of the 50 Ohm generator).
- Result: V_c > 11 / 29 / 42 V (fits up to 0.5 / 0.7 / 1.0 V), > 15 V fit-free; alpha 1.4-3.5 depending on the R0
  definition; the 9 V, 1.58 mW pulse on R5C5 implies a heat-path time constant > 12-25 us if it reached the device.
- Output: `G2a/results/checks.json`. Time: run time < 2 s.

## 2. Pulsed data: delay, relaxation, and why R5C5 did not switch (chapter G2b, `sections/G2b_analysis_pulsed_dynamics.tex`)
`G2b/g2b_common.py` holds the loaders, the circuit (50 Ohm source, device, 50 Ohm load) and the fitted parasitic
response of the chip. Run 01 -> 04 in order (each later script reads `results_0*.json`). **Caveat for all of G2b
(checker):** values read within 150 ns of an edge depend on the parasitic-response model; device 2p2 is not R5C5.

**`G2b/g2b_01_resistance.py`: did R5C5 change during its 9 V pulse?**
- Result: probe throughput eta = 0.983, SMD reference 5.04(7) kOhm (report reproduced); R5C5 went from
  **62.1 +- 1.5 to 54.5 +- 0.8 kOhm (-12 +- 3 %)** during the pulse; the report's "did not change" is corrected.
  A chip parasitic of about 1 mV per volt of step (35 ns + 350 ns) was found and removed.
- Figure: `figures/G2b/G2b_fig1_r5c5_pulse.pdf` (+ .png). Time: run time 3 s.

**`G2b/g2b_02_set_thermal.py`: what does the set of device 2p2 need?** Voltage and power on the device, global
heating and field fits of the HRS under 3, 4, 5 V pulses, incubation time and energy of 15 set shots.
- Result: 2p2 sets at 10.1 V and 3.8 mW after **78 +- 3 ns** and **223 +- 13 pJ** (about 310 pJ raw), while an 8 V
  pulse with at least as much energy (304 pJ) does not: energy alone is not the criterion. A one-node thermal model
  runs away only at 12 +- 2 V; a field law (V_c = 41 V) fits as well as heating.
- Figure: `figures/G2b/G2b_fig2_set_transition.pdf` (+ .png). Time: run time 57 s (the slowest analysis script).
- Caveat (checker): the energy gap depends on the parasitic model; heating vs field for the HRS decrease is undecided.

**`G2b/g2b_03_relaxation.py`: how fast does 2p2 recover after the set?**
- Result: t50 = **120 +- 25 ns** for read-out <= 0.95 V and 1.05 us at 2.0 V (report reproduced; 112 / 960 ns with
  the parasitic removed); a one-node heat-balance fit fails (chi2/dof = 27).
- Figure: `figures/G2b/G2b_fig3_relaxation.pdf` (+ .png). Time: run time 76 s.
- Caveat (checker): the holding level V_h = 2.12 V comes from an assumed law; a law without a holding level fits
  almost as well, so it is not shown by the data.

**`G2b/g2b_04_r5c5_outcome.py`: what would R5C5 have needed?**
- Result: the DC self-heating coefficient (2.0-2.6 per mW) is about 22 times the 333 ns value, so the DC heat path
  is slow (tau > 5 us, 2 sigma); R5C5 would have needed 10-16 V on the device (5.1-8.1 V entered) against the 9.0 V
  applied (generator limit about 10 V).
- Figure: `figures/G2b/G2b_fig4_outcome.pdf` (+ .png). Time: run time 4 s.
- Caveat (checker): tau > 5 us uses a device state a week earlier and conflicts with B8's 0.1 us estimate.

## 3. Smaller questions about the same data

**`B1_arrhenius.py` (chapter B1): activation energy of the R(T) insulating branch, quick version.**
- Result: E_a = 0.244-0.275 eV depending on the fit window (0.252 +- 0.001 eV for 30-50 C), 0.265 eV cooling; the
  two-point value 0.292 eV. (G2a's 243 +- 6 meV with a full uncertainty is the value to quote.)
- Figure: `figures/B1/B1_arrhenius_r5c5.png`. Time: run time < 2 s.

**`B3/b3_thermal_test.py` (chapter B3): what uniform temperature would explain the resistance at the set?**
Maps the HRS resistance during the sweep onto the equilibrium R(T).
- Result: uniform-equivalent temperature at the set **43-44 C** (R about 30 kOhm, E_a = 0.293 eV fit), far below
  T_IMT; effective R_th about 1.3e5 K/W; the first-loop jump to 23 kOhm corresponds to 52 C.
- Figure: `figures/B3/b3_thermal_test.png` (+ .pdf). Time: run time 3 s.
- Caveat (checker): mixes R(T) and I(V) taken a week apart with the sensor beside the chip.

**`B8/b8_rth_reconcile.py` (chapter B8): which thermal resistance is the right one?** Reads G2a's per-loop results.
- Result: hot-spot value (T_IMT - T_amb)/P_set = 127 / 134 / 133 / 148 K/mW per loop, **135 +- 9 K/mW**, against
  the mean 60 K/mW of the current path; the measured reset power (0.19-0.20 mW) matches the hot-spot holding power
  (0.24 mW), not the mean one (0.54 mW). Prints a table of hot-region radius and time constant for each R_th.
- No figure. Time: run time < 2 s. Needs G2a's `results/thermometer.json`.
- Caveat (checker): the radius uses a hemisphere-in-half-space formula: order of magnitude only.

**`W2/w2_filament.py` (chapter W2): why does the LRS hold a constant voltage?** Fits a hot-filament heat-loss model
to the LRS points and inverts the electrode-sunk limit.
- Result: plateau 230.6 +- 1.2 mV while R_LRS falls 452 -> 133 Ohm; kappa x rho = 2.1e-4 V^2/K; filament
  R_th 160 K/mW at the reset; oscillator window for R_S = 10 kOhm 3.72-7.01 V, none for 2.17 kOhm.
- Figure: `figures/W2/W2_fig_lrs_model.pdf` (+ .png); `W2/results.json`, stored output `W2/run_output.txt` (this run
  reproduced it). Time: run time 3 s. Needs G2a's results.
- Caveat (checker): all thermal quantities depend on the unknown lead resistance; the flat plateau disappears for a
  60 Ohm lead.

**`W3/w3_rt_loop.py` (chapter W3): is our R(T) loop narrow because the sensor lags?**
- Result: loop width 2.6 / 2.7 / 3.2 K at 10 kOhm / 1 kOhm / 300 Ohm against 7.5 K digitised from Posa 2023 (7.2 K
  stated); the cooling branches agree within 0.9 K, our heating branch is 5.7 K lower; a 30 s sensor lag would be
  needed (0.162 K per second of lag), and the top-of-run timing argues against it.
- Figures: `figures/W3/W3_overlay.png`, `figures/W3/W3_lagtest.png`; `W3/w3_results.json`. Time: run time 4 s.
- Caveat (checker): the digitised Posa loop is an estimate; the lag test is weak (one run).

**`G1/G1_rt_definitions.py` (chapter G1): does T_IMT depend on how it is defined?**
- Result: 1 kOhm crossing 60.74 C (heating) / 58.06 C (cooling); steepest slope at 61.67 / 58.30 C; hysteresis
  2.68 K or 3.37 K by the two definitions.
- Figure: `figures/G1/G1_rt_definitions.png`. Time: run time 2 s.

**`G1/G1_pulse_voltage.py` (chapter G1): how many volts did R5C5 really get during its pulse?**
Three estimates (generator scaling, edge shape of the clipped reference, transmitted current) and a test of the
generator load setting on all 26 shot files.
- Result: every file was taken with the generator set to a 50 Ohm load (pre-pulse read 1.003-1.017 times the entered
  value into 50 Ohm), so the device saw about twice the entered amplitude: **9.05 V** (band 5.11-10.45 V), 1.5 mW.
- Figure: `figures/G1/G1_pulse_voltage.png`; `G1/G1_pulse_voltage.json` (read by B4). Time: run time < 2 s.

**`G1/G1_transmission.py` (chapter G1): how sensitive is the 50 Ohm transmission method?**
- Result: relative resistance error 0.1 % at 60 Ohm, 1.2 % at 5 kOhm (calibrated on the SMD test), 5 % at 22 kOhm,
  **12 % at 51 kOhm**: the method is poor for the insulating state.
- Figure: `figures/G1/G1_transmission.png`. Time: run time 2 s.
- Caveat (checker): a scaling of one SMD test at 5 kOhm.

**`B4/b4_delay_law.py` (chapter B4): do our pulse outcomes fit the thermal delay law?** Places all pulses on
t_d = tau ln[P/(P - P_th)] with powers recomputed from the raw files (G2b loaders, G1 voltage band).
- Result: R5C5 got **1.49 mW** (0.84-1.72 mW) for 333 ns; with the DC threshold 0.27 mW the law predicts a set within
  20-200 ns, and it did not. All outcomes fit one fast heat path only with a pulsed threshold P_th >= 1.2 mW and
  tau <= 0.21 us; 2p2's incubation time does not depend on the rest time before the shot (r = -0.01).
- Figure: `figures/B4/B4_delay_law.png` (+ .pdf); `B4/results_b4.json`. Time: run time 5 s. Needs G2b and G1.
- Caveat (checker): the 2p2 powers rest on G2b's parasitic kernel; R5C5's DC threshold is used for another device.

**`E2/E2_osc_tempco.py` (chapter E2): how temperature-sensitive would an R5C5 oscillator be?** Model built on lab
numbers (Thevenin charging, V_set(T) and R_HRS(T) terms).
- Result: at 4 V the frequency (60.7 kHz) changes by **+4.7 to +7.0 %/K**; at 5 V by 2.8 %/K (102 kHz).
- Figure: `figures/E2/E2_osc_tempco.png` (optional argument: output file). Time: run time < 2 s.
- Caveat (checker): T0 = 23 C assumed, linear V_set rule borrowed from Posa, fixed R_L and R_H: order of magnitude.

**`E3_firing_probability.py` (chapter E3): is the V_set spread usable as randomness?**
- Result: V_set = 2.785 V, s = 0.091 V (CV 3.3 %), but the 95 % interval of s is 0.052-0.341 V with 4 loops;
  13 / 51 loops would be needed for 20 / 10 % precision on s; a drift of -69 mV/loop leaves a random part of only
  ~21-25 mV. As a sigmoid: P(set) = 0.18 at 2.70 V, 0.52 at 2.79 V, 0.90 at 2.90 V.
- Figure: `figures/E3/E3_vset_sigmoid.png`. Time: run time 4 s.
- Caveat (checker): four loops cannot separate drift from noise.

## 4. Uncertainty budgets (chapter X2, `sections/X2_uncertainty_budgets.tex`)

**`X2/x2_budgets.py`: how well do we really know each lab number?** GUM-style budgets from the raw files.
- Result: SMD resistor **5.17 +- 0.03 kOhm** (DC) and **5.04 +- 0.09 kOhm** (pulsed), agreeing at 1.4 sigma;
  **T_IMT = 60.4 +- 2.1 C** heating, 57.7 +- 2.1 C cooling after the IEC 60751 correction (limited by the myDAQ
  meter); V_set drift -69 +- 11 mV/loop but only suggestive (rank p = 0.08); t50 = 120 +- 25 ns, robust to the
  smoothing choice.
- Figures: `figures/X2/x2_T_budget.png`, `figures/X2/x2_vset_pulsed.png`; `X2/x2_results.json`, stored output
  `X2/x2_output.txt` (this run reproduced it). Time: run time 4 s.
- Caveat (checker): meter accuracy, Pt1000 class, terminator tolerance and lead resistance are assumptions.

**`X2/x2_extra.py`: zero-level drift of the pulsed SMD shot.** Imports `x2_budgets` (which re-runs it and rewrites
its figures), then checks the zero level: R = 5033-5044 Ohm for different zero windows (5041 Ohm in the budget).
Time: run time 4 s.

## 5. Plots of literature values (no lab data)

- **`C3/C3_energy_map.py`** (chapter C3): energy per spike against firing frequency for published neuron devices
  (Fang et al. 2026, Table 1) with our 3.85 nJ / 60 kHz estimate as a star. Figure
  `figures/C3/C3_energy_vs_frequency.png`. Caveat: Fang's table mixes energy and power columns. Time: run time 2 s.
- **`D1_adc_bits.py`** (chapter D1): ADC bits needed for lossless crossbar read-out against the rows summed
  (prints 13 and 8 bits for the two marked cases). Figure `figures/D1/own_adc_bits.png`. Time: run time < 2 s.
- **`F1/timescales.py`** (chapter F1): characteristic times of VO2 devices against quantum neuromorphic
  demonstrations. Figure `figures/F1/timescales.png`. Time: run time < 2 s.
- **`H2/timeline.py`** (chapter H2): timeline of neuron models, devices and machines 1940-2026. Figure
  `figures/H2/timeline.png` (+ .pdf), also copied to `Presentation/assets/`. Time: run time < 2 s.

## Other files here
- `G3b/run_all.py` runs the G3b **simulations** (they live in `../simulations/G3b/`); not part of `run_all.sh`.
- `G3a/README.txt` points to the G3a simulations.
- `H2/abstracts_*.txt`, `W3/posa_fig1_raw.png`: inputs of those scripts.

## Change made on 25 Nov 2026
`E2/E2_osc_tempco.py` needed its output file as an argument and failed without it; it now defaults to
`figures/E2/E2_osc_tempco.png`, found relative to the script (the figure is byte-identical to the chapter's). No
other analysis script was changed; all 26 ran, and every figure and results file they rewrote is identical to the
version before the run (PNG bytes, PDF pixels, JSON bytes).
