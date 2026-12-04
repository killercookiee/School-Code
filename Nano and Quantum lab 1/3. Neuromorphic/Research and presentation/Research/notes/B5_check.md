# B5 independent check (25 Nov 2026)

Build: check_chapter.sh B5 prints CHAPTER OK (11 pages); PDF pages looked at, no broken tables or margins.

## References (all 17 bib entries re-fetched with doi2bib.py / --arxiv)
Title, first author, year, journal, volume, pages identical for every entry (Mani, Chang, Crunteanu, Posa 2023, Posa 2021, Cheng, Yi, Maher cmos, Bidoul, Radu, Schmid 2026, Zhou, Park, Kepic, Schmid 2024, arXiv 2403.02822, arXiv 1601.06246). All \source labels match their entries. kepic2026controlled is in the bib but not cited (harmless).

## Claims checked against the source (page/place)
- Posa 2021 (local PDF): 3.0-3.5 h window at 400 C; metallic below, insulating above 400 C (Sec. 3.1, Fig. 1b); ratio 44-68; 55-57/43-45 C; Tc 49+-7 (abstract); V 104+-4 nm; thickness factor 2.06+-0.18 vs 2.18; E_a 128-177 kJ/mol; grains "can exceed 100-200 nm".
- Posa 2023: 180+-10 nm V2O5, 30-50 nm VO2, 4.5 h, 0.1 mbar, Ti/Au 10/50, Tc 66.22, loop 7.2 C, ratio >600, Vset 1.71 V with 380 ohm, 1e4-1e5 cycles, all devices switched, Fig. 6 (50-cycle averages), Tc shift after cycling (Fig. 2e), Iset ~40 uA constant, Zener fit. All correct.
- Schmid 2026: 40/180 nm, Ti/Pt 10/50, ~40 nm gap, Vset ~1.2 V, 380 ohm, 1 %/2 % variation, 3 % frequency shift, 2-4 % noise (Discussion; Methods). Correct.
- Maher 2024 (arXiv): 420 C, 2.4 nm RMS, 1.5 orders, 3.5 % over 250 cycles (cmos paper p.2: 100x50x60 nm, <3.5 %), Pósa 2021 cited as "magnetron sputtering" (ref 22). The "<7 %" is in Sec. on Fig. 7, but the same section also says "up to 10 %" device to device (see changes).
- Yi 2018: Methods and Introduction: 576 devices, 98-100 %, CV 7-13 %, 0.4-1.3 V, >26.6 million cycles, forming produced voids. Correct.
- Bidoul 2024: text and Figs. 3, 4 (looked at the page images): 32+-8 / 210+-77 nm, 0.934 V, 2 mV, 0.21 %, 2.042/2.195 V, 1.75/1.91 %, 18-fold and 8-fold, 0.001 %/cycle, 2400 nm 1.10 % / 0.09 %, small-grain range 0.09-0.55 %. Correct.
- Cheng 2021: 150 nm, RF sputtering at ~615 C (Methods), 5020+-30 ohm, 150 loops, ~100 nm domains, four variants, prediction for devices as small as crystallites. Correct.
- Mani 2007: 350 nm on sapphire, 50-400 um; R increases in each device; "factor of two" only for the device of Fig. 3b. Chapter wording narrowed.
- Park 2013: c_R 5.700, c_M1 5.755 A, "domain structure, hysteresis, and cracking". Correct.
- Chang 2019: bare film "totally invalid after 15 days", VH-1 ~20 days (sharp loss after 30), full HfO2 >100 days. Correct.
- Pergament 2016: electroforming for non-pure samples, V_th ~ (T-Tt)^1/2 ("provided T not much lower than Tt"). Correct.
- Crunteanu 2010 (full text via IOP pdf): PLD 200 nm on sapphire, Au gaps 5-50 um, ~16 million (16.25 M) voltage cycles, <20 % variation "mainly because of MW source instability", colour change and exfoliation, >260 M current cycles, test interrupted for technical reasons; 10 um device. Correct (detail added).
- Zhou 2019 and Radu 2015: abstracts via Crossref/Europe PMC: 23 ns, >1e9, ratio 143, low sample-to-sample variance; Radu >1e10, ~100 ns, gaps down to 100 nm, quote verbatim. Correct (only abstracts read).
- Schmid 2024: R_HRS about 30 kohm. Correct.

## Lab link (LAB_CONTEXT and lab report main.tex, raw data timestamps)
- 4 silent devices 83-91 kohm, R drop at 3.9 V 3.1-7.6 % (report table), I at 4 V 44-50 uA -> 0.20 mW: correct.
- Set power 2.896x0.094 = 0.272 mW; later 2.673x0.086 = 0.230 mW (-15 %); sqrt(0.27 mW x 85 kohm) = 4.8 V; Vset fall 7.9 % (2.6 %/loop); CV 0.09/2.79 = 3.2 %; ln(41.8/19.9)/22 K = 0.034 /K; ln(52/31)/0.034 = 15 K; 56 K/mW; 3-8 % -> 0.9-2.5 K: arithmetic redone, correct (5-13 K/mW is 4.5-12 with 0.2 mW; immaterial).
- Arrhenius ratio with E_a 128/177 kJ/mol between 337 and 673 K: 1.3e-10 and 2.0e-14 (checked); 6 min above 50 C and T_max 63.6 C confirmed in the R(T) file; 61/59 ohm, 71.5 kohm after run at 13:41, R5C5 read 51 kohm at 14:54 (file times: 72 min): correct.
- Note: 51 kohm was read at 0.5-0.8 V by the pulsed method, the 54.3 kohm at 0.3 V DC; a few per cent difference is expected from HRS nonlinearity, so "rise gone" holds, but not to better than about 5 %.

## Changes made
1. Wadsley/Magneli assignment was reversed (the chapter, following Posa 2021): V_nO_{2n-1} (Magneli) lie between V2O3 and VO2, V_nO_{2n+1} (Wadsley; V3O7, V6O13) between VO2 and V2O5 (Maher 2024 text and the formulas). Fixed, with a note that Posa 2021 uses the opposite names.
2. "Each device probes one grain" (takeaway, ourlab, talk sentence) softened to "a few grains": uncited inference; Posa 2023 says "only a few VO2 grains".
3. Maher 2024: "seven oscillators ran at the same frequency" -> similar, about 5 kHz; "<7 %" now flagged with the "up to 10 %" statement of the same paper (box, table, Q&A).
4. Mani 2007: "second hysteresis twice as wide" belongs to the device of Fig. 3b, not every device.
5. Crunteanu: added 10 um device and the authors' attribution of the 20 % scatter to the microwave source.
6. Typesetting: "E_a = 128 - -177" in the Arrhenius sentence fixed.
7. Figures: own_endurance_vset.png had no CREDITS.json entry; added. All four figures exist, are legible and match their captions (Posa Fig. 1 panels a-f, Bidoul Fig. 3, Mani Fig. 3 a,b, own plot values match the sources). notes/B5.json adjusted accordingly.

## Still doubtful
- Zhou 2019 and Radu 2015: only abstracts read.
- Posa 2023 itself finds that P_set extrapolates to about 80 C, not T_IMT, and that a purely Joule model contradicts the low-bias R(V): Eq. (1.1) is the idealised thermal limit, not established for our devices.
- The conditioning vs damage reading of falling Vset (four points), the needle-contact vs relaxation explanation of +32 %, and "1 of 5 devices = damage or contamination" are hypotheses, as the chapter says.
- Arrhenius estimate uses E_a of V metal oxidation (extrapolation, flagged).
- Cycle-to-cycle numbers of Schmid 2026 (1 %/2 %) come from a series in its ESI that was not read.

## Doubts raised in proofreading

- ourlab (1), "at most about 0.20 mW at 4 V": 4^2/83 kOhm = 0.19 mW; at 3.9 V on a resistance 3-8 % lower (~76 kOhm) about 0.20 mW; sqrt(0.27 mW x 85 kOhm) = 4.79 V. Not an error, left.
- CV 3.2 % vs -8 % (figure) vs -2.6 % per loop: different measures (CV = 0.09/2.79 of the four V_set; total fall 2.90 -> 2.67 V = 8 %; that fall per loop step). In the Likely-questions answer, which sits next to device-to-device figures, added "cycle-to-cycle CV" and "8 % in total, about -2.6 % per loop".
- 30-50 nm VO2 on 180 nm V2O5 vs Schmid 2026 40 nm; Maher "10 nm HfO2 interlayer on thin SiO2 (<= 10 nm)": consistent (_consistency rows 51, 53); Maher p. 26 states "thin SiO2 (<=10 nm)-HfO2 (10 nm)-VO2 stack". Not an error, left.
