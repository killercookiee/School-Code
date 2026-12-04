# G3c check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/G3c_simulation_neurons.tex` (all results are simulations from the measured R5C5 I(V)).

## 1. Build
`check_chapter.sh G3c` printed CHAPTER OK before and after the changes (14 pages). No LaTeX problems.

## 2. Scripts re-run from a clean shell (`env -i`, neuro_venv python)
All five scripts (`simulations/G3c/g3c_1..5_*.py`) ran, outputs identical to the stored `*.out`.
Every number in the text was compared with the `.out` files:
- LIF (g3c_1): R0 49.0 kOhm, V1 3.30 V, p 4.98; rheobase 69.6 / 87.4 / 92.2 +- 4.2 uA; f-I 21.2/62.6/99.8/167.7 kHz, max 207 kHz;
  t_c 15.48 us, t_d 0.367 us; bench 59.7 kHz (45.1 / 70.4), 105 kHz at 5 V; windows 3.20-3.44, 3.66-6.99, 4.71-15.03 V;
  E_C 3.84 nJ, E 6.31 nJ (1.6x), 1 pF 10.9 pJ (2.8x), leak 0.24 mW. All match the text.
- Stochastic (g3c_2): CV 0.088/0.047/0.037, stuck 18.6 %, widths 5.8/17.0/58.6 uA match.
  **BUG fixed:** the script printed I_50 = 50.0 uA (it interpolated at P = 0 instead of 0.5, giving the grid start).
  The text's 164.5 uA was not produced by the script. Fixed `np.interp(0, ...)` -> `np.interp(0.5, ...)`; now prints
  164.5 uA for all three sigmas, matching the text.
- Coincidence (g3c_3): V_rest 2.397 V, r_diff 19.8 kOhm, 405 uA, windows 8/18/34 us vs linear 11.8/24.3/44.0 us match;
  the text's "25-60 %" overestimate is really 29-48 % -> changed to "about 30-50 %".
- Two-device (g3c_4): 2.51/2.48 V, ISI 37.8 -> 29.2 us, onset 33/35 uA (25.3 kHz), block from 150 uA, bursts 7 spikes /
  12 us / 262 us, 6 spikes / 129 us, swing 2.36 V: all match.
- Classifier (g3c_5): 0.876/0.984/0.972/0.968/0.929 with SDs: match.

## 3. Independent re-derivation (own code, `scratchpad/g3c/indep3.py`, no vo2dev functions)
Leak taken from the raw 3-cycle file by binning (no fit), own integration of dt = C dV / I_net, analytic discharge.
- Set/reset points from both raw files: V_set 2.896/2.797/2.775/2.673 V, I 94.1/93.6/94.8/86.4 uA, reset 0.302/0.300/0.248/0.297 V
  at 0.668/0.673/0.964/0.674 mA -> identical to the report's appendix table and to the script constants.
- Rheobase = leak at V_set: 91.9 uA (raw) vs 92 +- 4 uA quoted. OK.
- Current-source f-I at 1 nF: 21.1/62.7/99.9/167.7 kHz. OK.
- Bench oscillator 4 V / 10 kOhm / 1 nF: 59.5 kHz (text 60), V_set 2.67 V: 70.8 kHz. OK.
  V_set 2.90 V: **no oscillation** with the raw leak extrapolated linearly above 2.80 V (author: 45 kHz from the fitted
  extrapolation). The 45 kHz end is extrapolation-dependent -> caveat added in the takeaway, Program 1 and the QA.
- Thevenin: 3.01 V through 7.5 kOhm (text 3.0 V, 7.6 kOhm). Report formula 11.2 us. OK.
- Energy at 1.5x rheobase: 6.1 nJ (1.59 E_C) at 1 nF, 10.9 pJ (2.84 E_C) at 1 pF. OK.
- r_diff at rest under 60 uA: 20.8 kOhm (raw, +-50 mV) vs 19.8 (fit). OK.
- P(spike within 20 us) centre by own Euler: 164.5 uA. OK (confirms the text, not the old script print).
- Units/factors: no 50-ohm transmission data enter the simulations; the only 50-ohm-related number is Schmid's <=1.7 V,
  which is the incident amplitude; a note on the factor ~2 across a high-R device was added.
- Parameters set by hand (all disclosed in the text): r_on = 90 Ohm chosen to land on the measured reset point;
  V_H = 0.23 V; dead time 0.12 us from another device (2p2); E = 2.65 V chosen to put devices at 90 % of V_set;
  Yi's C values borrowed. No hidden tuning found. Assumptions that the data cannot support: LRS clamp at tens of mA,
  quasi-static threshold on the us scale (Task 4 contradicts it for 333 ns), i.i.d. threshold noise.

## 4. Statements about our measurement (LAB_CONTEXT.md, Lab Report main.tex)
V_set 2.79 +- 0.09, V_reset 0.29 +- 0.03, I_set 0.092 mA, I_reset 0.67 (0.964 in cycle 2), LRS 0.23-0.30 V at 0.67-1.7 mA,
R 52 -> 31 kOhm, 60 Ohm metallic, 9 V / 333 ns no set, t50 0.12-1.05 us on 2p2, oscillator windows (report Table: 3.2-3.5,
3.7-7.0, 4.8-15 V; chapter within 0.1 V), 11 us / ~100 kHz estimate, first-loop steps at 1.86 and 2.42 V (raw file): all
consistent. Added: the report itself already says its estimate neglects the HRS current (the chapter implied otherwise).

## 5. References (doi2bib, Crossref)
All 5 DOIs resolve and match title/first author/year/journal: yi2018biological, posa2023interplay, schmid2024picosecond,
liu2023artificial, pickett2013scalable.
Numbers checked in the source text:
- Yi main text: 23 behaviours; CV 7-13 % for 50-600 nm; >26.6 M cycles; ISI median 29.3 us at 82.5 uA with noise;
  <0.1 pJ/spike; brain 1.8e14 spikes/J = 5.6 fJ; rule C2 < 0.35 C1 bursting, 0.35 C1 < C2 < C1 tonic/Class 1. OK.
- Yi Supplementary (downloaded to papers/yi2018biologicalSI.pdf): Table 2 tonic spike RL 5/5 k, C1 5 nF, C2 2 nF, +-1.5 V;
  tonic burst RL 10 k, C1 5-30 nF, C2 0, +-1.85 V; supplies across the table +-1.35 to +-1.85 V; ~1 nF stray added in
  simulations. Text corrected from "+-1.5-1.85 V" to "+-1.35-1.85 V"; burst C1 "20 nF" (text) vs "21 nF" (caption)
  harmonised as 20 nF + 1 nF stray, noted that 20 nF is inside Yi's 5-30 nF and that Yi used +-1.85 V there.
- Liu 2023 Table 3: NbO2 1R1C 0.8 mA ~1 MHz; VO2 Joule heating 20 mA ~10 MHz. OK. Liu also states Pickett 2013 used NbO2
  (Pickett abstract via PubMed does not name the material) -> liu2023artificial added to that citation.
- Posa 2023: V_set 1.71 V, R_s 380 Ohm, 10^4-10^5 cycles, same characteristic in negative polarity. OK.
- Schmid 2024 (arXiv copy): 20 ps, <=1.7 V, 15 ps incubation, a few fJ (1-5 fJ), HRS restored within 600 ps / 100 ps
  timescale. OK.
- Pickett 2013: abstract only (PubMed): two nanoscale Mott memristors, all-or-nothing spiking with gain, periodic spiking. OK.

## 6. Figures and PDF pages
All six figures read as images; axes have units, captions describe content, own-work credit lines present.
Fixed overlaps (scripts edited, numbers unchanged after re-run): energy (b) "outside model" label on the brain line,
energy (a) t50 label touching the discharge line; coincidence (a) legend over the traces; two-device (b) legend over V1;
classifier (a) legend over the boundary, (b) value labels crossing the error bars. Built PDF pages checked: tables and
figures render, no overflow.

## Other text changes
- Fit parameters: per-cycle ranges stated; pooled V1/p lie outside them (parameter correlation) -> only the curve matters.
- Differential resistance at set: "about 10 kOhm in the fit (about 5 kOhm in the last raw bins)".
- Excitation block wording: the one-device latch-up is an analogue of Yi's two-device behaviour.
- "about 10^6 times the brain" -> "about 7x10^5" (3.84 nJ / 5.6 fJ).

## Still doubtful (student should not rely on)
- The 45 kHz lower end of the Task-5 frequency range (extrapolated leak; could be no oscillation at V_set = 2.90 V).
- Any dynamics: instant switching, LRS voltage clamp at tens of mA (never measured), dead time from device 2p2,
  DC threshold assumed valid on the us scale (Task 4 contradicts it for 333 ns pulses).
- The 3 % threshold spread as noise: it is drift over 4 loops; all stochastic and classifier-noise numbers assume i.i.d. noise.
- Two-device results: E = 2.65 V chosen by us, capacitors borrowed from Yi; the model fails Yi's Class 1 onset.
- The classifier is a toy (two moons, readout trained in software); says nothing about scale.
- Biological membrane time constant (~10 ms) remains \unverified in the text.

## Doubts raised in proofreading

- "Careful" box "measured 3 % (SD 0.09 V of 4 loops)" vs Fig. 3 caption "assumed i.i.d. 3 % spread": the measured SD sets the size, the i.i.d. model is the assumption; the text says the measured value is mostly drift. Consistent, unchanged.
