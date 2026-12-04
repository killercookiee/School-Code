# B4 independent check (25 Nov 2026)

## Build
check_chapter.sh B4 printed CHAPTER OK before and after the changes. PDF pages (12) and the three figures looked at; no broken tables, no empty boxes.

## References
All 14 .bib entries re-fetched with doi2bib.py (13 DOIs, Gildor via arXiv 2604.04594): title, first author, year, journal, volume, pages all identical. No entry replaced. \source labels agree with the entries.
Abstract-only sources checked against Crossref/PubMed/APS text: Leroy 2012 (125 nm gap, 4.5 ns, temperature independent), Brockman 2014 (150 ps to ns, purely thermal), del Valle 2019 (50-150 ns, ms), del Valle 2021 (Science summary), Cavalleri 2001 (5e21 cm-3, sub-ps, may not be thermal).

## Claims checked against the local PDF (page/place)
Schmid 2024: abstract (20 ps, <1.7 V, 15 ps, few fJ); Fig. 3d (27 -> 15 ps, read from the image); energy text (5 fJ, 4 fJ = CU^2/2 with 2 fF and 2 V, 1 fJ Joule; 400/50/100 fJ comparison); 15 kOhm = R_HRS/2 definition; 60 % amplitude for one decade; model 20-40 ps vs 15-30 ps; reset section (20 ps 0.2 V probe, 1.2 V set, delays 72-617 ps, 600 ps, Fig. 5c); Methods (100 GSa/s, 65 GHz, 67 GHz, 256 GSa/s, 113 GHz, Ti 10 nm / Au 50 nm, V2O5 180 nm, 40 nm VO2, sapphire).
Posa 2023: Tc 66.22 C, 7.2 C hysteresis, ratio >600, I_set ~40 uA, 30 nm gap, combined model, Rth roughly T-independent.
Rocco 2022: quote "may span several orders of magnitude, from nsec to msec" (Results); Fig. 3 right panel; V0 1.375/1.409; SiO2 1 W/mK nearly deterministic; gaps 1-10 um.
Zhou 2013: 2.25 V, 2.4e4 -> 150 Ohm in 2 ns, 1.9 ns (90 % log), >6 ns thermal estimate, 0.1-0.5 um tip, 400 nm film.
Sood 2021: SiN 50 nm, 20/40 um devices, 500 us, 4-5.6 V, >3e7 cycles, mM -> R < 100 us, ~2 ms relaxation, Eq. S16 (same form as the chapter's Eq.), h = 6000, 45 K, 170 S/m, 3.6 MJ/m3K, ~20 us at 5 V, 0.5-10 ns and "few ps" statement.
Samizadeh Nikoo 2022: 3 um, 2.1 V, 10 us pulses, 1.4 us, 10x shorter after 10 ms, log law 78 ns / 160 us, 1e4 s, ~100 ns thermal relaxation, 1 s conductance recovery, heater experiment.
Bohaichuk 2019: 5 nm strip, L=5 um W=4 um, 28.5 ns, 0.68 ms, 17 ns / 0.24 ms, 0.3 kHz vs 0.5 MHz, 100 pJ vs 1.3 pJ.
Gildor 2026: 200 nm gap, 0.8 mA, 0.5 ns, 800 ns pulses, 20 mV (<3 %), 3.5 %/K, ~10 ns, 30 ns rise, 1.12/0.99 Vth, Table 1, 60 MHz, 2 pJ.
Csontos 2023: abstract (Ta2O5, 20 ps, reset limited by thermal diffusion).

## Lab link
Arithmetic redone and found correct: P=64/22k=2.9 mW, 100/22k=4.5 mW, tau=30 ns/ln(4.5/1.6)=29 ns; 81/51k=1.6 mW, x333 ns = 0.53 nJ = 1e5 x 5 fJ; P/Pth=6.3, ln(6.3/5.3)=0.17; Rth 1.5e5 vs 1.3e4 K/W; tau>1.9 us (3.6 um^3), tau>27 us (about 50 um^3); 2 V entered -> 4 V on 6 kOhm = 2.7 mW, 0.95 V -> 0.6 mW. Numbers agree with LAB_CONTEXT.md and the report (2 us readout, 133 ns pulse).

## Changed
1. Takeaway 1 and its figure-free wording: the paper says ~5 fJ injected, of which ~4 fJ capacitive and ~1 fJ Joule heat; the chapter wrote "few fJ of Joule heat (about 5 including 4)", which was contradictory.
2. Samizadeh Nikoo was cited for "metastable metallic domains outlive the recovery"; the paper argues the OPPOSITE (domains too short-lived to explain its memory). Citation removed/reworded in Synthesis and the ourlab box.
3. Rocco Fig. 3: "0.1 us to 1e3 us for 8-16 V" replaced by what the figure shows (several hundred us near 8 V to a few tenths of us at 15-16 V).
4. Rocco Eq.: the paper has a per-cell equation, not a lumped one; wording changed to "uniform-temperature limit of".
5. del Valle 2021: "hot spots" -> inhomogeneities, propagation by Joule heating (Science summary).
6. Gildor: pump-probe temperature 41.4 C (41.1 C was the trigger-probability run); oscillations are under constant DC CURRENT bias.
7. Heat diffusion in 333 ns: "about a micrometre" -> a few micrometres (sqrt(Dt) = 3-5 um for Pt/Si).
8. Overselling softened: "speed is set by heated volume, not by the material" and "all electrical times set by heating ... not the lattice".

## Still doubtful
- Leroy, Brockman, del Valle 2019/2021, Cavalleri read only as abstracts.
- The 2p2 numbers (about 10 V on the device, thermal tau ~29 ns, 2.9 mW "threshold") rest on one single-shot data set and a one-time-constant model; Rth differs tenfold between DC and pulse, so tau is only an order of magnitude. Present as a consistency estimate.
- "R5C5 did not heat, so less voltage reached the gap" is an inference (reference channel clipped).
- Gildor 2026 is a preprint, not peer reviewed. Schmid figures are from the arXiv v1; the published ACS Nano version may differ in detail.
- Posa Tc 66.22 C is for that sample, not a universal value.

## Verification of the repair (25 Nov 2026, independent verifier)
Scope: the new subsection B4:law, Fig. B4:fig:law, the paragraph "Which memory regime our data can test", takeaway 6, the 2p2 table row, the ourlab box and the two questions (B4_repair.md; gaps entry for B4).

### Own recomputation from the raw files (read only; script in the session scratchpad, no G2b helpers, no parasitic correction)
- R5C5 (task4_vo2_r5c5_pulse.txt): pulse 333 ns, CH2 clipped at 2.565 V, header awg_load_ohm=50, eta 0.98. Late-plateau CH1 gives I = 0.1668 mA (chapter 0.165 mA after parasitic removal): P = 1.51 / 0.85 / 1.74 mW at 9.05 / 5.11 / 10.45 V. Chapter 1.49, 0.84-1.72 mW: confirmed. R = 9.05 V / I = 54 kOhm, agrees with G2b's 54.5(8) kOhm.
- 2p2 5 V shots: 16 files, one flagged identical_to_previous_read (11:56:25), so 15 shots; rest times 11-103 s from the headers: confirmed. Incubation time from 10 % of the edge to 16.6 kOhm (R_HRS/2 with the 33 kOhm cold value), raw R: 71-81 ns, mean about 76 ns (chapter 78(3) ns with parasitic removal): confirmed. Correlation with ln(rest): r = -0.02 (chapter -0.01): confirmed.
- 2p2 4 V shot: CH2 clipped at 3.86 V, so the power depends on G2b's substituted level and parasitic kernel; 2.32 mW accepted from G2b (results_02: a_4V, R0), not independently reproduced.
- Arithmetic of the law section redone: 13.9 / 0.075 / 1.05 us; 8.49 / 0.125 / 1.06 us; 5.46 / 0.202 / 1.65 us; 0.85 and 1.93 us at the band edges; tau = t_d/0.94 -> 37 / 83 ns; 4-14 x DC; 25-40 x 40 ns; 0.50 nJ; heated volume ~3 um^3 (1.65 us / (154 K/mW x 3.6 MJ/m3K)). All correct. Values match results_b4.json, G2b results_02/04 and G1_pulse_voltage.json.

### Literature numbers (local PDFs)
- Sood 2021, suppl. PDF p. 19-20: Eq. S16, h = 6000 W/m2K, Tc-Ts = 45 K, sigma = 170 S/m, Cv = 3.6 MJ/m3K, V = 5 V, ~20 us; L_z = 60 nm and L_x = L_y = 20 um (p. 19). Arithmetic 36 us, 0.42, 2.4, 19.8 us: confirmed.
- Schmid 2024: R_HRS ~30 kOhm and set ~550 mV (p. 3); t_inc to 15 kOhm = R_HRS/2 from the 10 % onset (p. 4); U ~ 2 V, 1 fJ Joule (p. 6); "100 ps timescale" thermal relaxation (abstract). Confirmed; the P/P_th = 3-26 placement is correctly labelled as our estimate.
- Bohaichuk 2019 p. 4: decay constants 17 ns and 0.24 ms in one 5 um x 4 um VO2-only device. Confirmed (they are fitted decay constants of the spike edges, read as thermal by us).
- Samizadeh Nikoo 2022 p. 2: t_inc = t_inc0 log(T/T0), t_inc0 = 78 ns, T0 = 160 us; memory > 1e4 s; thermal relaxation ~100 ns. Confirmed.
- No new references were added; B4.bib unchanged (14 entries, verified earlier with doi2bib.py).

### Corrected (minimal edits)
1. Takeaway 6 and "With a free threshold": the claim that 2p2 "fits only if the pulse threshold is at least 1.5 times the DC one" (P_th >= 0.41 mW) is not robust. The 8 V non-set needs tau > 1.065 us and the set gives tau = 1.049 us at P_th = DC, only 1.5 % apart, while t_inc has a 4 % error: with t_inc = 81.6 ns (+1 sigma) or P = 3.91 mW (+1 sigma) the pair is compatible with the DC threshold at tau ~ 1.1 us. Reworded to "fits the DC threshold only on a knife edge, tau ~ 1.05-1.1 us (25 x the heating time seen)"; caveat added to the 0.41 mW bullet. The flat-top bound (>= 2.2 mW for 28-41 ns) and the bound with R5C5 (1.15-1.23 mW over the t_inc error) are robust.
2. Law section: added that at the lowest bound of R5C5's band (5.1 V clip level) all outcomes still fit the DC threshold with tau ~ 1.05-1.1 us; then only the fast heating of G2b argues against it. "R5C5 cannot be explained" holds for the best estimate and the 0.1-1 us band, as written.
3. Memory paragraph: "All of these rests lie inside the window in which Samizadeh Nikoo still see a shortened delay, so this does not decide the debate" was a non sequitur: their log law predicts ~20 % longer delays at 103 s than at 11 s (independent of the log base), i.e. ~15 ns on our 78 ns, five times our 3 ns scatter. Rewritten: no sign of that rest-time memory at 11-103 s, assuming the relative size carries over from their 3 um device and noting the readout level changed between shots; nothing about the ms or sub-us regimes. Also "rest time" -> "logarithm of the rest time" (what was correlated).
4. Question on the delay law: Sood's tau = 36 us is "for their 60 nm thick, 20 um long channels" (tau = L_z C_v / h depends on the thickness), not "20 um films".

### Build
check_chapter.sh B4: CHAPTER OK (15 pages). Pages 1, 8 and 9 and Fig. B4:fig:law looked at: legends readable, panel (b) shows the near-overlap of the 2p2 set and 8 V curves (the knife edge), no layout problems.

### Still doubtful
- The 2p2 powers (and so every P/P_th of 2p2) rest on G2b's parasitic kernel; the 4 V shot is clipped and its power was not reproduced independently.
- Using R5C5's DC threshold for 2p2 (another device) is an assumption, stated in the chapter.
- Other chapters still carry the pre-repair statements: S2_question_bank.tex (line ~24: "B4 and B8 ... say no heating"), B8 (1.6 mW = 5.9 P_set, line ~244), A3, D2, X1 (1.6 mW). By the source (raw files, G2b/G1) B4's 1.49 mW and the 12(3) % fall are right; those chapters were not edited (not mine).

## Doubts raised in proofreading

- P_th 0.27 vs 0.274 mW; 1.49 mW vs the early Fig. (lumped model) 1.6 mW and ratio 6.3: 0.27 is 0.274 (first loop) rounded; the early figure is labelled as using the report's 1.6 mW, and its 6.3 and 154 K/mW come from the script's P_set = 2.79 V x 0.09 mA = 0.25 mW (1.588/0.251 = 6.3; 38.7/0.251 = 154). Added these words to the caption; numbers unchanged (they are in the PNG).
- "0.13 x 32 K ~ 4 K" unexplained: 0.13 = ln(62.1/54.5) = ln(1/0.88), 32 K = T_1, the e-folding temperature of the HRS from G2b (32(3) K). Correct; added the definition and the G2b reference to the caption. 245 K x 333 ns / 20 us ~ 4 K checks.
- tau_th = t_d/0.94 -> 37 / 83 ns vs 1.05 us with the DC threshold: arithmetic right (ln(3.81/1.49) = 0.939). The ourlab sentence on "tens of ns" uses the 2.3 mW pulsed threshold, Sect. law the DC one; added "With this pulsed threshold," so the two do not read as a contradiction.
