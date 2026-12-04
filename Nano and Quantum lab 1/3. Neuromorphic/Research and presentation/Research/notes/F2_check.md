# F2 independent check (25 Nov 2026)

Build: check_chapter.sh F2 prints CHAPTER OK (13 pages) before and after edits.

## References
All 19 .bib entries re-fetched from Crossref by DOI (title, first author, year, journal, volume, pages): all match. \source labels match their entries.

## Claims checked against the source (local PDF text or OpenAlex abstract)
- Toomey 2020: ISI 50.4 ns, s.d. 6.46 ns, 100 waveforms, 5-10 % motoneurons, ~10 MHz vs ~10 Hz (p.3); Ic 38.5 uA, L 6 nH, R 1.2 ohm, single oscillator ~82 uA, 76.3 uA input mode, 500 traces, 25 nm NbN, 60 nm wire, 4.2 K helium (p.2-4, methods). 10 aJ appears only in the abstract/intro as device property; no derivation found.
- Toomey 2019: tau1, tau2, Rhs 1-10 kOhm, 58.6 uA, Ic 30 uA, 0.05 fJ, 400 W/W, Table 1 (brain 10 fJ/1e14, TrueNorth 25 pJ/4e10, nanowire 5e14), Furber source (p.9-10).
- SuperMind: below 1 kHz brain, <1e-18 J JJ, 1e-14 J brain, 1000 W per W at 4.2 K, 1e-17 J Crotty vs 1e-8 J silicon, 1e-19 J SFQ soma, 1e-21 J QPS (never realised), Phi0Ic/2pi remark, MJJ 1 mA to 10 uA, 100 ps, blocking 50 K, 20 mT field (Fig. 5), 4 K microwave classification.
- Schneider 2018 abstract: <1 aJ, 10 fJ brain, 3 aJ, >100 GHz. Khan 2022: 33 aJ, >10 MHz, 4 orders of magnitude, monolithic. Kumar 2025: ~100x. Cheng 2018, Torlai 2017, Lienhard 2022 (25 %, order of magnitude), Czischek 2022 abstracts match.
- Crotty 2010: 50 ps, 20 000 junctions, 10 000 neurons, 100 GHz RSFQ, "crude" estimates, no energy number.
- Mouny 2023 (TED): 1 V, 100 uV, 120 s diagrams, ~mW budget, 1-6 gates, 10 mK, Fig. 1 caption. Mouny 2024: 15.3/14.2/13.4 mW, 100 ns delay, Sigmoid_2 pulse lost at 4.2 K, ~1 W fridge, fixed resistors in cold test.
- Battistel 2023: 1 us / 1 ms / 100 ms, Table 1 (20 000 uW, 28 ns; SFQ 99-3780 uW; 0.24-364 ns), two-stage purpose, Fig. 2 read as image.
- AlphaQubit: 2.901 / 2.748 e-2, Lambda 1.056, tensor network 3.028 / 2.915 e-2, distance 11, slower than 1 us. Reuer: 48 ns, 451 ns, FPGA.
- Yi 2018: <0.1 pJ target, 5.6 fJ brain, <3 um^2. Schmid 2024: 20 ps, <1.7 V, 15 ps, few fJ (1-5 fJ).

## Corrections made
1. Nanowire 10 aJ was called "measured" (takeaway, table, caution, energy figure caption). It is the authors' stated device value with no energy measurement in the paper; reworded, and the 2019 calculation (0.05 fJ = 50 aJ) is mentioned.
2. Mouny Fig. 1 caption said memristor sources at "about 1.5 K"; the figure and caption show the 4 K stage, with a single dc source and an RF programming line. Fixed.
3. "2-4 mW is the whole budget of a cryogenic dc source": the source says the budget is about a milliwatt or below, so 2-4 mW exceeds it. Fixed in ourlab box and Q&A.
4. "nine to fifteen times" our dc set power: 2.4/0.27 = 8.7 and 3.9/0.27 = 14.4, so nine to fourteen.
5. Q&A claimed a JJ pulse has "no static resistive loss": the pulse energy is dissipated in the shunt and RSFQ bias networks have static loss; reworded.
6. 20 mT ordering field attributed to the SuperMind figure instead of the 2018 abstract; Mouny 2024 100 ns delay marked as partly cable capacitance.
7. CREDITS.json lacked an entry for energy_per_spike.png; added as own plot.

## Lab arithmetic redone (all correct)
E = 0.5 nF*(2.79^2 - 0.29^2) = 3.85 nJ; 0.27 mW * 10 us = 2.7 nJ; T_IMT 60.7 C = 334 K, dT 38 K, Rth 1.4e5 K/W; 23 K gives 0.85e5; 330 K / Rth = 2.4-3.9 mW.

## Still doubtful
- The energy figure bars were not redrawn: the nanowire bar is still dark ("measured") although the caption now says it is a stated value; TrueNorth bar shows 3e-11 for 2.5e-11 J.
- The 4 K thermal-resistance estimate uses room-temperature Rth; real Rth at 4 K differs strongly (order of magnitude only, and it assumes the DC set is purely thermal).
- Battistel's statement that union-find/matching decoders are "faster today" rests on the figure only (UF on ASIC/FPGA yes, MWPM on CPU no).
- Fluxon synapse (~100x) and QPS neuron are simulations; JJ/SFQ energies are estimates.
- Brain energy per spike differs between sources (5.6 fJ vs 10 fJ).

## Doubts raised in proofreading (25 Nov)
- Mouny 2023 "120 s stability diagrams": verbatim from the abstract; it is an acquisition time (the body gives 70 s at 100 uV resolution). Clarified: "stability diagrams take 120 s to acquire (abstract; the text gives 70 s at 100 uV resolution)".
- Brain energy 1e-14 J vs 10 fJ (Toomey) vs 5.6 fJ (Yi): 1e-14 J = 10 fJ; the Yi difference is flagged in Open debates. Not an error, left.
- Lab box "filament at 45-50 C (open point 3)": real, stale value missed by the consistency pass. Now "the device on average only reached about 44 C (44.3(8) C, G2a)", open point 3 attributed to our report, dT ~ 21 K from 296 K, Rth ~ 0.8e5 K/W (labelled as a secant from room temperature, not G2a's fitted mean 60(6) K/mW); 330 K / Rth = 2.4-4 mW (4.1), "nine to fifteen" times P_set (was nine to fourteen).
- Not raised but noted: the cross-check "0.27 mW over a 10 us period (100 kHz)" uses the report's 100 kHz; the confirmed estimate is 55-60 kHz. Left (not a proofreading doubt).
