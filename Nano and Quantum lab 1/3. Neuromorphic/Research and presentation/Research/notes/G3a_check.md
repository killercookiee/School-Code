# G3a check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/G3a_simulation_oscillator.tex`, scripts in `Research/simulations/G3a/`.
Own check scripts (not the author's functions) were kept in the session scratchpad: own Arrhenius fit, own steady-state fold analysis, own Euler oscillator with the measured HRS, own pulse-ratio analysis.

## 1. Build
`check_chapter.sh G3a` gave CHAPTER OK before and after the edits (10 pages). One LaTeX error that I introduced while editing (`\SI{80 x 80 x 60}`) was fixed.

## 2. Scripts rerun from a clean shell (`env -i`, neuro_venv python)
run_dc.py, run_osc.py and run_map.py ran without errors. Every number they print matched the chapter: Rth 83 (78-91) K/mW, 143 K/mW giving a set at 2.09 V, Rth_LRS 184, B2 2.74 V / 0.28 V / 0.70 mA, 43.5 vs 46.1 kOhm at 1.8 V, 53.3 / 27.1 kHz, 6.41 / 15.65 nJ, 4.24 nJ, f vs C, sensor 1.86 %/K, convergence 0.15 %, window 3.75-7.0 / 4.5 V.
The scripts did NOT reproduce:
- "+-8 % from the spread of V_set". The model rerun with V_th = 2.70 / 2.88 V gives 60 / 45 kHz in the fast case (about +-14 %) and 29 / 24.6 kHz in the slow case (about +-8 %). The drift from 2.67 to 2.90 V gives 43-63 kHz. Corrected.
- "11.23 +- 0.52" (R5C5 pulse ratio). No script computes it. My own value from the raw file is 10.9 +- 0.6 on the plateau 0.17-0.45 us; it varies between 10.6 and 11.35 with the window. Corrected; the conclusion (R fell by less than about 10 %) holds.

## 3. Independent re-derivation of the central results
- R(T): Ea = 0.2573 eV (heating, 25-55 C), 1/a = 29.2 K at 22 C, 1 kOhm crossings 60.8 / 57.9 C, R_M = 58.8 Ohm. These agree. But the sub-range fits give 0.244 eV (25-40 C) and 0.298 eV (40-55 C), so the quoted +-0.001 eV is not believable. Changed to 0.26 +- 0.03 eV.
- **The thermal set: the main conclusion was wrong.** The chapter said that the set is "a runaway that starts about 29 K above the stage (near 51 C), before T_IMT". My steady-state analysis of the same uniform model (with RS = 2.17 kOhm) finds no fold before T_on for 83 or for 143 K/mW. The fold factor a(T)·ΔT·(R−RS)/(R+RS) at T_on is 0.79, below 1. The author's own B2 run has T = 51.5, 55.0 and 59.6 C at the last three steps before the set, so it sets at T_on. 83 K/mW works only because the uniform model has R_I(T_on) = 16 kOhm, which forces 0.17 mA / 0.46 mW at the set against the measured 0.09 mA / 0.26 mW. The model can match V_set or P_set, not both. I rewrote takeaway 1, Step 2 (fold equation removed), "What still fails", the ourlab physics point, the Q&A and the notes. The statement "Variants A and B give the same value" was misleading, because A's own run at 82 K/mW sets at 2.92 V; this is now stated.
- R_th^LRS = (57.7−22)/(0.29 × 0.67 mA) = 184 K/mW: confirmed. Its ratio to the HRS value (2.2) inherits the tuned 83 K/mW (it would be 1.3 against 143). "The heated volume is smaller" was downgraded to a hypothesis.
- Oscillator period: my own integration with the measured loop-1 HRS R(V), a 2.79 V threshold and C + Cp = 1.1 nF gives 19.1 us (52.4 kHz). The Thevenin formula gives 19.0 us. Both confirm 53 kHz. R_on = 10 / 100 Ohm changes f by less than 4 % (added). Window formulas: 3.71 V / 6.99 V / 4.33 kOhm confirmed. The model's 3.75 V lower edge is the first point of a 0.25 V grid; the leakage formula gives 3.6 V (now stated). The map shows a narrow window at 4.7 kOhm near 3.5 V (now stated).
- 50-ohm factor: the device receives 2 × 4.5 V × R/(R+2Z0) = 8.98 V, so P = 1.58 mW and Rth·P = 132 K, giving tau_th ≳ 15.7 us. Confirmed.
- Energy: 6.4 nJ in the device against 4.2 nJ capacitor energy, so about two thirds, not "almost all". Corrected.
- T0 = 22 C is assumed (the R(T) run starts at 24.9 C, and Task 2 has no temperature log). This is now stated, with its about 8 % effect on Rth.

## 4. Statements about our measurement (LAB_CONTEXT.md, report main.tex)
Checked: V_set 2.79 +- 0.09 V, V_reset 0.29 V, I_set 0.092 mA, I_reset 0.67 mA (report Table and appendix eq. osc), LRS 0.23-0.30 V, T_IMT 60.7 / 58.1 C, +32 % after the cycle, 52 / 54 kOhm, report window table (4.7: 3.2-3.5; 10: 3.7-7.0; 22: 4.8-15 V), the "about 11 us / order of 100 kHz" estimate (report l. 495-499), the R5C5 pulse of 4.5 V for 333 ns at about 9 V (report Table vo2, l. 322), and the 2p2 t50 of 0.12 us. Added: R after the R5C5 pulse = 67 kOhm (report Table vo2), which the chapter had not mentioned.
New observation from the raw data: loop 1 of R5C5 has two discrete HRS jumps (45 to 33 kOhm at V_bias 1.88 V, and 23 back to 40 kOhm at 2.42 V). Loops 2-4 are smooth, and all four loops set at 29-31 kOhm. Figure 1c now shows loops 2-4 as well.
LAB_CONTEXT open point 3 says "31 kOhm corresponds to about 45-50 C". On the measured heating branch I find about 43 C unscaled and 38 C after scaling to 52 kOhm. The chapter quotes 38-43 C; the LAB_CONTEXT figure is slightly high.

## 5. References (doi2bib.py, all four)
posa2023interplay, schmid2024picosecond, yi2018biological and maher2024cmos: each DOI resolves, and title, first author, year and journal match the .bib.
I checked the numbers against the PDFs:
- Posa: Tc = 66.22 C (p. 3); hysteresis 7.2 C; V_set 1.71 V; I_set about 40 uA, nearly constant; V_set falls linearly with base temperature (Fig. 2); Rth_boundary set to reproduce V_set (p. 5-6); Zener field term. All OK. "≈70 uW" is V_set × I_set (labelled).
- Schmid: 15 ps incubation, set after about 5 fJ (p. 6), HRS restored within 600 ps (p. 7-8). OK. The electrodes are V-shaped (a different geometry), so "same device family" was softened.
- Maher: Rs = 50 kOhm, C_L = 11.27 nF, VDD = 5 V, off-chip load capacitor, up to 9 capacitively coupled oscillators (experimental). The measurement was made **at 220 K** on an 80 × 80 × 60 nm³ crossbar device. This was added to the text and the table.
- Yi: 5.6 fJ/spike is the *estimated human-brain* energy use, surpassed at neuron sizes below 3 um² (p. 9). The wording was corrected.

## 6. Figures and PDF
All four PNGs and all 10 PDF pages were looked at. Axes carry units, own-credit lines are present, and the captions match the content. Fixes made:
- G3a_dc_loop c: variant A drew a spurious diagonal line. It is now cut at the descending branch, the caption explains A's tail, and loops 2-4 were added.
- G3a_freq_map b: the panel letter and the parameter label sat on the analytic line. Both were moved.
After the changes, run_dc.py and run_map.py were rerun (logs in simulations/G3a/results/). run_dc.py now also prints the fold factor (0.79).

## Remains doubtful
- Rth_HRS = 83 K/mW and Rth_LRS = 184 K/mW are fit parameters of a model known to be wrong just before the set.
- The B2-T results (4.5 V window edge, +1.9 %/K temperature sensitivity) inherit the tuned Rth and the uniform HRS.
- tau_th of R5C5 is unknown. The "slow" 10 us case stands for an unexplained observation (no heating under a 1.6 mW pulse); the pulse may not have reached the active region.
- The 53 kHz prediction is marginal: 4 V is only about 0.4 V above the lower window edge, so f spans 43-63 kHz over the observed V_set drift.
- The parasitic capacitance Cp = 100 pF and T0 = 22 C are assumed.
- The peak current and the peak temperature of the model are unphysical (the chapter already says so).

## Doubts raised in proofreading

- (G3a/G3b) G3a 53 kHz / 19 us vs G3b 61 kHz / 16.5 us for the same Task-5 point: different assumptions (G3a R_HRS ~34 kOhm plus 100 pF cable; G3b R_HRS ~40 kOhm, no cable), both inside the confirmed 45-70 kHz. G3a unchanged; G3b got one clause saying why G3a gives 53 kHz.
- Fig. caption (Step 4) "Eq. 1.3 to 2 times above the model" vs Step 5 "constant factor 0.66": checked against results/map.json, the fast-case ratio is 1.84 (3.75 V) to 1.24 (6 V) across the window and 1.51 at 4 V = 1/0.66 (Eq. with C+C_p). Not an error; caption now says "fast-case model across the window (1.5 times at 4 V, the factor 0.66 of Step 5)".
- (G3b items: energy 0.85 mW/14 nJ, 1.5x of 11 us, 0.8 s at 60 kHz) see G3b_check.md; no change in G3a.
