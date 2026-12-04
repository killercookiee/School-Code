# S6 check (independent verifier, 25 Nov 2026)

Chapter: `Research/sections/S6_mock_examination.tex` (mock examination, 49 `\QA` items, four examiners).

## 1. Build
`check_chapter.sh S6` prints **CHAPTER OK** (31 pages). The only notes are the 35 cross-chapter references and an
empty year in `tisbaa275rtd` (a datasheet). After the edits I viewed pages 1, 3, 8, 23 and 25 as images: takeaways
and "How to use", the corrected 167 MHz answer, the cooling-branch follow-up with its new `\SIrange`, the lab
instructor's power answer, and the lists. They render cleanly, without overfull lines.

## 2. Citations
- A script compared the cite keys with `bib/S6.bib`: all 47 keys are present, and every entry is used.
- Each key fits its statement. Two fixes:
  - "43 to 66 C" cited only `posa2021rational`; the 66 C is Posa 2023, so both keys are cited now.
  - The Kalcheim sentence: see section 3.

## 3. Group papers and other sources checked in the PDFs (pymupdf full text)

**Pollner 2026**
- Confirmed:
  - the 167 MHz record;
  - d = 6.5 mm and 1.5 mm;
  - the step becomes "practically 2V0" because of reflection from RS;
  - more than 75 MHz is limited by the device;
  - a 1 pF capacitor restores oscillation for on-chip resistors (Fig. 4e, 47.7 MHz);
  - "about 50 periods ... to avoid sample degradation";
  - a reset of 4.4 ns at a 0.31 V offset, and much more than 100 ns at 0.64 V;
  - RS > 4500 Ohm;
  - Au/Ti on Al2O3.
- **Wrong, fixed:** 32 ps is the *one-way* transit d/v, and the paper counts "68 times bouncing back and forth" (68 x 32 ps = 2.2 ns). S6 said "one per round trip (32 ps) ... 68 round trips". It also called the paper's example values "your simulation parameters". Both corrected.
- **Fixed:** 0.31 to 0.64 V are *readout offsets*, not "the level left on the device".
- Readings from figures, kept and confirmed by the X1b checker: Fig. 1g (0.6 to 0.7 V up to 6 mA), spikes of about 4 mA, and nF points lying "on or up to 1.6x below" the curve.

**Schmid 2024**
- Confirmed: about 2 fF, about 5 fJ (about 1 fJ of it Joule heat), HRS back within 600 ps, a 20 ps / 0.2 V probe, 60 GHz, Au electrodes on VO2/V2O5 on sapphire, and a gap of about 30 nm.
- The 0.2 to 0.3 V holding level is a figure reading (X1).

**Posa 2023**
- Confirmed:
  - Ti/Au on SiO2/Si;
  - 66.22 C;
  - 565 meV;
  - P_set extrapolates to about 80 C, not 66 C, with both of the paper's readings (temperature-dependent heat transport, or nonlinear conduction);
  - alpha 0.9 to 1.07, fitted at 0.05 to 0.4 V;
  - V_set rising with the gap, 15 to 75 nm (Fig. 6a);
  - the 1.7 to 3.5 V for 20 to 40 nm is a figure reading confirmed by the X1/S1 checkers.
- **Fixed:** "you average 50 cycles per point". Fig. 2 points average 10 cycles and Fig. 6a points 50, so it now reads "10 to 50".

**Schmid 2026**
- Confirmed: Ti 10 nm / Pt 50 nm, a gap of 30 to 40 nm, cycle-to-cycle spread of 1 % (V_set) and 2 % (V_reset), HRS noise of about 1e-4, a read 3 ns after the step, and Eg = 460 meV (a model fit parameter).
- **Fixed (2 places):** S6 said the noise rises "about fourfold before the set, more than tenfold before the reset". The paper says "an order of magnitude increase ... near the transition points" in both regimes. Both places now use the paper's wording.

**Posa 2021**
- The paper attributes the low Tc to non-stoichiometry, stress from the SiO2 substrate, or small grains. S6 said "oxygen vacancies", and is reworded.

**Maher 2024** (main text, Table 1, SI and peer-review file)
- Confirmed:
  - 11,500 us at about 2 kHz;
  - up to 9 oscillators;
  - stable within 25 cycles;
  - over 62 % (graph C);
  - parameters set per graph (SI Table S4);
  - VTL/VTH of 0.46/2.60 V at 220 K and 0.29/1.12 V at 300 K;
  - 220 K chosen because the window narrows on warming and device variability prevents one common supply.
- The 17 % lower bound is a figure reading from C5.

**Other sources**
- Qiu 2023: confirmed (500 nm, about 0.1 K at 45 uW, 0.03 K at 2.5 um, sapphire).
- Kumar 2013: confirmed (16 um gap, IR maps with about 1 K and about 2 um resolution, STXM at 30 nm).
- Singh 2015: confirmed (a Poole-Frenkel-type field effect gives a 2nd harmonic, Joule heating a 3rd).
- Di Ventra 2009: confirmed (thermistors and VO2 films listed as memristive).
- **Kalcheim 2020, fixed:** S6 said that "there VO2 switched by Joule heating". That holds only for the *pristine* VO2 wire. The paper's headline is that non-thermal switching occurs in both VO2 and V2O3: defect-rich (irradiated) VO2 wires switch non-thermally too. Said to this group, the old sentence was an overclaim.
- **Bohaichuk 2019 / Yuan 2022, fixed:** "measured VO2 neurons from 0.1 pJ". The 93 fJ is a pulse delivered into the 50 Ohm scope load; the neuron energies are 1.3 pJ (CNT-VO2) and 2.9 nJ (Yuan). The text now says "about a picojoule to a few nanojoules". This also removes a clash with the professor's energy answer, which says below 0.1 pJ has been reached only in simulation.

## 4. Settled statements and our measurement
- **Fixed, 5 places:** set power of 2p2.
  - S6 used "set at 3.8 to 4.5 mW", taken over from S2. Settled row 3 says 3.8 to 4.7 mW, and S6 has been changed to 3.8 to 4.7 mW.
  - In the "Seen while writing" list, the item saying "4.7 mW lies outside the settled range" was wrong and has been deleted.
  - The ratio inside 2p2 is now "1.6 to 1.7".
  - **S2 line 31 still says 4.5**, which is the S2 owner's to fix.
- **Fixed:** cooling-branch estimate (group-leader follow-up and "no good answer" item 7).
  - Only G2a's 225(21) meV was used. Backup 24 prints 0.26(3) eV (fit 32 to 48 C), which moves the other way.
  - Both places now say: mean rise 17 to 20 K, hot-spot factor 1.75 to 2.1 depending on the fit range, still a hot spot if the set is thermal.
- **Fixed:** "cycle 2" for the early reset.
  - In the raw file (`task_2_switch_sweep_r5c5_3cyc.txt`) the early reset (drive 2.32 V, 1.063 mA, Vb 0.014 V) is the 2nd cycle of the 3-cycle file, i.e. **loop 3** overall, as backup 26 plots it.
  - S6 now says "the third loop on backup 26".
  - **Open item for the coordinator:** settled row 11 ("0.96 mA in loop 2") and slide 27 ("loop 2's 0.96 mA") count G2a's cycles. They should say loop 3, or "cycle 2 of the three-cycle file". The settled list was not edited.
- **Arithmetic fixes:**
  - (4 - 0.23)/2.17 kOhm = 1.74 mA, not 1.84;
  - 8.5 mV / 50 Ohm = 0.17 mA, not 0.16;
  - the noise answer used 3.4 %/K where the rest of the file uses 3.2 %/K;
  - "heated region of micrometre size" is now "approaches a micrometre" (sqrt(Dt) is about 0.3 um).
- **Rechecked, all correct:**
  - 6 nJ x 54 kHz = 0.32 mW;
  - 0.3 mW x 60 K/mW = 18 to 19 K;
  - 18 mA = 2.56 V / 140 Ohm;
  - 19 / 38 mV on CH1;
  - 2.5 to 2.9 nC;
  - C = I/(dV/dt) of about 0.4 pF;
  - 0.06/sqrt(180);
  - step/sqrt(12) = 14 and 5 mV;
  - 1/sqrt(2(n-1)) = 0.41;
  - -E_a/(k T^2) = -3.2 %/K;
  - 52.3 vs 54.3 kOhm, which is 1.2 K;
  - 35/18 = 1.94;
  - half-space 10 to 40 um;
  - 0.6 K from Qiu scaled;
  - (30 nm)^3 x 3e6 x 35 K = 3 fJ;
  - 1.26 V / 0.09 V = 14;
  - 223 pJ / 5 fJ = 4.5e4;
  - 2.12 kOhm;
  - 7(2) %.
- **Lab report and lab notes:**
  - Confirmed (lab notes): the Peltier ramp of 0.2 V per 15 s at twice the manual's rate, approved by the supervisor; the Peltier off during Task 2; the supervisor's advice to change to R5C5; the clipped CH2 (2.56 V); the check shot 7 min before the pulse; the 71.5 kOhm about 6 min after the cycle (W3, B5 check).
  - "You suggested a longer pulse at the bench" is confirmed by `lab_notes.tex` (Task 4: "Next options (supervisor): ... try a longer pulse, or a fresh, un-heated device"). The notes also say the VO2 part of Task 4 **was stopped on the supervisor's advice (device probably degraded)**. "No good answer" item 8 said "we had no time left" and now gives the real reason.
- **Fixed:** lab instructor, capacitance answer. "I use only points later than 35 ns after an edge" contradicted "every reading within about 150 ns of an edge is biased" (three other answers). It now says the transient is fitted together with R (G2b), and only then are points after 35 ns used.
- The shield-wire statement stays in `\unverified{}`, as does the light-bulb clause. Nothing else needed it.

## 5. The deck changed after S6 was written
`deck_spec.js` and the renders date from 11:49 and S6 from 11:47. All 29 renders were viewed, and every list item was
checked against them. The examiners' questions are left as asked; answers and list items now describe the current
slides.
- Slide 9 and backup 25 now print 5.04 +- 0.09 and 1.4 sigma. The lab instructor's first answer no longer says "'2 sigma' on the slide is the wrong label"; list item 8 is rewritten.
- Slide 13 now prints "3 of 4 loops" and "38-44 C with other calibrations". The answer that said the card "must say" this was changed, and list item 8 says it is done.
- The slide 14 title is now "approx. 4 mW switched", not "4 to 5"; list item 4 is updated.
- The backup 24 notes now give the correct lag sign. The "widens the loop" item was false and has been removed.
- The slide 17 notes now give the reason for 220 K, and that item is updated.
- Still true: "Good morning" in the notes of slide 1, the "Au/Ti" footer of backup 28, "no memory" on slide 3, and 5.6 fJ on backup 29.
- New in the list:
  - In the slide 18 render, the head "(supervisor's data)" of the fourth card overlaps its first line. This is a layout bug for the deck owner.
  - The loop-2/loop-3 mismatch.
- The "54 kHz / 40-64 kHz" item was reworded: settled row 1 endorses both numbers (bench circuit with 0.1 nF of cable, and without cable). It is not a mismatch; the speaker should say which one is meant.
- Not changed, for the deck owner: backup 22 calls 2.4 and 3.8 mW "upper estimates", while its own caption says the uncorrected values are the upper estimates. The wording is ambiguous.

## 6. Judged as an examiner would
- **Length:** the main answers have a median of about 230 words (max 280), which is about 1.5 to 2 minutes, not 40 s. The first two sentences have a median of about 75 words, about 30 s.
  - "How to use" claimed "at most six sentences, written to be said aloud". It now says that the spoken answer is the first one or two sentences and the rest is backup.
  - Openers that run long (about 100 to 130 words in the first two sentences): the shield-wire/eta answer, the group-leader oscillator answer, the noise answer, the capacitance answer and the temperature-coefficient answer. The student should cut these to their first sentence when speaking.
- **Overclaim:**
  - The LRS answer opened with "The current flows in a metallic filament" stated as fact. It now opens with "Most likely ..., an inference from the DC curve", and the imaged filament is placed in 16 um devices.
  - The Kalcheim and neuron-energy overclaims are fixed (section 3).
- **Dodging:** none found. The "I do not know" answers (2p2, 18 mA, 0.6 to 0.7 V holding level, shield wire) are honest and give the reason. The answers concede where the examiner is right (summary "if thermal", the 2p2/R5C5 title, the 2 sigma label).

## 7. Open items (not S6's to fix)
1. `_settled.md` row 11 and slide 27: say loop 3, not loop 2 (raw data).
2. `S2_question_bank.tex` l. 31: "set at 3.8 to 4.5 mW" should be 4.7 (settled row 3).
3. S2 (its energy answer, "measured VO2 neurons 0.1 pJ to 3 nJ") and D5 (l. 8 and 87) call 0.1 pJ a measured
   neuron energy. It is the 93 fJ that Bohaichuk 2019 delivered into the 50 Ohm scope load; the measured neuron
   energies are 1.3 pJ (CNT-VO2) to 2.9 nJ (Yuan). This is the same error that was fixed in S6.
4. `notes/S6.json`: its `problems[1]` said the slides' 4.7 mW lies outside a settled 3.8 to 4.5 mW range, and that the
   backup 24 notes have the wrong lag sign. Both were wrong. That entry and the summary sentence have been rewritten to
   match the corrected chapter, so do not act on any older copy.
5. Deck: the slide 18 card overlap; "Good morning" in the notes of slide 1; the "Au/Ti" footer of backup 28 (the 2026 devices are Ti/Pt); the wording of "upper estimates" on backup 22.
