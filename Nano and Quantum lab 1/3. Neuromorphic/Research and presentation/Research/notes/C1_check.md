# C1 check (independent checker, 25 Nov 2026)

## Build
check_chapter.sh C1: CHAPTER OK (12 pages with bibliography). No LaTeX problems found; pages viewed, no overfull boxes, table and figures intact.

## References (13 entries)
All 13 DOIs / arXiv 2403.02822 re-fetched with doi2bib.py; title, authors, year, journal, volume, pages identical to the entries. \source labels agree with the entries (Bohaichuk 2023 was read as arXiv:2012.07943 under the title "Size scaling, dynamics, and electro-thermal bifurcation..."; the published title is "Intrinsic and Extrinsic Factors ..."). Pearson and Maffezzoni abstracts confirmed through OpenAlex, Mian through Crossref.

## Claims checked against the source (local PDF text, page/place)
1. Pollner: RS > 4500 Ohm, 406 kHz (Fig. 1c), 167 MHz record (Fig. 1d), 75-100 MHz routine, 9 MHz previous record, 30-60 nm gap, 50 nm VO2 on Al2O3, Ti/Au (Fig. 1e, Methods): OK.
2. Pollner reset times 9.6 / 36.4 / 54.4 ns, 28.8 ns and >>100 ns, 4.4 ns, 6.8 -> 16.6 ns, 103 MHz with 1.2 ns rise and 3.4 ns fall, ~50 periods (Methods), 15 ps set / 600 ps relaxation, 2V0 reflection, 68 / ~57 bounces, 32 ps for 6.5 mm, 1.5 mm on-chip resistor needs 1 pF (Fig. 4e, SI S4): OK.
3. Carapezzi: 41.7 kHz at 5 nF, 51.3 kHz formula, 221.4 kHz at 500 pF, 642 kHz formula at 400 pF, Cth/(Ah)=0.223 us, 1.28 us period, 80 nm / 250 nm / 8.3e5 K/W / 0.06 W/cmK / 3 J/cm3K (Sect. 2-3, Tables D2, D3): OK. WRONG as stated: "oscillation stops at 400 pF" is true only for VDD=2 V, Rext=15 kOhm; Fig. 6 / p. 10 show 294 kHz at 400 pF (10 V, 80 kOhm) and 283 kHz at 320 pF (30 V, 240 kOhm); none at <=300 pF. Corrected in takeaway, source block, figure caption, notes.
4. Kim 2010: 0.525 MHz, 5.7 V / 0.7 mA, 13.8 V incl. 10 V offset, 25 us, RE=8 kOhm, CD 105.0/100.1/95.6 pF, 99.18 kHz/V, 87.89 kHz/kOhm, 3.76 kHz/pF, ~100 nm, sapphire, sol-gel, 10x10 and 5x5 um (p. 2-6): OK.
5. Driscoll 2012: 10x10 um bridge, Rext, no intentional C, 12 V bias + pulse to 22 V, 40 GS/s, kappa=-8.3e-3, tens of us substrate, 100 us pulse: OK. (Source says sapphire 330 um in Fig. 1 caption and 500 um in text; chapter uses 330.)
6. Mian 2015: 9 MHz, TiN point contact, recovery-time limit, thicker = slower (Crossref abstract): OK.
7. Shukla 2014: 17.7 nm, Pt/Au, 48.43 / 37.27 kHz with 38 / 47 kOhm, locked 22.95 kHz at 680 pF, 1.15 nF injection, 2.5e9 cycles, 1 MHz, M1/rutile XRD: OK.
8. Maher 2024 arXiv: 7 devices, 5 kHz, 40 kOhm, 10 nF, 5 V, 3.5 % over 250 cycles, <=10 % transition voltage spread (source also says "<7 %" elsewhere), 1.5 orders on/off, 100x100 to 300x300x60 nm3, <5 % wanted: OK.
9. Maher 2024 Nat. Commun.: 80x80x60 nm3, 50 kOhm, 11.27 nF, 5 V, <3.5 %, nine oscillators, 11,500 us, ~2 kHz, 180 uW (Table 1), projected ~30 MHz / 13 uW / ~1 us: numbers OK, but the projection comes from other papers (refs 46, 49) and the Fig. 1d trace was at 220 K. Added both.
10. Bohaichuk 2019: 0.3 kHz / 100 pJ / 0.68 ms VO2-only, ~0.5 MHz / 1.3 pJ CNT, 300 nm to 8 um, 14 ns, ~93 fJ, 11 MHz, ~15 ns floor: OK, but the 93 fJ is the energy delivered to the 50 Ohm scope, not total dissipation. Takeaway and table qualified.
11. Bohaichuk 2023: ~1000x, 0.65 MHz, sub-100 nm: OK. WRONG: nanogap device ran at ~0.6 kHz; the ~0.4 kHz / 70 ns / 0.44 ms values belong to the 3.5x2.7 um device without CNT. Fixed.
12. Schmid 2024: 20 ps, <1.7 V, 15 ps incubation, femtojoule, thermal MIT in 100s of ps (abstract): OK.
13. Pollner stray capacitance: the paper takes ~2 fF from a similarly prepared device (ref. 31), it is not measured on these devices; fixed wording. Pink curve (0.25 m cable) plateaus near 7 MHz in Fig. 2a, not at 9 MHz (9 MHz is the dashed record line); fixed text and caption. Table: RS=22 kOhm belongs to the Fig. 4 series (the 167 MHz trace has no RS stated in the text; SI simulation uses 30.77 kOhm); footnoted.
14. Pearson & Anson: the quoted words were not verbatim (abstract: "a neon tube and condenser parallel [are] connected [in] series with high resistance source of current"); the quotation marks were removed and the sentence paraphrased.
15. Physics wording: "energy per spike scales with C and voltage swing, and so does the frequency" (frequency scales as 1/C): fixed. "five to ten times" current ratio recomputed as 5-14 (9.3 mA vs 0.67-1.7 mA).

## Lab link and arithmetic (recomputed)
RS > 2.5 V / 0.578 mA = 4.3 kOhm; ideal T = 10 us * ln(3.71/1.21) = 11.2 us, 89 kHz; RHRS=30.3 kOhm: Vth 3.01 V, RS||RHRS 7.52 kOhm, tch 19.0 us; RHRS=52 kOhm: 14.2 us; tdis 0.80 us; f = 51-67 kHz; stored energy 3.85 nJ; peak current 9.3 mA (6.2-21 mA); onset V0 = 3.71 V and stuck-LRS limit V0 = 0.29 + 6.7 = 7.0 V; C = 0.12/18.7 nF = 6.4 pF and 1.05/18.7 = 56 pF. All agree with simulations/C1_oscillator_output.txt and LAB_CONTEXT.md (Vset 2.79, Vreset 0.29, Iset 0.09 mA, Ireset 0.67 mA, RS 2.17 kOhm, t50 0.12-1.05 us, Vset drift 2.90 -> 2.67 V).

## Figures
pollner_fig1, pollner_fig2a, carapezzi_fig2, C1_map_f_vs_C, C1_model_waveform: files exist, legible, show what the captions say; the three published figures have credit lines (CC BY 4.0) and CREDITS.json entries; the two own plots carry \owncredit.

## Still doubtful
- The 1 nF design frequency of 50-90 kHz is a quasi-static model; no thermal dynamics, and the stuck-LRS edge near 7 V is not modelled well.
- The "ceiling 1-10 MHz for our devices" estimate rests on equating the charging time with a relaxation time measured by another method (t50, supervisor's data); order of magnitude only.
- Pearson & Anson, Maffezzoni, Mian: abstracts only, no full text read.
- Maher arXiv preprint (not peer-reviewed version); internal spread statements (<7 % vs up to 10 %).
- "Thermal vs electronic trigger" is genuinely open; do not state it as settled.

## Verification of the repair (independent verifier, 25 Nov 2026)
Scope: the consolidated-estimate repair of C1_repair.md (subsection C1:sec:consolidated, Table C1:tab:consolidated, Fig. C1:fig:consolidated, the bench-circuit paragraph, takeaway 2, Table C1:tab:osc row, ourlab box, two new QAs, notes/C1.json). No new citations were added, so no doi2bib check was needed; every new number was checked against the other chapters' source lines, the lab report, the manual or my own calculation from the raw files.

### Confirmed
- Arithmetic recomputed with my own two-state script: RHRS 31/40/52 kOhm -> 51.6/60.7/66.8 kHz; tdis 0.80 us; bench (50 Ohm source + 50 Ohm shunt) 60.28 kHz (-0.7 %), tdis 0.87 us; + 100 pF -> 54.8 kHz (-9.7 %); Vset 2.67/2.90 V -> 69.4/52.7 kHz; drift +-4.1 %; mean of the seven = 58.2 kHz, SD 3.9 kHz (6.7 %); Vth = 3.02 V (31 k), 3.20 V (40 k); window 2.79 + 0.09 x 10.05 = 3.69 V and 0.29 + 0.67 x 10.10 = 7.06 V; LRS current at 4 / 8 V EMF 0.37 / 0.76 mA; CH1 4.5 mV, 0.28-0.78 V (ohmic), 0.91 V (clamp), decay 0.18-0.50 us. All agree with simulations/C1_consolidated_output.txt.
- Other chapters' values at their source lines: C2 51.6 kHz (to 83 with infinite HRS; l. 354-362), C4 60.7/61 kHz (l. 147-149), E1 62 kHz (50-69 / 52-68; takeaway, Fig. caption), G3b 60.5 kHz, 52-67, dlnT/dlnVset = 3.3 (l. 11, 95-100), G3c 59.7 kHz, 45.1/70.4 kHz over drift, 105.2 kHz at 5 V (simulations/G3c/g3c_1_lif.out l. 14-15), G3c checker's "no oscillation at Vset 2.90 V with linear leak" (G3c_check.md l. 31), G3a 53 / 27 kHz, 43-63 over drift, thermal rule B2-T needs >= 4.5 V with tuned Rth (l. 21-31, 179-239).
- Manual topology (p. 24, Fig. III.5.1, rendered and looked at): AWG 50 Ohm output, RS, C to ground, device, 50 Ohm to ground with OSC HighZ across it; burst = pre-pulse (p. 25). Matches the text and Chapter W1.
- Amplitude convention: all 26 pulsed files (Task 4 and supervisor's) carry awg_load_ohm=50; the report (main.tex l. 280) states that entered amplitudes refer to 50 Ohm; Task 4 entered 4.5 V gave ~9 V across R5C5 (report Table, l. 322). Factor 2 agrees with W1.
- Report: "This estimate neglects the current through the device in the HRS, which makes the period longer" (main.tex l. 499); window table 3.7-7.0 V for 10 kOhm (l. 482).
- weak_claims item: t50 = 0.12 us is now attributed to device 2p2 in the table caption, "Outside the range", ourlab and QA; R5C5's relaxation is stated as unmeasured.
- Figure C1_consolidated.png: values and bars match the table; legible; own credit present.

### Corrected (minimal edits)
1. Build: check_chapter.sh failed on undefined \ref{ch:C2,C4,E1,G3a,G3b,G3c,W1}. Replaced by plain chapter IDs ("Chapter~W1", table rows named by ID, caption says so), the convention of the other core chapters. Now CHAPTER OK, 15 pages; pages 9-11 viewed (table, bench paragraph, figure intact; only 1 pt overfull in the table).
2. CH2 reading: "entered 0.400 V read 0.3995 V" is not reproduced. My plateau mean of task4_same_pad.txt is 0.394 V (0.397 V in task_4_opposite_pad_pulse.txt; W1 says 0.398). Changed to "about 0.395 V" in the bench bullet, the ourlab box and C1.json. Conclusion (factor 2) unchanged. "every data file" -> "every pulsed data file" (the DC files have no such field).
3. Latch at entered 4 V (8 V EMF) was stated unconditionally. From the raw Task-2 files the reset currents are 0.668, 0.673, 0.96 (at 0.248 V), 0.674 mA: one loop resets at 0.96 mA, for which the upper edge is ~10 V and 8 V still oscillates (W1: ~190 kHz). Made conditional in takeaway 2, the bench bullet, the ourlab "practical check", the report QA and C1.json.
4. "1.5 times too high" was attached to "order of 100 kHz"; 1.5 = 89/58, while 100/58 = 1.7. Takeaway 2 and the QA now tie 1.5 to the report's 89 kHz and give 1.7 for the round 100 kHz. Note for the reader: C2 says "about twice too high" (100/51.6) and G3a "1.7" (89/53, with cable); these differ in the reference numbers, not in the physics. C2 and G3a not edited.
5. QA "seven independent models" -> "seven estimates (not independent: one measured loop and mostly the same two-state formula; the spread measures the choice of HRS model, not a statistical error)".
6. "The choice of leak model moves the centre by less ... about +-10 %": 51.6-66.8 kHz is +-13 %, nearly as much as the Vset drift (+-14 %). Reworded.
7. Added one clause: the manual (p. 25) says to set the pre-pulse amplitude "to V0"; with the program's 50 Ohm setting a literal reading doubles the EMF.

### Still doubtful
- The 45 kHz lower end (Vset = 2.90 V) depends on the leak extrapolation and may be "no oscillation" (as the table footnote says); the consolidated range 45-70 kHz is G3c's range, the union of all models is 43-70 kHz.
- The SD of 3.9 kHz is model spread over largely shared inputs, not an uncertainty from independent evidence.
- CH1 spike heights rest on an LRS at 5-18 mA that was never measured (myDAQ limit 2 mA).
- The slow-cooling (27 kHz) and thermal-runaway (>= 4.5 V) scenarios cannot be excluded for R5C5; only device 2p2's relaxation was measured.
- Whether 8 V EMF latches or oscillates depends on which loop's hold current applies (0.67 vs 0.96 mA).
