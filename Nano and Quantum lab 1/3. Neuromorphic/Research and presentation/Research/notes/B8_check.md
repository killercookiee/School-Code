# B8 check (independent)

Build: check_chapter.sh B8 -> CHAPTER OK (12 pages). No LaTeX fixes needed.

## References
All 19 DOIs re-run through doi2bib.py; title, first author, year, journal, volume, pages identical to the .bib entries. berglund1969electronic is in the .bib but not cited. \source labels match the entries.

## Claims checked against the source (where)
- Lee 2017: dkappa_tot ~0.2, >5 beams; sigma 4.6e3 -> 8.0e5 S/m; kappa_e0 6.9; kappa_ph 6.15 vs 5.8 (p.2); kappa_e 0.72, Leff=0.11 L0 (p.2, table S2 p.30). Added: kappa_e uncertainty ~80 %, Leff/L0<0.2.
- Oh 2010: abstract via Crossref (90-440 nm, +60 %, 30 % of latent heat at 1.6 K).
- Liu 2018 p.8: dH = 1200 +- 200 cal/mol = 5.0 +- 0.8 kJ/mol. Conversions redone: 60 kJ/kg, 2.6e8 J/m3, 1.2e8 J/m3 for 40 K.
- Posa 2023: ~40 uA; Pset 66 -> 35 uW (Fig. 5 viewed); Rb 0.6e-8 (combined), up to 3.8e-8 (thermal), ref value 1.2e-8; kappa 3.5/6/1.75/311/21.9; 3x5x0.28 um3; Tc 66.22 C; extrapolation reaches ~80 C; VO2 30-50 nm over 180 nm V2O5 (total ~220 nm).
- Schmid 2024 p.1, 6, 7: 20 ps pulse, 5 fJ, 4 fJ capacitive, ~1 fJ Joule, 600 ps recovery (Fig. 4c caption), 10x10 nm cells, 40 nm. Substrate there is Al2O3, not SiO2/Si.
- Qiu 2024 (p.3,4,20): 15.8 V trapping, C=145 pF, Sth=0.206 mW/K, Cth=49.6 pJ/K, 15.2 fJ/K (1/3000), 3.07 MJ/m3K at 336 K.
- Qiu 2023 p.3: 45 uW, 0.5 %, 0.1 K / 0.06 K at 1500 nm / 0.03 K at 2500 nm; 500x500 nm devices, 500 nm gap, 100 nm film on Al2O3.
- Zhang 2024 Table 1 (Cth 49.6 pJ/K, Se 0.201 mW/K, Sc 4.11 uW/K), 64x64, MNIST, LRO without criticality; Fig. 1c viewed (9 V and 17 V flat).
- Bohaichuk 2019 p.4: 28.5 ns FWHM, 17 ns, 0.24 ms (transient lasts 0.68 ms), CNT 27 ns, 0.5 MHz vs 0.3 kHz, 1.3 vs 100 pJ, L=5, W=4 um.
- Bohaichuk 2023: 3.5x2.7 um, 0.4 kHz, ~70 ns, ~0.44 ms; Rth 2.5e8 K/W, Rb 1e-8, kappa 3 (SI tables); Cth scaling/bifurcation.
- Sood 2021 SI p.19-20: h=6000, dT=45 K, Cv=3.6 MJ/m3K, t_inc~20 us at 5 V; devices 20x20 and 40x20 um on SiN. (Paper also says return to M1 takes ~2 ms: not in chapter.)
- Carapezzi p.5: K=0.06 W/(cm K), C=3 J/(cm3 K). Rocco p.10: Al2O3 25, TiO2 5, SiO2 ~1, Si ~100, diamond ~2000; SiO2 nearly deterministic, Si/diamond stochastic. Pofelski abstract: 4.54 nm/ns, kHz-GHz. del Valle 2020: 50 nm gap, 70 nm Al2O3, 30 ns, 10-100 ns. Pickett (OpenAlex abstract): 110x110 nm2, 700 ps / 2.3 ns, ~100 fJ. Schmid 2026 Table 1 ESI values.
- Arithmetic of the ourlab box and Energy paragraph: every number recomputed (see changes for the ones that were off).

## Changed
1. ourlab 1: "field assistance would make the true Rth larger" was backwards (less heating needed -> Rth smaller; dT/P is an upper bound). Fixed.
2. Takeaway 5: time constant range started at 0.1 us; the ourlab calculation gives 0.03 us (r=0.32 um, kappa 3.5). Fixed.
3. Scaling text: tau at r=25 nm with D=1e-6 is 0.2 ns (r^2/3D), not 0.1 ns. Fixed.
4. ourlab 4: r>~1.5 um for kappa=1 recomputed as 1.3 um.
5. ourlab 3: "matches Qiu's tau" was only a coincidence of the time; added that their Rth is 4.9 K/mW (30x lower, sapphire).
6. ourlab 6: added caveat that a 2 V readout on ~6 kOhm (0.67 mW) is above the 0.25 mW holding bound of R5C5, so the model is qualitative for device 2p2.
7. Takeaway 1: "well known within about 30 %" replaced by "factor of about two (heat capacity about 20 %)".
8. Bohaichuk 2019 block: 0.24 ms is the decay constant of a 0.68 ms transient.
9. Lee block: added the 80 % uncertainty.
10. del Valle 2019 statement (several ms) wrapped in \unverified (abstract not readable).
11. CREDITS.json: added entry for b8_scaling.png (own plot).

## Figures
posa2023_fig5 and zhang2024_fig1 legible, match captions, credit lines and CREDITS entries present. b8_scaling.png legible (some label overlap in panel b), now has a CREDITS entry. Built PDF pages inspected: no broken tables or margin overflow.

## Still doubtful
- T0 = 22 C in ourlab is an assumption (not in LAB_CONTEXT); all Rth numbers scale with it.
- Rth 144 K/mW rests on P_set = 0.27 mW; 38.7/0.27 = 143.3 (rounded to 144), and 2.79 V x 0.09 mA = 0.25 mW.
- Effective-region radius (0.3-1.7 um) uses a hemisphere-in-half-space formula for a film/electrode geometry: order of magnitude only.
- Takeaway ratio "20-70 times less than a 30 nm hot spot" spans kappa 1-3.5 and r 15-25 nm; ourlab quotes 20-40 for kappa=2.
- del Valle 2019 and Oh 2010 are abstract only; Pickett abstract only.
- LAB_CONTEXT says the published devices are on SiO2/Si; Schmid 2024 lists Al2O3 (sapphire) with V2O5 under the VO2.
- Energy comparison (57 fJ bulk vs 1 fJ measured) depends on the assumed box size and is the authors' own estimate.

## Verification of the repair (independent verifier, 25 Nov 2026)

Scope: the gaps-review fix (Rth reconciliation): subsection B8:rth, tables B8:tab:rth and B8:tab:rthsize, takeaway 5, scaling caption, ourlab points 1/3/4/6, talk sentence, new QA, kumar2013local.

### Confirmed
- Script analysis/B8/b8_rth_reconcile.py re-run: every number in both new tables, the gap paragraph and the QA is reproduced (per-loop 127/134/133/148, 135 +- 9; 129, 143; B5 chord 15.2 K -> 56; ratios 1.89 and 2.25; holding powers 537/239 uW; all r and tau entries).
- Own check from the raw files (task_2_switch_sweep_r5c5*.txt, task_3_r5c5_RT.txt; lnR(T) of the heating branch as thermometer, independent of G2a's code): P_set 274/263/264/232 uW, Teff at set 43.7/44.6/45.2/43.6 C, Tamb 25.5-26.6 C, HRS slope 59-60 K/mW in loops 2-4 (loop 1 gives 91 without G2a's exclusion of the 2.00-2.65 V drive points, which G2a documents), (60.7-Tamb)/Pset = 128/134/132/147 K/mW, reset power 201-202 uW. Matches G2a and the table.
- Cross-chapter values checked at their source lines: G2a 60(6), 25.9(5) C, runaway 3.15 V / 437 uW, two-temperature fit 157 (135-170, w = 0.17), reset 201(1) uW, ratio 1.9/2.6; G3a 83 (78-91), 0.17 vs 0.09 mA, 143 with T0 = 22 C, 184 LRS; B3 53 K/mW (0.05-0.2 mW, Ea 0.29 eV) and 129 (T0 = 27 C); B5 ln(52/31)/0.034 over 0.27 mW. The "160 with 25.9 C and 0.201 mW" is correct arithmetic.
- kumar2013local: doi2bib.py output identical to the .bib entry (Adv. Mater. 25, 6128, 10.1002/adma.201302046). The quote "could grossly underestimate the switching temperature" is on p. 5 of the author version; device 16 x 8 um, blackbody (IR) microscopy: "imaged micrometre VO2 devices in the infrared" holds.
- "as Posa et al. do": Posa 2023 p. 4 uses the low-bias R(T) as a thermometer. Confirmed.
- Logic of the three meanings and of "the gap is the evidence": sound and labelled as inference; consistent with G2a and B3 (which already state the 1.9x hot-spot argument).

### Corrected
1. Section B8:rth, "Size and time": "it spans more than two decades over the plausible kappa" was wrong per value (tau ~ 1/kappa^3: factor 43 between kappa 3.5 and 1, i.e. 1.6 decades; more than two decades only across the whole table). Reworded.
2. Same paragraph: "Agreement with t50 = 0.12 us holds only for the hot-spot value" was overstated: the mean value at kappa = 3.5 gives 0.16 us, as close as the hot-spot value at kappa = 2 (0.17 us). Now: t50 lies in the hot-spot range and next to the mean value at kappa 3.5; the comparison does not single out either value. (The same overstatement is in B8_repair.md "Key result", not corrected there because that file is the repairer's record.)
3. ourlab 4: the new sentence "That extreme corner does not explain the observation, because ... 96 K" contradicted G2a (whose tau > 12 us bound already uses the 96 K mean rise; with tau ~ 17 us the averaged rise is ~0.9 K, below the 1.3 K resolution, so the corner WOULD hide the heating) and G3a (tau >~ 15 us). It also then argued with the hot-spot steady rise 230 K although it had just said the readout sees the mean. Rewritten: only tau >~ 12-15 us could hide the heating, judged implausible by G2a and G3a next to 2p2's 0.12 us; for tau = 2 us the mean rise after 333 ns is 96(1-e^-0.17) = 15 K -> R about 40 % lower (a = 0.034/K), four times G3a's 10 % detection limit. "Cannot hide this" restricted to the plausible tau range. Conclusion (the voltage probably did not reach the gap) unchanged and now consistent with G2a/G3a/B4.

### Build and pages
check_chapter.sh B8 -> CHAPTER OK (15 pages). Pages 8-10 viewed: both new tables render cleanly, no overflow; the rewritten ourlab 4 reads correctly. The scaling figure was not redrawn (caption carries the 60 K/mW radius in text; acceptable).

### Still doubtful (not changed)
- ourlab 6 keeps P_reset/P_set = 0.19/0.27 = 0.72 from the lab table; with the raw-data values of G2a it is 0.201/0.258 = 0.78. Both are stated in the file (G2a gives 0.78); the conclusion (wider local hysteresis or larger LRS Rth) is unaffected.
- The ourlab estimates still use 144 K/mW with an assumed T0 = 22 C; the text states the +7 % / +14 % effect of the measured ambient. Fine for the talk, but the student should quote 135, not 144.
- The mean value 60 K/mW is labelled an upper bound on the mean (field drop read as heat); G2a's thermal+field fit gives 67 K/mW with a negative field term, so in practice no field drop is seen. Not a contradiction, only a caveat.
- B3 (53) and B5 (56) values are taken from those chapters; B5's chord was recomputed (56), B3's fit was not.

## Doubts raised in proofreading

- Radii: takeaways 0.3-1.2 um (hot core) / 0.8-2.7 um vs Fig. caption 0.3-1.7 um / 0.8-4 um vs Table rthsize 0.32-1.11 um: different formulas and values (takeaways: hemisphere, 135 K/mW, 0.34-1.18; caption: hemisphere low end to disc high end for 144 K/mW, 1.11 x 1.57 = 1.74; table: hemisphere, 144). Added "hemisphere formula" in the takeaways and "(hemisphere to disc formula)" in the caption.
- "Five chapters ... five values ... from 53 to 184": five chapters (G2a, B3, B5, G3a, B8) is right, but the table has nine rows and more than five values. Changed to "give values of R_th"; the 53-184 range is correct.
- Box item 4, 96(1-e^-0.17) ~ 15 K and ~40 % fall: 333/2000 = 0.167, 96 x 0.154 = 14.7 K; 0.034 x 14.7 = 0.50, e^-0.50 = 0.61, i.e. a 39-40 % fall. Correct, left. (The box uses the report's 1.6 mW; with B4's recomputed 1.49 mW the rise is ~14 K and the fall ~37 %, conclusion unchanged.)
