# E2 independent check (25 Nov 2026)

## Build
check_chapter.sh E2 built without LaTeX errors before and after the edits; final result CHAPTER OK (11 pages incl. bibliography). Table 1.1 output column set ragged-right (cosmetic: stretched spacing).

## References
All 13 .bib entries re-fetched with doi2bib.py (11 DOIs, 2 arXiv ids): title, first author, year, journal, volume, pages identical in every case. No entry replaced. \source{} labels (authors, year, journal) match their entries. Notes: Zeffer 2024 is a 2-page poster (Crossref lists pp. 265-266, the PDF is numbered 257-258); Gallego is "2022 (online 2020)", correct.

## Claims checked against the local PDF (place in source)
- Yuan 2022: 104.8 -> 253.5 kHz for 0-0.98 N (2000 pF, 5 V; main text p.6); 111.2 -> 282.69 kHz, 0-1275 lux (p.6, Fig. 4e); 2.8 kHz/degC, 0.13 kHz/lux, 47.67 kHz/kPa (p.6); SNR 33.66/31.90/29.92 dB (p.6); ~2.9 nJ per spike, called high because of low R and high Vth (p.5); 576.13 -> 656.02 kHz for 283-291 K at R_L 4 kOhm, 5 V (p.8; 80/576/8 K = 1.7 %/K ok); 20 nm film, 400 nm channel, Vth +-1.35 V, Vhold +-0.85 V; C2C 0.5-0.73 %, D2D 5.12-7.16 %; <200 ns on, <75 ns off (p.2-3); 90.33 % MNIST by simulation (p.2); 8 gestures with 5 curvature neurons measured (p.9); Fig. 4h read: 104 -> 298 kHz over 30-100 degC = 2.8 kHz/K.
- Toeroek 2026: 50 nm VO2 on sapphire, Ti 5 nm/Au 50 nm, 30-60 nm gaps, no forming, R_LRS <~1 kOhm, R_HRS ~30 kOhm (Sect. 2.2); C = 611 nF, R = 15 kOhm; 16 cantilevers 200-700 Hz, Q>200 (Sect. 3.1); 26-60 nm -> 100-800 Hz linear at 637 Hz, 82-92 dB SPL (Sect. 3.2, Fig. 7d seen); 467 vs 481 Hz, 26 vs 37 degC, 3 % (Fig. 8 seen); 2.2 mH inductor; 0.14-1.4 uW, ~40 uW amplifier, ~640 uW for 16 channels vs 10-100 mW (Sect. 3.3, Table 1). 14/467/11 K = 0.27 %/K ok.
- Pósa 2023: Vset falls linearly with base temperature, Iset ~40 uA, Tc = 66.22 degC, P_set extrapolates to zero near 80 degC (text p.4-5); Fig. 2b seen: ~1.7 V at 30 degC, ~0.65 V at 62 degC (33 mV/K, 1.9 %/K).
- Yang 2024: 2.6 MHz, eight sync modes, ~20 us lock, "rock" 45 kHz, EDP 3.07 pJs "reduced by 1000x compared to classic CMOS" (cited design), 340 K transition.
- Yuan 2023: 95.83 % arrhythmia, 99.79 % seizure accuracy, delta encoder, 20 nm on c-Al2O3.
- Zhang 2020: ~2 uA threshold current, ~8 nm NbO2 channel, 75 kOhm, >2 V start, stops at 5.9-6.2 V because the device holds its on-state, ~1e6 s at <1 us period -> >1e12 cycles, piezo sensor without power supply, cockroach leg.
- Yoon 2018: 2.5 x 2.5 um, Pt/SiOx:Ag/Ag/Pt, injury pulses 2 and 3 V, 1 ms; threshold down, current up.
- Zeffer 2024: 70 % (20 bins), 40 % (16 bins, 200-700 Hz), version 2 in training, published 88 %, 256 LIF neurons per layer.
- Bos 2024: 95 %, idle 216-217 uW, active 468-514, dynamic 251-298 uW, 2.4-7.3 uJ/inf, headline 291 uW / 6.6 uJ; authors at SynSense; Table II "power measured on physical devices".
- Zhou/Chai: 75 billion by 2025, 125 billion by 2030. Gallego: 140 dB vs 60 dB, microsecond resolution (arXiv abstract, fetched). Banbury: DS-CNN 52.5 KB, 90 % top-1, Speech Commands v2.

## Arithmetic of the ourlab box, redone (and the script run)
R_th = 37.7 K / 0.27 mW = 1.4e5 K/W ok; -2.79/37.7 = -74 mV/K, -2.79/52 = -54 mV/K (= -1.9 %/K) ok; V_inf = 3.02-3.35 V ok; tau_H 8 us, t_H 15.7 us, tau_L 0.29 us, t_L 0.79 us, f = 60.7 kHz, range 51.6-66.8 kHz ok; E = 3.85 nJ ok; alpha_R = ln(41.8/19.9)/22 = 3.37 %/K ok; A 6.3-8.6, B -1.55, A+B 4.7-7.0 %/K, 5 V: 102 kHz, 2.8 %/K ok; drift 0.23 V/(54..74 mV/K) = 3.1-4.3 K ok. All lab inputs (2.79, 0.29, 52/31 kOhm, 60.7/58.1 degC, 2.90 -> 2.67 V, 32 %) agree with LAB_CONTEXT.md.

## Changed
1. Cut-off temperature of the model: "stops below 15-18 degC" was wrong for the combined (A+B) model; the script gives about 15.5 degC (T*=60.7) and 11.5 degC (T*=75) -> now "roughly 12-16 degC".
2. Yuan 2023 seizure result: 99.79 % is accuracy; the paper's sensitivity is 90.32 % on a test set with only 31 seizure clips. Now stated.
3. Bos 2024 "keyword spotting": the benchmark detects the single keyword "aloha" (3:1 non-target ratio), not a many-word task; wording fixed in takeaways, source block, synthesis, Q&A so the 95 % / 291 uW is not compared with a 12/35-word task like MLPerf Tiny.
4. "Our device must behave the same way" -> "should behave similarly" (overselling).
5. CREDITS.json: added the missing entry for the own plot E2_osc_tempco.png.
6. Table column ragged-right.

## Remaining doubts (do not rely on these)
- "Thermistor" and "photoresistor" in the Yuan 2022 sensor rows: the paper only says "temperature sensor" / "light sensor" whose resistance falls with T / light (the figure shows a probe and a photo-sensor); NTC thermistor is an inference. The temperature row measures the external sensor on a hot plate, not the VO2.
- Torok 2026 "pulsed-laser deposition following the recipe of co-authors at NRL": the paper cites its Ref. [28] (Kim et al.) for the recipe; the NRL link is inferred from the affiliations. Whether ~40 uW is per channel is the chapter's reading (16 x 40 = 640 uW fits).
- Yang 2024 energy-delay product and "1000x below CMOS" is a comparison with a cited design, not measured in the same work. Bos 2024 power numbers are vendor-measured.
- Kim 2018 (Science) is not open: only the abstract-level description plus Zhang's account of the cockroach leg.
- The ourlab estimate is a model: assumed T0 = 23 degC, linear Vset rule from Pósa (their devices have Iset 40 uA, ours ~90 uA), fixed R_L = 0.3 kOhm, R_H = 40 kOhm effective. Read as order of magnitude. The 80 degC extrapolation in Pósa is for P_set, applied here to V_set because I_set is constant.
- Yuan 2022 "R_S" in the pressure/light rows is the paper's R_L (sensor replaces the load resistor in series with VO2 and C).
