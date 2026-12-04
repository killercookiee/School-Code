# B1 check (independent)

Build: check_chapter.sh B1 -> CHAPTER OK (11 pages). Pages 6 and 8 viewed: no broken tables, no overflow, figures legible.

## References (16 .bib entries)
Each DOI re-fetched with doi2bib.py and diffed against the .bib: all 15 fetched entries identical (title, first author, year, journal, volume, pages); Goodenough 1971 (DOI with parentheses) checked by hand: correct (J. Solid State Chem. 3, 490). Eyert 2002 and Goodenough 1971 are in the .bib but not cited. All \source labels match their entries.

## Claims checked against the source (local PDF page / open page)
- Pouget: V-V 2.85 A (p7), 2.62/3.18 A and V shift 0.23 A (p9-10), triple point 338 K (p18), 370 K at 18 GPa (p19), entropy 1.5 kB, charge gap ~0.7 eV (p6), "decisive role / not sufficient" (p44), 68 % phonon vs 65 % electronic, sum 30 % too large (p42), spin gap 0.24 eV (p30). 0.68 eV is delta E between filled d// and empty pi* band (p25, p30), NOT a "lowest charge excitation"; wording fixed. Dimer charge excitation ~2.5 eV added.
- Liu: 1200 +- 200 cal/mol = 5.0 +- 0.8 kJ/mol (p8); M2 ~3x M1 (p8); vacancies are donors, Tc falls (p10); irradiation/nucleation, clamped films (p11); larger grains -> larger ratio, narrower MIT (p12). All correct. Entropy 5.0e3/340 = 14.7 J/mol/K = 1.77 R: arithmetic correct.
- Shao: 3-5 orders (p4), 0.6 eV (p4,6), 0.7 eV forbidden band (p3), ~6 W/mK (p4), 1949 Mott statement present. Correct.
- Qazilbash: 4000 cm-1 ~0.5 eV, T<=341 K (p3), 342.4 K clusters (p4), complete at 360 K (p5), 20 nm resolution (p4), divergent m* (p6). Correct. Citation count was unsourced: replaced by Crossref count 1494 (about 1500).
- Biermann: U = 4 eV, J = 0.68 eV, gap ~0.6 eV, LHB -1.5 eV, UHB +2.5-3 eV, "not a conventional Mott insulator" (p1-3). Correct. Citations: Crossref 687 (was "about 800"), fixed.
- Peterseim: 200 nm, grains 89 +- 56 / 129 +- 67 nm, rho 3.4 -> 2.6e-3 ohm cm, hysteresis 336-342 K, 256 +- 4 meV, mobility 0.1 cm2/Vs, Nc = 5e23 cm-3 (p1-2,5). Correct. Added: Nc exceeds the V density (~3e22 cm-3, own estimate), and the paper itself compares 256 meV with a 0.68 eV optical gap, explaining the difference by indirect transitions and two carrier types.
- Posa: Tc 66.22 C, 7.2 C lower on cooling, ratio >600, 180 +- 10 nm V2O5, VO2 30-50 nm, 100 nm V, ~30 nm gap, >0.5 MV/cm, alpha 0.9-1.07, ~80 C extrapolation, 565 meV, 68 C in the introduction. Correct. Electrodes are 50 nm Au / 10 nm Ti. Inset read from the figure: about 0.85 in ln R over 0.29e-3 /K gives Ea ~ 0.26 eV (was 0.28 from a wrong read); 565 meV is then roughly 2Ea (0.52, within reading error). Table and ourlab updated.
- Morrison (arXiv 1407.1304): 70 nm, 800 nm, 35 fs, thresholds 2 and 9 mJ/cm2, 310 +- 160 fs (measured at 20 mJ/cm2, added).
- Wall (Science abstract via Crossref): order-disorder, uncorrelated large-amplitude motion. "Within about one phonon period" not seen in the abstract: wrapped in \unverified.
- Lee (Science summary): structural and MIT transition separated, monoclinic metal between them: consistent.
- Table: bulk row had "few K" hysteresis and 10^3-10^5 ratio without source; now "--" and "3-5 orders (best films)" (Shao).

## Lab link
All numbers agree with LAB_CONTEXT.md (60.7/58.1 C, 2.7 C, 54 kOhm/60 Ohm, 41.8 kOhm at 33 C, 19.9 kOhm at 55 C, 54.3 -> 71.5 kOhm = +32 %). Arithmetic redone: ln(41.8/19.9)=0.742; 1/306.15-1/328.15=2.19e-4 /K; Ea=0.292 eV; ratio 900; centre 59.4 C; 66.9-59.4 = 7.5 C, 66.2-60.7 = 5.5 C: correct.

## Physics fixes
- "near-intrinsic semiconductor" softened (activated conduction with Ea ~ half the gap is an indication only; Peterseim's 2*0.256 = 0.51 eV is below their 0.68 eV optical gap).
- Nc remark (above).

## Figures
All five files exist, are legible, show what the captions say, have credit lines and CREDITS.json entries. Fixed the Arrhenius caption (fit range 30-50 C, as in legend and text).

## Doubtful
- Zylbersztejn-Mott m ~ 60 m0 and the Wentzcovitch / Budai statements rest on abstracts or secondary reports only (a secondary source gives about 65 for W-doped VO2).
- Heating/cooling rates 5.3 and 4.8 C/min were not re-derived from the raw data.
- Sensor-offset argument for the 7 C shift is reasoning, not measurement.
- Qazilbash puddle onset 342.4 K is the first image with clusters (341 K shows faint spots); T values are the sample's, not universal.

## Doubts raised in proofreading

- Entropy: takeaways quote 1.5 kB per VO2 (Pouget, confirmed in pouget2021basic Sect. 7.3 "large entropy gain of 1.5kB per VO2"), the thermodynamics paragraph computes 14.7 J/(mol K) = 1.77 R from DeltaH/T and calls it compatible within the 16 % error of DeltaH (1.77 x 0.84 = 1.49). Arithmetic and attributions correct; the text already states that compatibility rests on the DeltaH error. Not an error: left.
- Pouget source entry "Sections 6--7" unclear without the paper: added the section topics in parentheses (Sect. 6 pre-transitional structural fluctuations in the metallic phase; Sect. 7 structural contributions at the MIT, incl. 7.3 transition entropy and 7.4 the mechanism), taken from the paper's table of contents.
