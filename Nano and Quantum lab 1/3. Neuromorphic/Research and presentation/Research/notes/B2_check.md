Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# B2 check (independent)

## Build
check_chapter.sh B2 built before and after the edits (see final state at the end of this file).

## References (12 of 12 re-fetched with doi2bib.py)
All 12 entries (posa2021rational, posa2023interplay, muraoka2002metal, aetukuri2013control, cao2009strain, park2013measurement, jeong2013suppression, lopez2002size, krammer2017elevated, shao2018recent, kepic2026controlled, chu2022fabrication) are identical to the Crossref record in title, first author, year, journal, volume and pages. No entry replaced. \source{} labels match (authors, year, journal).

## Claims checked against the source
- Park 2013: Tc = 65.0 +- 0.1 C triple point (abstract, p.1); c_R 5.700, c_M1 5.755 A (p.2, SI S4); films/bulk hide behaviour by non-uniform strain, O vacancies, hydrogen (p.1).
- Muraoka 2002: 341 K crystal, 300 K on (001), 369 K on (110) (abstract via OpenAlex; PDF not open).
- Cao 2009: 341 K strain-free (p.3-4); dTc/dsigma ~1.2 K/kbar (p.3, Eq. 1, cited there from ref. 14, i.e. a quoted value); ~1.9 % compressive strain coexistence (p.5, 7); hydrostatic much weaker (p.3). 1.2 K/kbar = 12 K/GPa correct.
- Aetukuri 2013: 285 to 345 K continuous (abstract); TMIT = average of cooling and warming (Fig. 1 caption).
- Shao 2018: 18.4 / 24 / 25-26 C per at.% W (p.11).
- Krammer 2017: ~95 C, hysteresis and contrast decrease (abstract via Crossref/OpenAlex).
- Jeong 2013: metallic below 5 K, vacancies not electrostatic (abstract via Europe PMC).
- Chu 2022: 8 C lower at 200 vs 450 Pa, V3+:V4+ 0.86 to 0.98, 400 C 1 h, 30-60 nm V (full text, PMC9100224).
- Posa 2021: 104 +- 4 nm V; 3.0-3.5 h at 400 C; Tc 56/43 C, four films 55-57 / 43-45, contrast 44-68; "10 C lower than other air-oxidised films"; hysteresis 10-13 C typical; 49 +- 7 C; bulk 68 +- 6 C; 99.5 % V; Pt1000 on wafer surface; grains 100-200 nm (pp.1-5).
- Posa 2023: Tc 66.22 C, 7.2 C lower on cooling, ratio > 600, 565 meV, Vset 1.71 V, Iset ~40 uA, 0.1 mbar 4.5 h, Ti/Au, 30 nm nominal gap, VO2 30-50 nm on 180 +- 10 nm V2O5, "few VO2 grains", shift after cycling (pp.2-4, 7-8).
- Lopez 2002: 1-10 K usual, up to 50 K; 62 nm radius: 345 / 305 K (pp.1, 4).
- Kepic 2026: 4 C at 500 C, 10/13 C at 550/600 C, 50 C at 700/750 C, nanocylinders 48-56 C, V2O3 reduction, vacancies at grain boundaries (pp.4-5, 10-11).
- Arithmetic redone: 8.5, 5.6, 8.6 C offsets; 5.5 / 0.9 C against Posa 2023; centre 62.6 to 59.4; 12 K/GPa gives 0.47-0.72 GPa; 8.6/24 = 0.36 at.%; PT-1000 1096.0 ohm = 24.9 C, 0.26 C/ohm, -33 ohm; P_max = 10.4 uW, 8.9 uW at 1 kOhm crossing, R_th 133 and 84 K/mW, dT 0.8-1.2 K; lag 0.16 tau and 0.02 tau, 400 s; 32 % resistance rise (54.3 to 71.5). Lab values 60.7/58.1/2.7, 63.6 C agree with LAB_CONTEXT and the lab report. Own ramp rates re-fitted from task_3_r5c5_RT.txt: heating 5.2-6.0 C/min, cooling 2.1-4.7 C/min depending on window (chapter's 6.0 / 3.5 is inside this spread).

## Changed
1. Posa 2021: the 7 C/min is the temperature gradient of the ellipsometry run, not of the R(T) runs (the R(T) rate is not stated). Corrected in the source block and in Estimate 3 (no longer used to say our ramp is "not unusual"); notes/B2.json likewise.
2. Posa 2023: the ~200 nm polycrystalline grains are those of the bottom V2O5 layer, not the VO2 layer. Fixed in the source block and in cause 2 of the ourlab list (100-200 nm now cited to Posa 2021 for their oxidised films).
3. Synthesis (3): "the group's EELS found the top layer not exactly VO2" was unsupported (paper: top layer "rather shows the presence of VO2"). Reworded.
4. Chu 2022: added that the same low-pressure step on 0.5 % W:V raised Tc by 10 C (vacancy effect not universal).
5. Kepic: noted the paper says 30 nm in the text and 50 nm in the Fig. 1b caption.
6. Table row for Lopez: marked 72/32 C as the one-particle model values, widths up to 50 K seen.

## Doubtful
- Muraoka 2002 and Krammer 2017, Jeong 2013 checked from abstracts only (not open as PDF).
- Own figure b has a truncated label "Krammer 2017, Ge-doped film, about" (value is ~95 C, plotted correctly); not regenerated.
- Cooling ramp rate (3.5 C/min) depends on the fit window; the lag estimate scales linearly, so its numbers are order-of-magnitude.
- R_th of the gap (84-133 K/mW) rests on assuming the DC set is thermal; the chapter says so.
- Cause ranking in the ourlab box is a judgement, not a measurement.

## Verification of the repair (independent verifier, 25 Nov 2026)

Scope: the passages listed in `B2_repair.md` (takeaways 1, 2, 6, 7; Wei 2009 and Pouget 2021 source blocks; Cao 2009 wording; Synthesis (1) and (4); table rows; Fig. B2:fig:iv and caption; Open debates; ourlab "What the numbers say", "Ask the supervisor first", Estimate 1; ranked cause 6; Q1, Q2 and the new chip-identity question).

### Confirmed
- **Wei 2009** (`wei2009new`, arXiv 0904.0596, p. 3): Eq. (3) is beta(T_b - T_c) = (pi^2/3) H^2/L^2. The intercept is T_c = 65.7 +- 0.2 C for one nanobeam with H = 180 +- 5 nm, and the paper says the method is "independent of hysteresis". On p. 1 it quotes 68 C for bulk, and it reports supercooling of more than 50 C. Cobden is an author of both Wei 2009 and Park 2013, so "two methods, one group" is correct. 0.7 / sqrt(0.1^2 + 0.2^2) = 3.1.
- **Pouget 2021** (p. 2 abstract: T_MI = 340 K; p. 18: triple point "at 338 K (approx. T_MI) for unstrained VO2" from Park, contradicted in part by a micro-Raman study): all correct.
- **Shao 2018** p. 11: "approximately 340 K". **Cao 2009** p. 3 (introduction): "in the strain-free state ... T_C0 = 341 K". This is the accepted value, as the repair now says.
- **DOIs** checked with doi2bib.py: 10.1038/nnano.2009.141 and 10.5802/crphys.74 match the bib entries.
- **Arithmetic**: midpoint (60.7 + 58.1)/2 = 59.4; 65.0 - 59.4 = 5.6; 65.7 - 59.4 = 6.3; 67.9 - 59.4 = 8.5; 34.5/40.1 = 0.86; 34.5/43.1 = 0.80; (60.7 - 24.9)/0.27 = 133 K/mW; 0.198 x 133 = 26 K. All correct.
- **Task 2 data**, recomputed from `task_2_measurement/task_2_switch_sweep_*.txt` (I0 = -0.33 uA, slope for V_drive <= 1 V, or <= 0.5 V for R5C5):

  | device | R (kOhm) | V_bias at 4 V (V) | I (uA) | P (mW) |
  |---|---|---|---|---|
  | R1C1 | 82.8 | 3.891 | 50.8 | 0.198 |
  | R1C2 | 86.7 | 3.899 | 47.1 | 0.184 |
  | R1C3 | 87.2 | 3.899 | 46.9 | 0.183 |
  | R3C2 | 91.2 | 3.905 | 44.2 | 0.173 |
  | R5C5 | 52.3 | | | |

  R5C5's first-loop set is at V_bias = 2.896 V and 94.5 uA, so P = 0.274 mW. Its LRS lies at 0.229-0.302 V and 0.67-1.74 mA. All of the repair's numbers match. The small steps at 1.88 V (current up, 41 -> 57 uA) and 2.42 V (current down, 105 -> 65 uA) are in the raw data. The figure is a faithful plot of the files.
- The "Ask the supervisor first" item, the conditional wording and the sensor-offset caveat all agree with LAB_CONTEXT, which says the stack of chip VO2_Sp_150804_chip4 "is not documented in the manual".

### Corrected (minimal edits)
1. **Electrode stack overgeneralised.** The chapter said "the published nanogap devices used Ti/Au" (ourlab (c) and the chip-identity question). This is wrong: Schmid et al. 2026 (ACS AMI 18, 64202; doi 10.1021/acsami.6c11498, PDF read) used the same group's oxidised-V nanogaps (40 nm VO2 on 180 nm V2O5) with **10 nm Ti / 50 nm Pt** contacts, which matches the Pt/Ti of our briefing. The _gaps.json entry had named this source, but the repair left it out. Changes: I added `schmid2026voltage` to B2.bib through doi2bib.py, and in the Posa 2023 trust line, ourlab (c) and the chip question the text now reads "Ti/Au [posa2023] or, more recently, Ti/Pt [schmid2026]". Ourlab (c) also notes that Pt/Ti alone does not identify the film generation.
2. **The Synthesis (4) and takeaway 7 power argument was overstated by omission.** The figure "67-76 % of R5C5's set power" suggests the four devices came close to switching. Their own curves show otherwise: at 4 V their resistance fell by only 3-7 % (R1C1 82.8 -> 76.6 kOhm; R3C2 91.2 -> 88.4 kOhm), while R5C5's fell by 41 % (52.3 -> 30.7 kOhm) at a similar power. Chapter G2a (k = -dlnR/dP = 0.22-0.45 against 1.77 per mW) gets the same result and concludes that they heated by only 1.2-2.8 K and would need 1.3-2.7 mW, or that a series contact resistance dominates. I added this to Synthesis (4) and to takeaway 7. The 26 K figure is now called a loose upper bound. Without this, B2 and G2a would have appeared to contradict each other. G2a's analysis decides the point, because it uses the devices' own data.
3. **Pouget nuance.** Pouget writes 338 K "approx. T_MI", so he treats the 2 K difference as negligible, not as a dispute. I added one sentence. The "open disagreement" framing stays, since it is about 1-3 K, but the student should know that the review does not see a conflict.
4. **Fig. B2:fig:iv caption.** The first loop resets at 0.30 V, not 0.29 V (0.29 is the four-loop mean). It now reads "0.30 V in this loop".
5. **Build.** doi2bib.py wrote the new entry with decomposed Unicode accents (U+0301) and an unescaped "&" in the journal name. I normalised B2.bib to NFC (no content change) and escaped the "&" (B6.bib does the same). **Tool bug:** `check_chapter.sh` printed "CHAPTER OK" even though pdflatex had stopped with a fatal error and produced no PDF ("pages:" was empty). A stale test.bbl also hid the error on the next run. I deleted `_build/B2/test.bbl`, rebuilt, and confirmed the PDF exists (13 pages, 0 errors), then looked at pages 1, 3, 8 and 9.

### Still doubtful (not changed)
- The chapter is now 13 pages, above the 10-page ceiling for core topics.
- Estimate 2's 71 K/mW (gap at about 44 C) was not part of the repair and was edited by someone else. It sits between G2a's slope of 60 +- 6 K/mW and B8's 140 K/mW. The values do not contradict each other, because each uses a different definition, but the student should name which one they quote.
- "A 14-20 % under-reading ... is not implausible" is a judgement without a source. It is acceptable as a stated open cause.
- Wei 2009 is not independent of Park 2013 (same group). The repair says so correctly. No third-lab zero-stress value has been found.
