# F4 independent check (25 Nov 2026)

Build: check_chapter.sh F4 -> CHAPTER OK (12 pages). No LaTeX problems found.

## References
All 19 .bib entries re-fetched with doi2bib.py (Crossref) or --arxiv (Pergament 1601.06246): title, first author, year, journal, volume, pages all match. \source labels match their entries. No entry replaced.

## Claims checked against the source (local PDF text or abstract via Crossref/OpenAlex/EuropePMC)
- Weber 2012 (arXiv text, p1-5): U=4 eV, J=0.68, 324/768 atoms, T=189 K, m*/m=1.35, insulator only at Ud=25 eV with Uc 21-25 eV, n=3.15, c-DMFT gap ~0.6 eV, delta=0.1 A gap ~0.3 eV, quenched above, O vacancy mid-gap state, "Peierls-assisted orbital selection Mott instability" (abstract). All correct.
- Brito 2016 (p1-3): R at 390 K, LHB -1.09, UHB 2.54, M1 gap 0.55 eV at 332 K, 900 K electron temperature closes gap, "adiabatically connected ... Mott transition in the presence of strong intersite exchange", enhancement of splitting opposite to Biermann. Correct.
- Koethe 2006: 700 eV, 0.16 eV resolution, TMIT~340 K, 0.9 eV peak, 1.3 eV satellite, 0.2+0.4 -> 0.6 eV gap, "anomalously large" vs 30 meV, LDA metal for both, LDA+U insulator for both, LDA+DMFT metal at U=4. Correct.
- Qazilbash 2007: puddles nucleate/grow, divergent effective mass, gap fills in; resolution 20 nm. Correct.
- Pergament 2016: nc~3e18 cm^-3, Mott criterion 0.25 with aH=eps hbar^2/m* e^2, M/AVO/M sandwiches, T0<200 K i.e. E>1e5 V/cm, correction by hopping mobility. Correct. aH=0.25/(3e18)^(1/3)=1.7 nm redone.
- Hoffmann 2022: 100 MHz-50 GHz STO, "mostly indirect", "still unclear", SmNiO3/LaCoO3, EFRC acknowledgement, 19 authors. Correct.
- del Valle 2018: GaTa4Se8, Cr-doped V2O3 pure Mott, "controversial", "very difficult to differentiate", 700 C. Correct.
- Kalcheim 2020: ~100 nm wires, 4-6 orders, kappa~45 uW/K VO2, non-thermal, field-assisted carrier generation -> doping-driven IMT. Correct.
- Sood 2021: microsecond isostructural state, eight orders of magnitude. Correct.
- Schmid 2024: 20 ps, <1.7 V, 15 ps incubation, few fJ, 100's of ps thermal-conduction-limited return. Correct.
- Zhang 2022: 0.47+-0.4 eV (0.1-0.9), saturation ~1e8 ohm, up to 250 %. Correct. Shi 2013 abstract: SmNiO3, 130 C bulk, ionic liquid gating, STDP. Correct.
- Zhou 2015: 1937/1949 history, sub-100 fJ write energy. Wording fixed (see below).
- Liu 2012 (abstract via EuropePMC), Alcala 2024 (Crossref abstract), Imada 1998 (OpenAlex abstract), Basov 2017 (EuropePMC abstract): statements match.
- Lab numbers vs LAB_CONTEXT: 54 kOhm -> 60 Ohm, 60.7/58.1 C, 2.7 C, 41.8 kOhm at 33 C, 19.9 kOhm at 55 C, Vset 2.79 V, 31 kOhm at set, 45-50 C, P_set 0.27 mW. All agree.
- Arithmetic redone: ln(41.8/19.9)=0.742; 1/306.15-1/328.15=2.19e-4 /K; Ea=0.292 eV; kB T_IMT=28.8 meV; ratio 21; E=2.79 V/30 nm=0.93 MV/cm (9x 0.1 MV/cm). All correct.
- Figures: three files exist, legible, match captions; Koethe and Zhou have credit lines and CREDITS.json entries.

## Changed
1. Zhou 2015: "as fast as DRAM/SRAM" -> source wording "comparable with DRAM and SRAM, faster than Flash".
2. Kalcheim: removed "geometry without filaments" (not in the paper); now "~100 nm wide nanowires comparable to domain size; V2O3 partly at low stage temperature".
3. Qazilbash: the claim "puddles comparable to our 30 nm gap" is not in the paper; marked \unverified, resolution (20 nm) added.
4. Takeaway 6 / Estimate 1: "as expected for intrinsic activation" softened to "consistent with"; added caution that Ea=Eg/2 assumes intrinsic conduction and the 55 C point is near the transition.
5. ourlab: "jump smaller than nanowires, as expected for polycrystalline film" -> \unverified speculation; "gap 20 x kT is why resistance changes by three orders" reworded (it overstated causality); "0.27 mW is enough to heat a small volume" -> \unverified.
6. CREDITS.json: added entry for own_energy_scales.png.

## Remains doubtful
- Estimate 1 (Ea 0.29 eV, E_g=0.58) rests on two points near the transition, sensor beside chip; the match to 0.6 eV may be a coincidence. Do not claim it as a measurement of the gap.
- Spectroscopic 0.6 eV is the sum of two edge shifts across the transition, not a transport gap.
- Field estimate 0.9 MV/cm assumes the whole bias drops uniformly over the nominal 30 nm gap.
- Weber/Biermann/Brito disagree on labels and on the sign of the intersite correction; Brito is a calculation (electron temperature 900 K).
- Liu 2012 and Imada 1998 only abstract-level; Pergament is a review of older work (anodic-oxide sandwiches below 200 K), not our geometry.
- Zhou/Ramanathan 2015 speed and energy figures are old (superseded by Schmid 2024).

## Doubts raised in proofreading

- Estimate 1 / table / takeaway E_a = 0.29 eV: recomputed ln(41.8/19.9) = 0.742, 1/306.15 - 1/328.15 = 2.19e-4 1/K, E_a = 0.292 eV; two-point value 33/55 C, stated as such (LAB_CONTEXT 0.24 eV is the 28-42 C fit, range-dependent, see _consistency.md). Not an error, unchanged.
- Estimate 3 "31 kOhm corresponds to only 45-50 C": the text already reads "about 44 C (G2a: 44.3(8) C)", matching the confirmed 44.3 +- 0.8 C and lying between 41.8 kOhm (33 C) and 19.9 kOhm (55 C). Not an error, unchanged.
- (F5 items) see F5_check.md.
