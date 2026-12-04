# S2 update (25 Nov 2026): question bank after W1-W4, X1, X1b, X2, the G2b check and the repairs

Build: `check_chapter.sh S2` -> CHAPTER OK (42 pages). The only overfull line is the unchanged koomey2025electricity
URL in the bibliography. Pages 2-4, 9 and 16 were rendered and looked at (caution box, definitions table, top-15, new
items): no broken tables or boxes. Total: 151 `\QA` items (was 130).

Sources used: LAB_CONTEXT.md (incl. the 10:40 and 10:50 blocks), notes/_settled.md (the 18 settled statements; the
bank follows it), _consistency.md, the chapters and their `_check.md` / `_repair.md` reports. S5 has no checker's
report and was not used. No new literature: every citation is an existing key of a topic chapter; 15 entries were
copied unchanged into bib/S2.bib (balogh20211, kumar2025noise, topalian2015resistance from W4; goodwill2019spontaneous
from W2; paul2026multi, ramirez2009first, sharoni2008multiple, park2013measurement from W3; molnar2026neural,
pollner2025vo2 from X1b; owon2023xds3000, siglent2017sdg1000x from W1; siglent2025sdg1000xmanual from G1;
huang2024memristor from D2; levy2021communication from A3).

## 1. Top 15, reworked for the supervisor (Pollner: oscillator paper, 2p2 relaxation data)
Each answer has at most five sentences, a number/formula line and the chapters to read.
1. Task 5 circuit and expected CH1 trace (W1): shunt reads device current, few-mV leak, 0.4-0.9 V spikes, 546 us /
   29-period burst, enter 2.0 V for 4 V.
2. Oscillation condition and frequency (C1 repair): 4.3 kOhm; 58 +- 4 kHz, 45-70 kHz; Vset drift dominates
   (dlnT/dlnVset = 3.3); outside scenarios 27 kHz / none below 4.5 V.
3. Comparison with his RS-C oscillator and the top-frequency limit (X1b): 4.3 vs 4.5 kOhm, LRS 0.23 vs 0.6-0.7 V,
   nF data on or 1.6x below the leak curve, cable cap 5-8 MHz, 167 MHz in-line, reset-time limit above 75 MHz,
   fast devices Vset < 2.5 V.
4. Relaxation slows with readout vs his readout offset (G2b checked, X1b): 0.12 -> 1.05 us vs 4.4/9.6/28.8/>>100 ns;
   no holding level claimed (settled #6).
5. Non-exponential relaxation (G2b): beta = 1.8.
6. Voltage on the device in the pulse (G1 repair): 9.0(1) V, bounds 5.1-10.1 V.
7. Why R5C5 did not switch (B4 repair, G2b, settled #3-5): 1.5-1.6 mW below 2p2's 2.3-2.9 (no set) / 3.8-4.5 mW
   (set); delay law with DC threshold fails; slow DC path > 5-12 us (inference); R fell 12(3) %.
8. Thermal or field vs Posa 2023 (B3 repair, G2a, X1): Vc > 15 V vs 7.9-9.6 V; hot spot 135 vs 60 K/mW; Pset(T0).
9. Constant LRS voltage and reset (W2): 230.6 mV, width x3.4, V_h = sqrt(8 kappa rho dT), 201 uW reset.
10. R(T) loop and +32 % (W3, B2, settled #13-14): lag sign rule, 30 s needed, branch 1.4-1.5x with same slope, about
    half the rise still there 70-80 min later.
11. T_IMT and why lower (X2, B2, X1, settled #12): 61 +- 1 / 58 +- 1 C reproducibility, about 2 K absolute,
    60.4(21) C corrected, 6.5(21) K below 340 K.
12. Uncertainties that differ from the report (X2): SMD 5.17(3) and 5.04(9) kOhm, T_IMT, t50 s.e. 0.01 us, drift
    p = 0.08, 10 ns = first halving only.
13. Noise (W4): myDAQ floor 195 uV vs 1.2 uV needed; Schmid factor 4 to almost 10; 0.9 % vs 1 %.
14. One of five devices (B2 repair): silent devices 0.17-0.20 mW = 67-76 % of Pset.
15. Energy per set vs femtojoules (G2b, X1, B8): 223 pJ corrected / about 310 pJ raw / about 1 nJ.
Moved out of the top 15 into the sections: Vset +- (results, merged with "why did Vset fall"), the 10 ns bound
(methods, merged with X1/X2), the transmission accuracy (methods, merged with "derive"), "what next time" (failed).

## 2. Added to the thematic sections (new items)
- VO2 physics: first-order reversal curves (W3); hysteresis width rewritten with W3 sources; steps with Sharoni 1/L
  and exponent 2.45.
- Device: under/over-oxidised R(T) (X1); effective gap 99.5 nm (X1); constant I_set (X1); Pt/SiO2 vs Au/sapphire
  (X1b); jump instead of NDR (W2); delay-law fit with a pulsed threshold (B4 repair). Chip QA merged with X1
  "closest published device"; film QA merged with X1 "why oxidise V"; "prove non-thermal" merged with X1 Pset(T0).
- Methods: 10 ns bound; resistive vs capacitive response (X1); why not scope on the node, shunt/burst (W1); noise
  measurement and normalisation, noise level and volume, temperature control, 1/f vs telegraph (W4, X1). SMD QA
  merged with X2/G1 (contacts <= 2 Ohm, part marked 4701); temperature-scale QA now +-2 K (X2); series-resistor QA
  gets the oscillator window (W2); overshoot QA gets the checker's SMD test and the RC-branch wording.
- Results: threshold-variability limit (X1, W4); merged Vset +-/drift QA; "60, 83, 135, 144" QA (B8 repair, reset
  holding-power check); t50 QA with X2 s.e.; T_IMT decimals QA.
- Failed: "what to correct" rewritten (oscillator, 12-20 % fall, uncertainties); loop-1 step = two-level event (W4);
  "what next time" moved here.
- Oscillators: top frequency merged with X1b (GHz question, 167 MHz not routine); capacitor merged with X1b (1 pF
  rescue); energy per oscillation per settled #16; Molnar two-memristor neuron (X1b); Maher at 220 K (C5 repair).
- Applications: cochlear encoder amplitude (sensor QA), 3 % at 37 C and the 640 uW budget (X1b).
- Comparison: energy-per-spike definitions (A3 repair); course reference [3] (D2 repair).

## 3. Corrected or removed (history of earlier drafts, outdated values)
- Removed: "Chapters B6, R5 and E5 say 45-50 C", "Chapters B4 and B8 and the report say no heating", "Chapter A1
  gives about 0.1 nJ", "Chapter B4 used the raw 22 kOhm", "Chapters B1, F4 and G1 give 0.25-0.29 eV", "quoted in some
  chapters", "Chapter C1's checker: treat this as open", "G2b has no independent check". The caution box now lists
  the values to use, not the history.
- The R5C5 pulse is no longer "disputed": G2b's checker confirmed the 12-20 % fall on raw data; G1 shows 9.0 V
  arrived; B4/settled #4 adopt it.
- Holding level V_h = 2.12 V no longer stated as a result (G2b check, settled #6); "ratio 8.1 from the law" -> 7.8;
  t0 100(5) -> 100(10) ns; 2p2 energy now 223 pJ corrected / about 310 pJ raw.
- T_IMT: +-1 C -> reproducibility +-1 C plus about 2 K absolute (X2, settled #12); loop centre 3 K below the group's
  nanogap; group's films 43-66 C.
- +32 %: "half of the rise probably still there 70-80 min later; rise scales with film resistance" (settled #14).
- Thermal time 0.1 us no longer attributed to R5C5 (settled #5): memristor-concept QA, synapse QA, time-constant QA
  and the "don't know" example now name device 2p2.
- Energy ratio vs 5 fJ: 5x10^4 to 2x10^5; oscillator energies: 3.85 nJ in C, about 6 nJ in the device, 14-15 nJ
  from the supply (settled #16).
- Takeaways, how-to-use paragraph, definitions table (T_IMT, t50, SMD rows) and notes/S2.json updated.

## Doubts kept in the text
Whether a holding level exists; 223 vs about 310 pJ; the slow DC path of R5C5 (inference); the parasitic's origin;
hot-spot size; every own-model number of the Task 5 circuit. Lag sensitivity is given as 0.16 K/s (W3's checked value;
_settled.md says about 0.17).
