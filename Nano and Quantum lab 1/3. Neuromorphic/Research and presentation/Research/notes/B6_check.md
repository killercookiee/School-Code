# B6 check (independent)

Build: check_chapter.sh B6 -> CHAPTER OK (10 pages, before and after edits).

## References
All 16 .bib entries re-fetched with doi2bib.py (15 DOIs + arXiv 2608.04856): title, first author, year, journal, volume, pages identical. No entry replaced. Quirk: molnar2026neural lists "Volk, Janos" twice (as Crossref returns it). \source labels match the entries.

## Claims checked against the local PDFs (full text)
- posa2023interplay: Vset 1.71 V, 10^4-10^5 cycles (p.3); Iset ~40 uA constant, Vset linear (p.4); Tc 66.22 C, 7.2 C hysteresis, Egap 565 meV, ratio >600 (p.3); P_set extrapolates to ~80 C (p.4); alpha 0.9-1.07, Zener (p.5); >0.5 MV/cm; gap 15-75 nm; Rs 380 ohm; V 100 nm -> 220 nm, V2O5 180+-10 nm, VO2 30-50 nm; Ti/Au; 30.4-66 C.
- posa2021rational: 3.0-3.5 h at 400 C, contrast 44-68, 49+-7 C vs 68+-6 C (abstract). Note: in the same paper the sample's own R(T) gives 56 C heating / 43 C cooling; the paper names non-stoichiometry, substrate stress, small grains as possible causes.
- schmid2024picosecond: 20 ps, <1.7 V, 15 ps incubation, few fJ (1-5 fJ), 2 fF, 600 ps HRS recovery with 20 ps 0.2 V probe, >=300 ps set / >>1 ns reset at >=100 fJ before; 40 nm VO2 / 180 nm V2O5; substrate is Al2O3 (table corrected).
- pollner2026vo: 167 MHz, previous 9 MHz, TaOx 250 MHz with transistor, 406 kHz, RS>4500 ohm, Rs 380 ohm switches, 5.4/9.6 ns, 3.7/2.8 ns set, 36.4/54.4 ns reset, offsets 0.31/0.53/0.59/0.64 V, 4.4/28.8/>>100 ns, 103 MHz with 1.2 ns/3.4 ns, set <2 kohm / reset >10 kohm definition, 0.25 m cable, 50 nm epitaxial VO2 on Al2O3, gap 30-60 nm; Fig. 1 and Fig. 5 images viewed.
- schmid2026voltage: Vset ~1.2 V, 380 ohm, Ti 10/Pt 50 nm, 40 nm gap, order-of-magnitude noise rise, T-independent relative noise, 5x5x40 nm cells, lower bound on threshold variance.
- csontos2023picosecond: 20 ps, 180x150 nm, 5 nm Ta2O5, 65 GHz, reset exceeds pulse (thermal diffusion).
- torok2023quantum: 3-8 Ta atoms, constant diameter, oxygen-vacancy redistribution.
- santa2021noise (PMC7899176 full text, web): factors 14 / 31 vs Ag2S, R^3/2 and R^1/4, crossover 1.5 kohm (Nb2O5), 2.5 kohm (Ta2O5), 400 ohm (Ag2S), 100 Hz-50 kHz.
- santa2019universal 0.01-1 %; molnar2026neural, molnar2026high (six / two channels, kHz to MHz), fehervari2024noise (max-cut, noise annealing); molnar2018situ abstract (~50 ohm).

## Changed
1. santa2021: oxides are quieter than Ag2S (not "Ag-based" in general); crossover resistances assigned to materials.
2. torok2020: 20 nm, 1.4 K, 9.22 K, tau1 0.6-0.9 could not be confirmed (PMC blocked) -> wrapped in \unverified.
3. Table: Schmid 2024 substrate = Al2O3.
4. ourlab T_IMT: removed "needs no exotic explanation" (the 2023 device of the same route has 66 C; causes are not known); gives the three causes of posa2021.
5. ourlab set power: the "wider gap" explanation was inconsistent with our nominal 30 nm gap; now one possibility among several, flagged unverified.
6. ourlab relaxation: mechanism attributed correctly (Pollner: voltage >~Vreset left on the device and slight heating); our own reading flagged unverified; "ten times longer" corrected to 12-27 times with the caveat of different definitions.
7. ourlab oscillator: added the arithmetic (t = RC ln((V0-Vreset)/(V0-Vset)) = 11 us, ~90 kHz); 406 kHz comparison reduced because their C is not stated.
8. ourlab 9 V pulse: "more likely measurement issue" flagged unverified.
9. QA: "drive Hopfield out of local minima" -> noise annealing; relaxation answer aligned with item 6.

## Arithmetic redone (all correct)
1.71 V x 40 uA = 68 uW; 2.79 V x 0.09 mA = 0.25 mW (ratio 3.7); Rth = 38.7 K / 0.25 mW = 1.5e5 K/W; (2.79-0.29)/(0.67-0.09) = 4.3 kohm.

## Doubtful
- torok2020 numbers; gubicza2015/2016, makk2012, molnar2018 only at abstract level (no PDF read); santa2021 has no local PDF (read via PMC web).
- Pollner Vset ~0.6 V read from Fig. 1g (drive ~0.7 V, bias ~0.6 V), not stated in text.
- The physical mechanism of our slow relaxation and of the non-switching 9 V pulse is not established by any source.
- Figure 5 crop clips the top of panels (b),(e) (axis tick); content legible.
