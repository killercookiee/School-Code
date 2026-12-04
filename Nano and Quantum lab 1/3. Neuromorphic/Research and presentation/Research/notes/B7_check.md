# B7 independent check (25 Nov 2026)

Build: check_chapter.sh B7 -> CHAPTER OK (11 pages). Pages 1, 6, 7 looked at: no broken table or overflow.

## References
All 20 .bib entries re-fetched with doi2bib.py (19 by DOI, Bersano by arXiv 2604.21487): identical to the stored entries
(title, first author, year, journal, volume, pages). All \source{} labels match their entries. No entry removed.

## Claims checked against the source text (local PDF unless stated)
- Schmid 2024 p.1 abstract: 20 ps, <1.7 V, 15 ps incubation, few fJ; intro: earlier >=300 ps set, >>1 ns reset, >=100 fJ; abstract: MIT recovery "100's of picoseconds".
- Zhou & Ramanathan: 0.4 fJ VO2 / 2 fJ NbO2 for 10 nm cube (p.16); NbO2 rho >1e4 Ohm cm, 2-3 orders change, T_C 1070 K, 110x110 nm 1-2 ns, "more reliable" quote (p.11); sub-100 fJ (intro); endurance >1e9 VO2 and similar NbO2 (reliability section); on-time range (exponent sign lost in PDF text, read as 0.1-10 ns, not confirmed visually); SmNiO3 140 C ionic-liquid-gated (p.~13).
- Kumar 2017 NC: ~400 K PF instability, ~1000 K Mott, 1000-1100 K, 290 nm, sub-100 nm TiN plug, 2.0x2.5 um crossbars, uniform under current drive / filament under voltage drive; Fig. 1c (viewed): threshold ~0.9 V, NDR-2 at 0.7-0.9 mA.
- del Valle 2018: 340 K, MV/cm vs kV/cm, up to 700 C, "still controversial", near-field microwave image.
- Schofield 2022: 85-90 C, 70-40 C cooling, 299 particles, ~95 C films from 67 C (second-hand, as the chapter says), 80-100 C environment.
- Kalcheim 2020: V2O3 first switch ~7 uW, dT 0.3 K; 5.2 V (1.5 MV/m) at 105 K; 20 V no switch; Ga-irradiated VO2 nanowires; VO2 wire "solely Joule heating".
- Stoliar 2017: 74 K, 89 us, ~40 um, 0.1-0.3 eV gap, few kV/cm.
- Liu 2016: 545/350/180 K, 6-9 nm, 78-320 K, 345 K weak, 1.77-2 MHz at 3.83-3.95 V (1 kOhm), 1.42-1.04 MHz, 0.3 MHz/V.
- Wang 2017: 500 ns/1.5 V, relaxed within 5 us; ~11 ms for the planar in-situ TEM device; Au electrodes.
- Zhang 2020: ~38 pJ/spike, ~1e6 s at <1 us period, >1e12, lower energy with smaller parasitic capacitance (~20 pF).
- Torrejon 2017: 375 nm, 6 nm FeB, vortex, 99.6 %, +70 % to 80 % with spectrogram, 6-7 mA, 430-448 mT, 1 uW / 10 nm / hundreds MHz-tens GHz (intro, general statements).
- Bersano 2026: 40-410 kHz, 18 pJ, 8 uW, 60 nm, 6 um2, <430 C, median P_TH 12.41 uW, C_L ~50 pF.
- Posa 2023: ~30 nm, V-shaped electrode, "qualitatively described by both", purely thermal/electronic fail.
- Lab arithmetic redone: dT = 60.7-22 = 38.7 K; Rth = 39 K/0.27 mW = 1.44e5 K/W; P(100 K) = 0.69 mW (x2.6); P(750 K) = 5.2 mW. Correct. 2.79 V x 0.09 mA = 0.25 mW (LAB_CONTEXT gives 0.27 mW from the unrounded current).

## Changed
1. Kalcheim: dT ~100 K was wrongly attached to the VO2 nanowire; in the paper it is the typical heating of thermal NDR in NbO2. Removed from the takeaway and source block (explained).
2. Torrejon: "lifts the rate by 70 % to 80 %" -> +70 % (absolute) reaching up to 80 %; added bias current and the ~430 mT field the device needed.
3. "Capacitor dominates the energy per spike" is not stated by Bersano or Zhang; reworded to what they report (external, largely parasitic capacitance 50 pF / 20 pF; 18 pJ is "memristor energy"). Same in the open-debates paragraph.
4. "Close to the 0.4 fJ estimate" (few fJ vs 0.4 fJ for a 10 nm cube) -> "within about one order of magnitude".
5. Pickett circuit description (two memristors, two capacitors, Hodgkin-Huxley) wrapped in \unverified (abstract not reachable; nature.com redirected).
6. Figure caption: SmNiO3 (140 C) also lies above the 80-100 C band, not only NbO2.
7. One-sentence for the talk: "our device confirmed" -> "is consistent with ... (thermal estimate assuming 22 C)".
8. Q&A: the 0.12 us relaxation belongs to the supervisor's data set (device 2p2), not our device.
9. CREDITS.json: added the missing entry for the own plot.

## Still doubtful
- Kumar 2017 chaotic, Tuma 2016, Wang 2018 (Nature/Nat. Electron. abstract only), Pickett 2013: not read here; statements are brief.
- V2O3 IMT range 120-170 K: taken from the paper's figure axis / "~120 K onset", not a stated range.
- Zhou switching-time range (exponent sign lost in text extraction).
- Ge-doped film 95 C is second-hand (Schofield quoting a ref).
- Own thermal estimate: assumes the set is purely thermal, room temperature 22 C (not in LAB_CONTEXT), same Rth for NbO2; the lab's own R(T) check gives only 45-50 C at the set point. Treat as an order-of-magnitude illustration.
- Mixed use of 67 C (literature) and 68 C (lab manual) for the VO2 IMT.

## Doubts raised in proofreading

- IMT ~340 K (67 C) in takeaways/table vs R5C5 60.7 C vs "~330 K" in the Kumar figure caption: 340 K is the literature value for VO2 (delvalle2018challenges), 60.7 C = 334 K is our film. Caption sentence about "our VO2 loop" changed from ~330 K to ~334 K with "(60.7 C for R5C5; the 340 K of the table is the literature value for VO2)".
