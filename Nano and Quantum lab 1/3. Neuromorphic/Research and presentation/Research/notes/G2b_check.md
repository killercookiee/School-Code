# G2b check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/G2b_analysis_pulsed_dynamics.tex` (14 pages built). Final build: `check_chapter.sh G2b` -> CHAPTER OK, no overfull boxes.
Checker's own scripts (not in the study folder): `indep.py`, `indep2.py`, `indep3.py` in the session scratchpad; they read the raw files directly and use none of the author's functions.

## 1. Build
Built OK before and after the edits; there were no LaTeX problems to fix.

## 2. Scripts re-run (clean env, neuro_venv python)
All four scripts (`g2b_01` to `g2b_04`) ran without error and regenerated figures and `results_0*.json`. Every number in the text was compared with the printed output. All reproduce (eta 0.983, SMD 5.04(7) kOhm, R table, 62.1(15)/54.5(8) kOhm, kernel a1/tau1/a2/tau2, chi2 17.3/17.0/16.9, c = 0.08(2)/mW, tau < 40 ns, V_c = 41 V, t_inc 78.2(33) ns, 223(13) pJ, 0.99 nJ, 159/304 pJ, a = 0.16/0.25, V_crit 12(2) V, scan c >= 0.14, x plateaus, t50 table, tau 125 ns, c_r 0.92, V_hold 1.82 V, V_h 2.12(2), c_DC 1.95-2.59, ratio 22, tau_s > 5/8.5/19.6 us, the four scaling voltages, noise table), with one exception:
- "ratio 8.1 from the law" (Step 3): the script does not print it, and the law with V_h = 2.12 V gives 7.8. **Corrected to 7.8.**

## 3. Independent re-derivations
- **Circuit / factor of 2:** the files have `awg_load_ohm=50`, so the entered amplitude is the matched-load voltage and the open-circuit voltage is 2 V_in. V_dev = 2 V_in R/(R+100) is correct (4.5 V entered gives 9.0 V on R5C5; 5 V gives 10.1 V on 2p2).
- **R5C5 during the 9 V pulse (claim on p.1 and Sec. 1.2):** raw, with no kernel: last 180 ns of the pulse 52.4 kOhm; long low-voltage readouts 62-63 kOhm (check shot) and 66.5 kOhm (1-2 us after the pulse). A drop of 12-20 % is in the raw data, so the correction of the report's "did not change" **survives**. "Ohmic up to 1 V" is only approximate: the DC check gives 78 kOhm at 0.25 V and 74 kOhm near 0.9 V. **Text changed** to "nearly ohmic (5 %)".
- **Thermometer:** ln R(T) heating branch: 3.1-3.3 %/K, T1 = 31-32 K, T_IMT - T0 = 35.8 K. Agrees.
- **2p2 set:** t_inc from 10 % of the edge to 16.5 kOhm, raw log-interpolated: 76.4 +- 3.1 ns (15 distinct shots; one duplicate file confirmed). Agrees with 78(3).
  - **Energy:** a raw integration of V_dev I gives 309 +- 18 pJ up to t_inc and 323 pJ for the whole 4 V pulse, against the author's corrected 223 and 304 pJ. The conclusion "energy alone is not the criterion" survives (the 4 V pulse delivered at least as much), but the gap depends on the parasitic model. **Text changed** in the takeaway, Step 2, the talk bullet and the caution box.
- **Runaway:** sqrt(R0/(e c)) with R0 = 33 kOhm and c = 0.08/mW gives 12.3 V. The steady state x e^-x = 0.25 gives x = 0.36. Correct.
- **c_DC:** from raw Task 2: set after 2.896 V, 0.094 mA, 0.273 mW, R 30.8 kOhm; low-V R 54.8 kOhm gives c_DC = 2.1/mW. Agrees.
- **Relaxation:** own t50 (5-point average, own edge origin) gives 111 +- 22 ns for levels <= 0.95 V and 1.07 us at 2.0 V. A fit of the author's law gives t0 = 90 ns, V_h = 2.09 V (chi2 10.6 / 11). **But** t50 = t0 exp(bV^4), with no holding level, gives chi2 12.2, and a linear pole gives 11.2. The holding level is **not shown by the data**. **Rewritten** in the takeaway, the empirical-law paragraph, the Fig. 3 caption, the talk bullet, the QA and the caution box. t0 error widened to +-10 ns. The claim "the current at V_h equals the DC reset current" was dropped (0.57 vs 0.67 mA, different devices, extrapolated).
- **Parasitic kernel origin (new test):** the SMD-resistor shot (80 mV range, same needles) shows no undershoot after its -1.75 V falling edge. Measured about +0.1 mV 35 ns after the edge, where a 1 mV/V kernel would give -0.6 mV. So the parasitic belongs to the VO2 chip, not to the set-up.
  - The QA claim "1 pF, a plausible pad capacitance" was physically incomplete: 1 pF across 100 Ohm decays in 0.1 ns. Rewritten as an RC branch charged through tens of kOhm. Added to the text and marked as the checker's test.
- **Assumptions / tuned parameters:** PULSE_GAIN = 1.005 is measured from the unclipped shots (0.3-0.7 %), not tuned. The guard time of 35 ns is stated. c = 0.08(2) is an honest range over the fits. No silently tuned parameter was found.

## 4. Statements about our measurement (vs LAB_CONTEXT and Lab Report/main.tex)
- Report table (main.tex l.322-323): R5C5 51(2) / 51.0(4) / 67(1); R2C5 68.8(7) / 66.3(2) / 76(2). Matches.
- "stayed at 51 kOhm", "did not change" (main.tex l.328 and l.358): quoted correctly.
- Supervisor set: "near 22 kOhm for 30 ns, halved between two points, 6 kOhm at end, upper limit 10 ns" (l.351). Quoted correctly.
- t50 0.12(3) us and 1.05 us (l.354). Matches.
- Check shot 7 min before the pulse (14:54 vs 15:01) and the pulse 80 min after the Task-3 DC check (13:41). Both confirmed from the file headers.
- Generator limit: the chapter said "5 V into 50 Ohm, i.e. 10 V", which was not sourced, and web search was unavailable. The manual says "peak-to-peak output amplitude of up to 20 V"; the report says "close to the output limit of the AWG". **Rewritten** as an inference from the manual.
- **Cross-chapter conflict:** LAB_CONTEXT (B8) gives R_th about 140 K/mW and tau about 0.1 us. With those values the 1.5 mW, 333 ns pulse would have heated R5C5 by about 200 K and set it. G2b's data contradict this. One sentence was added in Step 4. B8 was not edited.

## 5. References (doi2bib on every DOI; local PDFs read)
All 4 DOIs resolve, and title, first author, year and journal match the .bib (posa2023interplay, schmid2024picosecond, bohaichuk2019fast, schmid2026voltage). Quoted numbers:
- Schmid 2024 (p.1, 3, 4, 6, 8): 20 ps pulses, <= 1.7 V, R_HRS about 30 kOhm, set (reset) 550 (250) mV, the t_inc definition 10 % to 15 kOhm, about 5 fJ (of which about 4 fJ capacitive, about 1 fJ Joule), within 600 ps, and micron-scale devices with 10s-100s of ns. All verified. Errors found and fixed:
  - **"incubation 15-30 ps"**: the text says only "down to 15 ps". Changed in the text, the table and the Fig. 4 caption.
  - **Voltage convention:** 1.7 V is the incoming amplitude V_In (= our "entered"). The paper's threshold is V_In about 1 V, about 2 V on the device. The chapter compared 10.1 V on the device with 1.7 V incoming ("six times"). **Fixed** to about five times on a common convention, in the text and the table.
- Posa 2023 (p.D-F): V_set 1.71 V, I_set about 40 uA, alpha 0.9-1.07 at 0.05-0.4 V, P_set extrapolates to about 80 C vs Tc 66.22 C, neither pure model works. All verified. "Our data repeat both findings" changed to "are compatible with" (field and heat fit equally well).
- Schmid 2026 (Sec. on fast pulsed LRS readout): 3 ns linear, 2 us order-of-magnitude non-linearity, 100 us at 50 mV between shots. Verified. The QA claim "the same slowing ... is reported" overstated the paper (it reports a change of resistance or volume, not of relaxation time). **Rewritten.**
- Bohaichuk 2019: L = 5 um, W = 4 um, 17 ns and 0.24 ms. Verified.

## 6. Figures and pages
Figs 1-4 and all 14 built pages were viewed. Axes carry units, there are no overlapping labels, and own-work credit lines are present. Fig. 4 caption: "ten times the power at any duration" corrected to 4 (DC) to 15 (pulsed) times; added the capacitive share of the 5 fJ and the 150 ms duration used for the DC points. Fig. 2 caption: added "entered" and the on-device voltage.

## Also updated
`notes/G2b.json`: the summary, key numbers, slide suggestions and QA now use the corrected wording (energy, holding level, generator limit, Schmid voltage convention and incubation range).

## Remains doubtful
1. Holding level V_h = 2.12 V entered (4.2 V on the device): depends on an assumed law; not shown by the data.
2. Energy before the set: 223 pJ (corrected) vs about 310 pJ (raw); depends on the parasitic kernel.
3. tau_s > 5 us for R5C5's DC heat path: rests on c_DC from a device state a week earlier (R changed 54 -> 72 -> 62 kOhm). It conflicts with B8's 0.1 us single-region estimate.
4. Heating vs field for the HRS decrease: undecided (all three fits equal).
5. Generator limit of about 10 V on the device: inferred from the manual's 20 Vpp, not from a datasheet.
6. Origin of the parasitic RC path (film or substrate): plausible, not measured.
