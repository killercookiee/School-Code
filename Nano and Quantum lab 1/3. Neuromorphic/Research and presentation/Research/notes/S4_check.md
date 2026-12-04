Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# S4 check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/S4_reading_plan.tex` (reading plan and annotated reading list, synthesis).
Final build: `check_chapter.sh S4` -> 15 pages. The only problems are undefined cross-chapter references (`ch:*` and
other chapters' figure labels), as the brief expects. Every referenced label exists in its chapter: I grepped all 60
`\ref` targets. There is one overfull box, in the bibliography: the Koomey URL of the unchanged copied bib entry. I looked
at the pages as images (pp. 1, 6, 7, 12): the longtable breaks cleanly over pp. 6-8, and no box or table is broken.

## 1. Citations
- All 29 cited keys are in `bib/S4.bib`.
- Every entry is byte-identical, after whitespace normalisation, to the entry in a topic chapter's .bib (B6, C2, D2,
  R5, B3, ...).
- Journal, volume, pages and DOI of all 25 ranked sources match the reading-list text.
- Every PDF named exists, and its page count matches the text (11, 11, 40, 32, 10, 11, 22, 27, 9, 13, 8, 9, 29, 25, 6, 6, 51, 23, 20, 23, 12, 12, 52, 7).
- `brown2020language` has no local PDF. It is used only for the 175-billion correction, which the R5 checker confirmed.

## 2. Statements checked in the source PDFs (pymupdf text search)
| # | Statement | Source, place | Verdict |
|---|---|---|---|
| 1 | P_set extrapolates to zero near 80 C, not at Tc = 66.22 C | posa2023interplay p.4 | OK |
| 2 | V_set = 1.71 V; I_set roughly constant at about 40 uA; 7.2 C hysteresis | posa2023interplay pp.3-4 | OK |
| 3 | Neither the pure thermal nor the pure electronic model works; R falls already at low bias | posa2023interplay p.1, p.4, p.6 | OK |
| 4 | Ti/Au electrodes on Si/SiO2 (50 nm Au, 10 nm Ti) | posa2023interplay p.2, p.7 | OK |
| 5 | 20 ps pulses at < 1.7 V, 15 ps incubation, about 5 fJ (1-5 fJ), HRS back within 600 ps, 256 GSa/s | schmid2024picosecond pp.1, 3, 6, 7, 9 | OK. Figure numbers (1, 2, 3, 5) match the local PDF. |
| 6 | Schmid 2024 stack: sapphire substrate, Au(60)/Ti(5) | schmid2024picosecond Fig. 1a p.2; Methods p.8 | Partly. The Methods say 10 nm Ti / 50 nm Au. **Added** that the paper contradicts itself. |
| 7 | Schmid 2026: 10 nm Ti / 50 nm Pt, 40 nm VO2 on 180 nm V2O5; noise rises by an order of magnitude | schmid2026voltage p.1, p.7 | OK |
| 8 | Films at 49 +- 7 C; bulk 68 +- 6 C | posa2021rational p.1 | OK |
| 9 | 406 kHz and 167 MHz; reset 9.6 ns at a 0.53 V offset, 28.8 ns at 0.59 V | pollner2026vo p.2, p.7-8 | OK. At 0.64 V the paper says ">> 100 ns", not "no reset within the record": **reworded**. |
| 10 | Up to nine oscillators, about 2 kHz, 180 uW per oscillator, within 25 cycles (23 in the text) | maher2024cmos p.1, p.7, p.9 (Table 1) | OK. **Added** that the single-oscillator data were taken at 220 K (Fig. 1d caption). |
| 11 | ADCs take up to 70-90 % of area and 80-88 % of energy | aguirre2024hardware p.15 | OK |
| 12 | 23 behaviours; two VO2 devices plus 4 or 5 passive R, C; < 0.1 pJ is from SPICE | yi2018biological pp.5, 9 | OK. The "about 20 us spike width" is C2's reading of the figures (Fig. 2 axis 0-100 us). It is now attributed to C2. |
| 13 | Transmission method resolves R <~ 20 kOhm | csontos2023picosecond p.4 | OK |
| 14 | Joule-heating rise of only about 0.3 K in the defect-rich V2O3 wire; the VO2 wire switches thermally | kalcheim2020non pp.3-4 | OK |
| 15 | 65.0 +- 0.1 C (Park); 340 K (Pouget) | park2013measurement p.1; pouget2021basic p.2 | OK |
| 16 | Incubation t = tau ln[P/(P - Pth)] in Eqs. S14-S16; microseconds for micrometre devices | sood2021universal SI p.20 (t_inc about 20 us at 5 V) | OK |
| 17 | Filament widens with current | kumar2013local p.3 | OK |
| 18 | Uniform current with a current source, a filament with a voltage source (NbO2) | kumar2017physical p.2 | OK |
| 19 | Quantum Ising machines show "no unqualified quantum speed-up" | mohseni2022ising key points p.1 | The source says superior performance only "for particular crafted problem instances". **Reworded to the source.** |
| 20 | Device spread below 7-10 % | maher2024highly p.28 (< 7 %), p.30 (up to 10 %) | OK |
| 21 | Random monoclinic domains after each cycle | cheng2021inherent p.2-3 | OK |
| 22 | Illuminance, temperature and pressure encoded into spikes | yuan2022calibratable p.1 | OK |
| 23 | Ta2O5 spike detector, autonomous reset, two-memristor time-series prediction | molnar2026neural p.1-2 | OK |
| 24 | Neuron-model classification (oscillatory, LIF, HH) | liu2023artificial p.1-2 | OK |
| 25 | Digital versus analog quantum neural networks | markovic2020quantum p.1 | OK |
| 26 | Huang Table 1 up to 718 TOPS/W; 21 memristive macros | huang2024memristor p.9; D2 l. 81 | OK |

## 3. Our measurement (LAB_CONTEXT.md, Lab Report/main.tex, lab manual)
- Values that agree: V_set 2.79 V, 0.27 mW (report l.203), T_IMT 60.7 / 58.1 C, 2.7 C, 51 -> 67 kOhm around the pulse
  (report Table l.322), 9 V / 333 ns, 2p2 22 kOhm / 30 ns / <= 10 ns, t50 0.12 / 1.05 us, the report's "order of
  100 kHz" (l.499), and the report's "R5C5 did not change" (l.358).
- **Wrong: "the manual names Pt/Ti".** This appeared three times (takeaway, list entry 9, QA 2). I searched the
  manual's text: it names no electrode metal (p.11 gives only the ~30 nm active region and the 150 um pads). Pt/Ti comes
  only from LAB_CONTEXT. Its 60/5 nm are the Au/Ti numbers of Schmid 2024's Fig. 1a (_consistency.md section 6).
  Corrected. QA 2 asserted "oxidised V on V2O5" for our chip; it now says the chip's stack is undocumented and should be
  asked about.
- **Wrong: "The report says 45-50 C"** for the HRS at the set. The report gives no such value; the figure came from an
  earlier LAB_CONTEXT open point 3. Corrected, and G3a's 38-43 C added.
- **Wrong: "pulse power 1.6 mW in the report".** The report gives 9 V and 51 kOhm but no mW value (its only mW figures
  are 0.27 and 0.20). Now attributed to LAB_CONTEXT, G2a and G3a, with the arithmetic shown for both values:
  81/51 = 1.6 mW and 81/54.5 = 1.5 mW (G2b, and the G1 repair: 9.0 V, 0.164 mA).
- **Inexact: "Our offset is 5 to 9 C".** The heating value is 4.3 K below 65.0 C, which falls outside "5 to 9".
  The text now gives each pair: 6.2 / 7.3 / 4.3 / 5.5 K. The report's "about 9 C" is the loop centre, (60.7 + 58.1)/2 = 59.4 C,
  compared with 68 C.
- **Wrong: Yuan list entry, "the temperature sensitivity we measured (V_set falls with temperature)".** V_set(T) was
  never measured for R5C5, so the entry was rewritten. The trend is Posa 2023's (p.4).

## 4. Re-analysis and simulation chapters, against their checkers' reports
- **G2a** (checked): 60 +- 6 K/mW, 44 C, 16 K, 0.243(6) eV (28-42 C), tau > 12 us and the 67 kOhm caveat all match the
  chapter and its check. The G2a checker writes "state it as a hypothesis only". The 1-hour bullet and ourlab sentence 4
  gave "the DC heat path is slower than the pulse" as fact. **Both are now hedged**: hypothesis, changed contact equally
  good, G2b unchecked.
- **G2b** (no checker's report yet; there is no G2b_check.md): 62.1(15) kOhm, 12(3) %, 78(3) / 35(6) ns, 10.1 V,
  3.8 mW and > 5 us all match G2b.json and the text. The "unchecked" caveat is kept everywhere.
- **G3a** (checked): 83 / 184 K/mW and 53 kHz (43-63 kHz) match the check. **Wrong attribution**: S4 said G3a reports
  "no change at all" during the R5C5 pulse. G3a bounds the fall at < ~10 % (2 sigma) against the report's pre-pulse level.
  Corrected; G2b's different baseline is noted.
- **G3b** (checked): 61 kHz (60.7 analytic) is OK.
- **G3c** (checked): S4 quotes no number from G3c. OK.
- **C1 repair**: C1 now gives a consolidated 58 kHz (45-70 kHz, 7 leakage models). Added to the differ box. The ourlab
  sentence and the QA now say "55 to 60 kHz" instead of "near 55 kHz" (LAB_CONTEXT: 55-60).
- **D2 repair**: Huang 2024 was read in full from the NSF PAR copy (papers/huang2024memristor.pdf, 14 pp.). Four
  places said "closed, abstract only", "24 of 25" or "no PDF". **Updated**: the takeaway, the table row, list entry 5 (look at Table 1 and Fig. 4;
  private study only; 20 min) and QA 3. The total reading time is now 9.5 h; the times add up to 570 min.
- New 2p2 bullet in the differ box. B4 gives 2.9 / 4.5 mW, using the report's 22 kOhm. G2b gives 3.8 mW:
  10.1^2/26.9 kOhm = 3.80 mW.

## 5. Arithmetic
- 2Z0/(2Z0 + R) at 51 kOhm = 100/51100 = 1.96e-3: OK.
- 6200 words / 120 wpm = 52 min and 13400 / 120 = 112 min: consistent. I counted the takeaway boxes again with my own
  script (commands stripped): about 13,000 words in 41 chapters, i.e. about 1.8 h. The chapter said "two to two and a
  half hours", **now "about two hours"**. My count of the whole file is 182,000 words, so the text now says
  "180,000 to 200,000". The built chapters run to 10-17 pages (C5: 17), not 10-15: **corrected**.
- My count for the 1-hour boxes is 5,744 words against the 6,200 stated. Both are within the uncertainty of the counting
  method, so I left the number.
- The ratio of hot-spot to mean R_th was "more than twice". It is **now "about twice (1.9-2.6)"**, as in B8 and G2a
  (135/60 = 2.25; G2a's hot-spot factor is about 1.9).
- 9^2/51 = 1.59 mW; 1.71 V x 40 uA = 68 uW (Posa's set power, now given next to the 0.27 mW); 59.4 C as computed above.

## 6. Other edits
- Ourlab sentence 1 and QA 2: the comparison of 0.27 mW against "40 uA" was unit-inconsistent. Both now give 68 uW.
  They also note that the group's own V_set spreads over about 1.7-3.5 V at 20-40 nm gaps (X1). I checked this on the
  rendered Posa p. H, Fig. 6a: the shaded 20-40 nm band holds points from about 1.7 V (red/orange) to about 3.5 V (blue).
  It is cited to posa2023interplay as "read from Fig. 6a".
- Maher: the 1-hour sentence now says "single-oscillator data at 220 K" with the citation. It adds that C5 finds no
  network result documented at room temperature, which is C5's inference, not the paper's. List entry 7 says the same.
  Source: Fig. 1d caption.
- Huang's 2.2 TOPS/W lower end confirmed in Table 1 (p. 9, RRAM 40 nm 2 Mb 8b/8b/8b row).
- The one-line table now says that W3 (R(T) hysteresis) and X1 (digest of the group's papers) were added later and are
  not in the time budgets.
- `notes/S4.json`: the summary and problems now cover Huang and the Pt/Ti origin.

## What stays doubtful
- Everything taken from G2b is unchecked (12 % fall, 3.8 mW, > 5 us, 78 ns).
- Why R5C5 did not set under 9 V (a slow heat path, a changed contact or series element, or less voltage at the gap) is
  open. G1 bounds the voltage at the device to 5.1-10.1 V.
- The stack of chip VO2_Sp_150804_chip4 (metal, film, substrate) is undocumented. Ask the supervisor.
- The reading times rest on word counts at 120 wpm. They are estimates, and the counting method moves them by about 10 %.
- The full build includes further chapters (X1b, X2, W1, W4, S1) that are not yet in `sections/`. S4 does not mention
  them.
- "About 20 us" for Yi's spike width is a figure reading (C2), not a number in the text.
- The single-oscillator data of Maher's paper were taken at 220 K. The temperature of the network runs is C5's
  inference from data-file headers.

## Verification of the update (independent verifier, 25 Nov 2026, ~11:00-11:30)

Scope: everything S4_update.md lists as added or changed (takeaways, rule 2, the 1/3/5-hour plans, the ourlab box,
the caution box, the one-line table, the 27-entry reading list, the figures list, the new Q). Final build:
`check_chapter.sh S4` -> CHAPTER OK, 16 pages; the only notes are the 53 `\ref{ch:..}` (no other `\ref` targets).
Pages 1, 5, 7 and 8 viewed as images after the build (takeaways, ourlab + caution box, longtable with the changed S1/S5
rows, start of the reading list): no broken tables or boxes.

### Two false premises of the update
- S1_check.md existed from 10:49 and S5_check.md from 10:54; the update saved S4 at 10:57 and still said "S1 has no
  checker's report" (takeaway 5, rule 2, 1h item 2, table preamble, S1 row) and "S5 not used, no check" (takeaway 5,
  table preamble, S5 row). **Corrected** in all places. S5 is now named once as optional in the 5-hour plan, outside the
  budgets (budgets not rebuilt).
- "Examiner-in-chief": LAB_CONTEXT says only that Pollner supervised the measurement and is the person most likely to
  ask about Task 5. The title "examiner-in-chief" is not documented. **Replaced** by "the supervisor of our measurement"
  (takeaway 2, list header, Pollner, Schmid 2024 and Torok entries).

### Corrected (minimal edits)
1. Caution box, thermal time constant: said "B8 and the lab context estimate about 0.1 us". LAB_CONTEXT (09:40 addendum)
   and _settled.md #5 say the thermal time of R5C5 was NOT measured and that 0.12 us is device 2p2's; repaired B8 says
   "order of 0.1 to 1 us but not determined" (0.03-7 us). Rewritten accordingly, with G2a's > 12 us added.
2. Caution box, Vset drift: "X1 calls the 8 % fall systematic" - X1 no longer says that (no "systematic" in X1); it says
   most of the fall is a device/temperature change and itself quotes p = 0.08. Rewritten; spread "1 to 2 %" -> "about 1 %"
   (Vset; _settled #15, X1: 1 % main text, 0.7 % ESI).
3. Ourlab 1: 0.27 mW compared with "40 uA" (unit mismatch the earlier checker had fixed, reintroduced) -> "40 uA, i.e.
   about 68 uW" (1.71 V x 40 uA).
4. Ourlab 3: "the trigger is local" -> "a local hot spot or field assisted, and one device cannot decide" (_settled #9,
   G2a, and S4's own 1-hour item 7).
5. 1h X1 item: the film recipe read as our chip's, and "Pset -> 0 near 80 C" as the reason for the combined model.
   Now: the group's films (ours not documented); the combined model is needed to fit R(V); the 80 C crossing is read by
   the authors as either T-dependent thermal parameters or a field term (X1 checker correction 5; posa2023interplay p.4).
6. Posa 2021 list entry: "the direct answer to why not 68 C" -> "a likely answer if our film was made this way (not
   documented for our chip; ask)" (LAB_CONTEXT "The samples", _settled #17).
7. 1h W2 item: the widening filament is an inference (W2 takeaway, W2 check) - marked as such, Kumar 2013 kept as the
   imaging evidence in larger devices.
8. 1h W3 item: "a contact change is not excluded" contradicted W3 (the change scales with the film resistance, so the
   film path, not an added contact) and _settled #14. Rewritten.
9. 3h afterwards, Maher: "its oscillators were run at 220 K" -> single oscillator and headline Max-cut runs (C5 and its
   repair verification: other runs not logged).
10. Pollner and Torok entries: "exactly the circuit / exactly the oscillator of Task 5" -> "circuit / oscillator type"
    (W1: the manual's topology differs from Pollner's conventional and in-line circuits).
11. QA 1 (old text, one clause): "Neither value is measured directly" contradicted _settled #7; now "the first is
    measured (device as its own thermometer); the second is a definition".
12. notes/S4.json: summary and problems updated (S1/S5 checked, thermal time, Vset drift, wording changes).

### Confirmed against the chapters as their checkers (and repair verifiers) confirmed them
X1b (406 kHz, 167 MHz, RS > 4.5 kOhm, 4.4/9.6/28.8/>>100 ns at 0.31/0.53/0.59/0.64 V, 75 MHz collapse limit, 103 MHz
Fig. 6, Fig. 4e on-chip resistor, 35 % of > 50 devices, > 2e13 cycles, Molnar RL 50 kOhm / 4.4 nF / 98 % over 100
streams, Molnar preprint 9 Ta2O5 channels / 1 ms -> 1 us / 1000x / no VO2, Torok 15 kOhm / 611 nF / 26-60 nm -> 100-800 Hz,
Pollner co-author of Torok); W1 (50 ohm shunt on CH1, entering 2.0 V, 18.6 us / 54 kHz, 59 kHz without cable, 110 ns
FWHM, stuck in LRS at 4 V entered if I_hold = 0.67 mA, Q gives Vset - Vreset); X1 (49 +- 7 C, 1.7-3.5 V for 20-40 nm,
noise x~4 before set and ~25 before reset, Pt/Ti only in Schmid 2026); X2 (5.17(3) vs 5.04(9) kOhm, 1.4 sigma, 60.4(21) C,
DMM as largest term, p = 0.08, 30-40 / 50-60 ns); G2b (12(3) %, 62.1 kOhm, 1.5 vs 3.8 mW, 78(3) / 35(6) ns, checker's 12-20 %,
"energy alone is not the criterion", heat and field fit equally); G2a (60(6) K/mW, 44.3(8) C, 16 K, 0.243(6) eV);
W2 (230.6(12) mV above 1.2 mA, Schmid 2024 Fig. 1e 0.2-0.3 V); W3 (2.7 vs 7.2 K, heating branch, 28-30 s lag, 1.41-1.53);
C1 repair (58 kHz, 45-70 kHz; verified); C5 repair (220 K reason; verified); B8 repair subsection title and content
(verified); B4 repair "follows G2b" (verified); G1 repair 9.05(9) V vs G2b 9.01 V (verified); G3a 53 kHz, 83/184 K/mW;
G3b 61 kHz. Section names cited (S2 "fifteen questions", "Our device and its switching mechanism", "Things that did not
work"; C1 "Consolidated estimate for the Task-5 design") exist.

### Source PDFs and raw data (the talk's top items)
Checked in the local PDFs (pymupdf text): pollner2026vo RS > 4500 Ohm (p.2), 406 kHz and 167 MHz (Fig. 1), offsets
0.31-0.64 V and reset 4.4 / 9.6 ns (pp.7-8), > 75 MHz points (p.6); molnar2026neural RL 50 kOhm, C 4.4 nF (p.7), 98 % over
100 independent input streams (p.8); torok2026memristor C 611 nF, R 15 kOhm (pp.3, 5), 26-60 nm, 100-800 Hz (p.5);
molnar2026high three orders of magnitude, 1 ms pulses, 9 channels (pp.3-6); schmid2024picosecond 20 ps, < 1.7 V, 15 ps
(p.1), 600 ps (pp.7-8); schmid2026voltage 3.24 and ~25 (p.2); posa2021rational 49 +- 7 C vs 68 +- 6 C (p.1);
posa2023interplay Tc 66.22 C, Vset 1.71 V (p.3), ~80 C (p.4); maher2024cmos 220 K Fig. 1d (p.2), 25 cycles (p.1);
csontos2023picosecond R <~ 20 kOhm (p.4); kumar2013local filament grows with current (p.3).
Pollner's device statistics (35 %, > 50 devices, > 2e13 cycles) are not in the local arXiv preprint; the X1b checker
confirmed them in the published open-access version (p.9). Left unwrapped.
Raw data (read only): task_2 R5C5 files give Vset = 2.896 / 2.797 / 2.775 / 2.673 V, first-loop 0.094 mA and 0.273 mW;
task_3 gives the heating 1 kOhm crossing at 60.73 C. (My naive first-crossing on cooling gives 57.8 C against 58.1 C in
LAB_CONTEXT / 58.06 C by X2's checker; the difference is the crossing method on noisy data, and S4 quotes only 60.7 C.)

### Citations and files
All 28 cited keys are in bib/S4.bib, each byte-identical (whitespace-normalised) to a topic-chapter entry (script).
torok2026memristor and molnar2026high match X1b.bib. Three uncited entries remain (harmless). All 27 listed PDFs plus
yi2018biologicalSI and maher2024cmos_si exist; page counts match the text (22, 11, 11, 27, 9, 12, 14, 9, 13, 40, 32, 14, 10,
11, 8, 9, 29, 25, 6, 6, 51, 23, 20, 23, 12, 52, 7). Word counts re-done with my own script: 54 chapters, ~290,000 words,
~19,400 in takeaways, ~4,000 in the ten 1-hour boxes, ~2,250-2,650 in the S2 top-15 section: consistent with the stated
estimates within the counting method.

### Still doubtful
- The thermal time of R5C5 (B8 vs G2b/G2a) stays unresolved; S4 now says so without attributing 0.1 us to LAB_CONTEXT.
- All own-model numbers (W1 trace, oscillator frequencies) are models; S4 labels them so.
- Other chapters (B8 l.244 "voltage most likely did not reach the gap"; S2 takeaway on G2b) still carry pre-repair
  wording; not S4's files.
