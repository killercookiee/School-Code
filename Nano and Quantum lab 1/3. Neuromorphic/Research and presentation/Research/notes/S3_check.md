Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# S3 check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/S3_numbers_glossary_formulas.tex` (numbers table, formulas, glossary).
Build: `check_chapter.sh S3` -> 24 pages. The only problems it reports are the cross-chapter `\ref{ch:..}`
(undefined in a single-chapter build, expected) and a BibTeX warning (empty year in the datasheet entry
`tisbaa275rtd`). All 24 built pages were looked at as images. The longtables break cleanly with
"continued" lines. There is no overflow and no broken table. One cosmetic point: the glossary's first group
heading falls alone at the bottom of a page.

## 1. Cite keys
Every `\cite` key in the chapter exists in `bib/S3.bib`. Spot checks show each key belongs to its statement
(see section 3). There was one duplicate: `nobel2024background` and `nobel2024scientific` are the same Nobel
background document. The Hebb-rule entry now cites `nobel2024scientific`, so the built bibliography lists
the document once.

## 2. Our measurement (LAB_CONTEXT.md, Lab Report/main.tex, analysis chapters and their checks)
These values agree with LAB_CONTEXT and with the report:
- RS 2.170 kOhm, myDAQ 2 mA
- 1 of 5 devices switched (83-91 kOhm for the others)
- V_set 2.79 +- 0.09 V, falling 2.896 -> 2.673 V over the loops (report appendix table)
- V_reset 0.29 +- 0.03 V
- 0.09 mA at the set; 0.27 mW = the first loop (2.896 V x 0.094 mA)
- HRS 52 -> 31 kOhm; R_LRS 0.13-0.45 kOhm
- R(T): 54 kOhm -> 60 Ohm; 60.7 / 58.1 C; 41.8 / 19.9 kOhm; +32 %
- eta 0.98; SMD 5.17 / 5.20 / 5.04 kOhm
- 9 V / 333 ns on R5C5
- 2p2: t50 0.12 us and 1.05 us
- RS_min 4.3 kOhm

G2a values match its checker's report: 258 +- 18 uW, 60 +- 6 K/mW, 25.9 C, 44.3 C, 135 K/mW, 243 meV, 230.6 mV,
-2.4 Ohm, 201 uW, Vc > 15 V fit-free, -2.2 %/K predicted.
G3c values match its checker's report: rheobase 92 +- 4 uA, latch-up 0.67 mA, about 60 kHz.
G3a values match its checker's report: 53 kHz, 6.4 nJ, 15.65 nJ, window 3.6-3.75 to 7.0 V, Rth 83 K/mW (model fit).
G3b values match its checker's report: 60.5 kHz, 13.96 nJ.
G2b still has no checker's report. Its numbers keep the dagger and were compared only with the G2b text:
10.1 V, 3.8 mW, 78(3) ns, 35(6) ns, 223(13) pJ, 8.0 V / 2.4 mW / 304 pJ, t0 = 100(5) ns, -12(3) %, 0.983(3), and the
edge transient.

## 3. Source PDFs checked for the statements that matter most for the talk (papers.py / pymupdf text)
1. posa2023interplay: Tc 66.22 C; 7.2 C lower on cooling; ratio > 600 (30-100 C); Egap 565 meV; V_set 1.71 V;
   I_set about 40 uA, roughly constant; P_set extrapolates to about 80 C; > 0.5 MV/cm; alpha 0.9-1.07;
   10^4-10^5 cycles. All OK.
2. schmid2024picosecond: 20 ps, < 1.7 V, 15 ps < t_inc < 30 ps; about 5 fJ (4 fJ capacitive, about 1 fJ Joule);
   600 ps; 2 fF; about 60 GHz; R_HRS about 30 kOhm, 550/250 mV. All OK. The 600 ps return was probed with
   20 ps, 0.2 V pulses, not at "zero readout": **corrected**.
3. yi2018biological: 5.6 fJ = 1.8e14 spikes/J; CV 7-13 %; 98-100 % of 576; > 26.6 M cycles; 23 behaviours;
   0.4-1.3 V; ISI median 29.3 us; < 0.1 pJ and < 100 um2. All OK.
4. pollner2026vo: 167 MHz record, previous 9 MHz, RS > 4500 Ohm; reset 9.6 ns at a 0.53 V offset. All OK.
5. maher2024cmos (Table 1, Fig. 1d): 9 oscillators, 11,500 us, about 2 kHz, 180 uW; projected > 64 nodes,
   about 30,000 kHz, 13 uW; C_c about 1 %; 220 K. All OK.
6. pouget2021basic (340 K; 2.85 / 2.62 / 3.18 A; 1.5 kB) and park2013measurement (65.0 +- 0.1 C). All OK.
7. mehonic2022brain: 20 W and 7.9 MW. The arithmetic gives a factor of 4e5; the paper calls it "six orders of
   magnitude". Both are now stated.
8. sood2021universal (Cv 3.6 MJ/m3K) and rocco2022exponential (SiO2 about 1, Si about 100, Al2O3 about 25 W/mK). All OK.
9. dutta2021ising: 30 % -> 96 % with > 600 cycles; 1.3e7 solutions/s/W. All OK.
10. ambrogio2023analog: 35 M devices, 12.4 TOPS/W, WER 9.258 / 7.452 %. The 6.7 TOPS/W is the estimated full
    system: **wording corrected**. legallo202364: 16,777,216 devices, 9.76 TOPS/W, 63.1 TOPS, 92.81 / 93.67 %. OK.
11. csontos2023picosecond: C_MEM 3 fF, resolves <= 20 kOhm. king2025beyond: 5627 qubits, 12 mK. OK.
12. yuan2022calibratable: 2.9 nJ/spike is OK. 105-283 kHz is the pressure range (104.8-253.5 kHz) together with
    the light range (111.2-282.69 kHz); the temperature neuron runs at 576-656 kHz (chapter E2): **qualified**.
13. bersano2026monolithically (18 pJ, 40-410 kHz, 6 um2), zhang2020artificial (38 pJ, > 1e12),
    sourikopoulos20174 (4 fJ, 35 um2), toomey2020superconducting (about 10 aJ, ISI 50.4 ns),
    shukla2014synchronized (48.43 / 37.27 -> 22.95 kHz, 680 pF), kim2010electrical (0.525 MHz). All OK.
14. schneider2022supermind: brain about 1e-14 J per spike (= 10 fJ); SFQ soma about 1e-19 J; < 1000 W per W
    at 4.2 K. aguirre2024hardware: < 10 fJ/op; ADC up to 80-88 % of energy; 4x power per bit. sze2017efficient:
    200x for DRAM. izhikevich2004which: Izhikevich 13, HH 1200 FLOP/ms. All OK.
15. Further checks, all OK:
    - kepic2026controlled: 4 -> 13 C hysteresis (500 -> 600 C anneal)
    - cao2009strain: 1.2 K/kbar
    - kumar2017physical: about 400 K; T_MIT 1000-1100 K
    - kumar2013local: up to 45 K
    - qiu2024reconfigurable: 49.6 pJ/K / 0.206 mW/K = 0.24 us
    - wan2022compute, rao2023thousands, fehervari2024noise, clasun2025coupled (5.19-5.36 MHz, 8.2-10.0 mW),
      grimm2020stabilization, reglade2024quantum, senanian2024microwave, battistel2023real, frenkel2023bottom (26 pJ)
    - posa2021rational: ratio 44-68
    - schmid2026voltage: 1 % / 2 % (main text p. 7)

## 4. Arithmetic re-done
All of these are correct:
- 4.3 kOhm = 2.5 / 0.58
- window 3.69 / 6.99 V
- 11.2 us -> 89 kHz
- E_C = 0.5 nF x 7.70 V2 = 3.85 nJ
- Arrhenius example: ln(41.8/19.9) over 306.2 / 328.2 K -> 0.292 eV
- (60.7 - 25.9) / 0.258 = 135 K/mW
- 1/1.8e14 = 5.6 fJ
- 10 TOPS/W = 100 fJ/op
- G0 = 77.5 uS = (12.9 kOhm)^-1
- PT-1000 chord 3.8506 Ohm/C, error +0.36 K at 60 C
- the transmission error propagation, V_dev and power
- tau = cV r^2 / 3 kappa for a hemisphere
- delay-time limit
- Max-Cut / Ising mapping
- Kuramoto locking 2K > |dw|; E = K H; the gradient flow incl. SHIL
- T99

One fix: the ratio 3.85 nJ / 5 fJ is 7.7e5. The ourlab box said "about 10^6"; it now says "about 8x10^5".

## 5. What I changed (minimal edits)
- Dagger text: G2a, G3a, G3b and G3c have checker's reports now, so the dagger marks only G2b. Daggers
  were removed from the G2a and G3c rows.
- Takeaway "time ladder": 2p2 incubation 78(3) ns is now explained as measured from the pulse start, with
  35(6) ns on the flat top and the report's about 30 ns. It is marked as not yet independently checked.
- Oscillator frequency (row and period formula): now agrees with `_consistency.md` and LAB_CONTEXT: about
  55-60 kHz (single models 53-62); 45-70 kHz over the drift, with the low end model-dependent (G3c check:
  maybe no oscillation at V_set = 2.90 V; G3a check: 43-63 kHz); 100 kHz needs V0 about 5 V.
- R5C5 pulse power: 1.5 mW (with R during the pulse, G2b) and 1.6 mW (with the pre-pulse 51 kOhm, lab).
- Oscillation window in the formula paragraph: explicit arithmetic, 3.7 V (3.6 V with leakage) to 7.0 V.
- Caution box, 2p2 bullet: B4 is no longer said to use 2.9 / 4.5 mW, because B4 now quotes G2b. The E4 and A1
  entered-amplitude estimates stay in the bullet.
- Caution box, electrode metal: added the group's Ti/Pt devices (schmid2026voltage) and the
  `_consistency.md` advice that the stack and substrate of our chip are undocumented.
- Schmid 600 ps probe condition; Ambrogio "estimated" system value; Yuan frequency ranges; Mehonic
  "six orders"; duplicate Nobel key.

## 6. What stays doubtful
- All G2b numbers (2p2 incubation, energies, -12(3) % on R5C5, t0, edge transient) have no independent check.
- The 45 kHz low end of the oscillator range depends on the extrapolation. Every oscillator and neuron number
  is a model of R5C5, never measured.
- The thermal-resistance spread (60 / 83 / 135 / 130-155 K/mW) comes from definitions, as the chapter says.
  83 K/mW is a fit of a model that its checker found wrong just before the set.
- These rest on the topic chapters' checks, not on a PDF read here: STDP window (bi1998synaptic), Hopfield
  0.14 (amit1985storing), Mott insulator recovery 50-150 ns (delvalle2019subthreshold), IEA 415 / 945 TWh
  (iea2025energy), Wan "3 million RRAM", Loihi / Hala Point.
- Izhikevich: the LIF cost "5 FLOP" follows Fig. 2 (as chapter A3 does). The paper's text says "four"
  operations per 1 ms step.
- `notes/S3.json` (the author's file) still says that G2a and G3c have no check. Not edited.

# Verification of the update (independent verifier, 25 Nov 2026)

Scope: the material added or changed by the update described in `notes/S3_update.md` (Task 5 on the bench, uncertainty budgets, G1/B8/W2/W3/W4/X1/X1b/A3 groups, new formulas, new glossary rows, the G2b de-daggering, the caution-box changes). Each was compared with its source chapter as its checker or repair confirmed it (W1-W4, X1, X1b, X2, G2b checks; C1, B8, G1, A3, B2, C5 repairs), with `_settled.md` and LAB_CONTEXT.md.

## Build
`check_chapter.sh S3` -> CHAPTER OK, 37 pages. Notes: 47 cross-chapter refs (resolve in the full build) and the old empty-year warning of `tisbaa275rtd`. One overfull box, 1.6 pt, in the old PT-1000 equation (invisible). Pages 1, 4-12, 15, 19, 22, 23 and 25 viewed as images (after the final rebuild): the takeaways, the new table groups, the caution box, the charge/energy formulas and the "Uncertainty and noise" glossary group. The longtables break cleanly and nothing overflows.

## Cite keys and bib
- Every `\cite` key is in `bib/S3.bib`, with no duplicate keys (scripted check). `nobel2024background` stays unused (left over from the first check, harmless).
- All 18 copied entries are byte-identical to an entry in a topic chapter's .bib. molnar2026neural matches B6/S4/S0; X1b's copy differs only by a Unicode hyphen in the title.
- The keys fit their statements.

## Twenty-plus deep checks for the talk (source PDF or raw data)
Raw data (`neuromorph_phi`, read only):
1. All 26 pulsed files (task_4 + teacher data) carry `awg_load_ohm=50`, `awg_sample_rate_Hz=30000000`, `scope_number_of_points=760`. OK.
2. CH2 flat top for 5.0 V entered on 2p2: 5.043-5.050 V in 5 files. This supports "5.0 entered read 5.05 V" and the factor 2. OK.
3. R5C5 set points: 2.896 / 2.797 / 2.775 / 2.673 V. Mean 2.785 V, s.d. 0.091 V. P_set 0.273 / 0.262 / 0.263 / 0.231 mW, mean 0.257 mW. OK.
4. Reset points: 0.668 / 0.673 / 0.674 mA at 0.297-0.302 V and 200-202 uW. OK.
5. LRS plateau: n = 223 points with I > 1.2 mA, 230.6 +- 1.2 mV. OK.

pollner2026vo (local copy = arXiv preprint; page numbers follow the published version, as the X1b check found):
6. RS > 4500 Ohm. OK.
7. The 2V0 sentence: it refers to the step the AWG puts into the 50 Ohm line of the Fig. 2c in-line scheme. OK; see change 5.
8. About 50 periods "to avoid sample degradation". OK.
9. Readout offsets 0.31/0.53/0.59/0.64 V give 4.4/9.6/28.8/>>100 ns ("stuck in the ON state"). OK.
10. 6.8 ns after one pulse, 16.6 ns after ten. OK.
11. Fig. 2a parameters 22 k / 28 k / 180 Ohm / 5 V / 2.4 / 0.45 V. OK.
12. Record: 167 MHz. The previous record is "9 MHz" in the preprint and "9-11 MHz" in the published version (X1b check). The published wording is used.
13. The scope current: the paper says the matched scope measures "the current signal transmitted through the oscillator circuit". "I_dev + I_C" is W1's reading of the figure; now labelled as such.

schmid2024picosecond:
14. Contested item: p. 8 states "experimentally observed values of 15 ps < t_inc < 30 ps", and p. 4 and the abstract say "down to 15 ps". Both are in the paper, so the S3 text is right.
15. Fig. 3d viewed as an image: about 27 ps at about 1.0 V, falling to 15 ps at about 1.7 V. The onset marker is at V_In = 1 V. About 5 fJ at t_inc (Fig. 3e). OK.

schmid2026voltage:
16. HRS relative change of Delta I/I = 3.24 (R change 0.37), LRS 25. Relative noise about 1e-4 in the HRS, band 100 Hz-50 kHz. OK.
17. V_set (V_reset) spread 1 % (2 %) in the main text and 0.7 % (1.6 %) in the ESI. The readout at 2 us lets the active volume follow the readout level, which is what "DC-like" paraphrases. OK.

Other sources:
18. torok2026memristor: C = 611 nF, R = 15 kOhm, 467 / 481 Hz (+3 %), 100-800 Hz, "~640 uW (estimated for 16 channels)". OK; "estimated" added.
19. molnar2026neural: "decreased from 99 % to 98 %" when the VO2 stage is added. C = 4.4 nF, RL = 50 k, Rs,V = 1 k. OK.
20. sengupta2010action: 2.36e8 Na+ and 8e7 ATP. lezmy2021optimising: about 400,000 ions per vesicle and release probability about 0.25. The A3 arithmetic (3.8 pJ, 8 pJ, 13 fJ, 3 fJ) was redone. OK.

## Arithmetic redone (cheap items from the repairs, which have no independent check)
- C1 output file: 58.2 kHz, s.d. 3.9; dlnT/dlnVset 3.32; V_inf 3.024 V.
- W1 window: 3.71-7.05 V EMF -> 1.85-3.5 V entered.
- 15 nJ x 54 kHz = 0.81 mW.
- 3.1 + 1.3 = 4.4 nJ.
- A3: 8 x 1.3-4 = 10-32 pJ; 13 x 0.25 = 3 fJ.
- B8, G1 and X2 values agree with their chapters and with `_settled.md`.

## Changes made (minimal)
1. Takeaway "Task 5 on the bench": "spikes every 18.6 us, a consolidated 58 kHz" mixed a period that includes the assumed 0.1 nF cable (54 kHz) with the cable-free 58 kHz. The two are now separated. "3 nJ per spike" is now "3.1 nJ dissipated in the device (bench model with the shunt)" (settled #16: say which energy).
2. ourlab "Five numbers": "about 60 kHz" -> "about 58 kHz (45-70 kHz, model)" (settled #1: no single number without a range). 3.85 nJ is labelled "in the capacitor".
3. Row "Energy per cycle" and the energy-per-cycle formula paragraph: supply energy "14-16 nJ" -> "about 14-15 nJ" (settled #16). The paragraph now also cites G3b.
4. Row "Pollner simulation": "close to R5C5" -> "similar to R5C5 except the LRS voltage" (X1b check). "Reproduces within reading precision" -> "consistent ... within about 20 %". This is labelled as X1b's recomputation and inference, not a statement of the paper, which states 2V0 only for its in-line circuit. The period paragraph is changed the same way. Pollner will be in the room.
5. Row "Torok": "640 uW" is marked as estimated. The claim that the published R, C, V_in "do not close" with Fig. 3d is now explicitly X1b's inference, because the paper does not say which device was used. It is not a finding to put to the authors.
6. Row "V_set against gap": "our 2.79 V and the four devices that did not switch fit this spread" overclaimed. Our 2.79 V lies in the 20-40 nm band (the manual gives about 30 nm). For the four non-switching devices the plot would imply larger gaps, which nobody measured (inference).
7. Row "Record VO2 oscillator" (cites pollner2026vo and mian2015self): it now says "previous 9 MHz in Mian et al.'s title; 9-11 MHz in Pollner's published text". The bib title of mian2015self reads "Self-oscillation up to 9 MHz", so 9-11 is no longer attributed to Mian.
8. Row "Literature" (W2): Kumar 2013's 0-22 um is an imaged hot region, wider than the 8 um electrodes (W2 checker's caveat). It is no longer called a bare filament width.
9. Caution box "Lag sign": B1 and G1 no longer state the opposite (both now say that a lagging sensor narrows the loop). The bullet now says that earlier versions did and were corrected.
10. Formula "Charge per spike": the "I_dev + I_C" of the in-line circuit is now marked as W1's reading of Pollner's Fig. 2c.

No `\unverified{}` was needed. Every changed statement is either confirmed above or now worded as the inference it is.

## S5
`notes/S5_check.md` now exists, so the update note's reason for not using S5 is out of date. No S5 material was added. The values that S3 already quotes from quantum sources agree with the S5 checker's PDF checks: D-Wave 5627 qubits, 12 mK; Kerr cat 6 GHz, 6.7 MHz, n about 2.6; cat qubit > 10 s / > 490 ns; reservoir > 97 %; 1 us decoding; < 1000 W per W.

## Still doubtful (do not rely on)
- Every Task-5 number is a model of R5C5, never measured, and the spike height is uncertain by 2x. The C1, B8, G1 and A3 repairs have no independent check; only their arithmetic and the PDF items above were checked here.
- The loop-2 reset (0.96 mA, 0.25 V) was not re-derived here, because the simple threshold detector was confused by noise. It rests on the W2 checker.
- X2's own lag paragraph ("if the whole measured hysteresis were lag") reads as if lag widens the loop. Settled #13 says the opposite. S3 follows the settled sign, and X2 itself was not edited.
- `notes/S3.json` was not edited.
