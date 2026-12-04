# E5 check (independent)

Build: check_chapter.sh E5 gives CHAPTER OK (11 pages). No LaTeX fixes were needed.

## References (16 of 16 re-fetched with doi2bib.py)
All entries match Crossref on title, first author, year, journal/booktitle, volume and pages. No entry replaced. \source labels match their entries.

## Claims checked against the source (>= 12)
- hillman2014ultra (local PDF, p.1-2): 0.2 dB IL, 21 dB isolation at 50 GHz, Zoff/Zon > 500:1, fc ~ 40 THz (abstract); ~6:1 for 65 nm CMOS (intro); sheet resistance 2-5 ohm/sq, films 600-1000 nm (p.1, p.2); Coff ~4 fF, Ron ~1 ohm (p.1); NiCr heater, SP4T / 2-bit phase shifter (p.2-3). CORRECTED: Si films lose "one or two orders" (p.2), not one.
- shukla2015steep (PDF): S < 60 mV/dec both sweep directions, limited by 1 mV step; saturating output; VO2 4 x 2 um, Lg = 100 um (Fig. 2 caption); IMIT < IIMT hysteresis; n- and p-type shown; "up to five orders" (intro).
- cui2018thermochromic (PDF): 68 C (341 K); W 20-26 K/at.%; H 38 K/at.%; gap 0.65 -> 0.54 eV with W; compressive strain along c lowers, tensile raises.
- liu2012giant (PDF): D/L up to 1 below 100 um, > 0.63 J/cm3, up to 6 kHz (3 dB cut-off), theory 7 J/cm3, muscle 0.008 J/cm3, Cr/VO2 50/118 nm, 67 C, 1 % strain.
- seoane2024ultra (PDF): 220x500 nm Si, 3 um x 40 nm MBE patch; 10^7 cycles after realignment (contrast faded above 10^6 from misalignment); 2.6 dB; +-0.11/0.085 dB std after 4e6 cycles; chalcogenides ~10^3 to 20 000 cycles; 24 pJ, 24/36 ns on a 1 um device; 1 us pulses, 180 uW hold. CORRECTED/clarified: 24 pJ belongs to a separate 1 um device (takeaway mixed the two); figure shows realignment at ~8.7 million, not 8.5.
- park2025lowcost (PMC full text): PCR 1023-1336 for 2-8 print cycles, >= 670 for -1 dB, 6.5 V per column to reach 100 C, 186.3 +- 12.1 deg over 90-110 GHz, beams +70/-68 deg, 50 x 50; transition temperature quoted as 67 C in one place and 64 C in another; total 6.5 V at 2 A (13 W) vs 10.4 mW per switch: inconsistent (chapter already says do not quote).
- tang2021temperature (OpenAlex abstract): 0.20 below 15 C, 0.90 above 30 C, photonically amplified MIT.
- kats2013vanadium (APS abstract page): ~150 nm on sapphire, ~40 cm^-1, >10 C range; summary: half the emission at 100 C vs 75 C.
- ito2014experimental (abstract): rectification contrast ~2, W tuning. driscoll2009memory (editor's summary): hysteresis keeps "memory". briggs2010compact (abstract): >6.5 dB, 2 dB IL, 2 um, Q drop above 70 C. ryckman2012photothermal (abstract): ~70 nm, 1.5 um radius, >10 dB, -1.26 nm. strelcov2009gas (abstract): transition-edge analogy.
- wang2025convergence (full text via Europe PMC): TCR -2 to -3 %/K typical for VOx, Al-doped ALD -4.2 %/K, NETD < 30 mK, VOx not CMOS compatible, Al doping suppresses the VO2 thermal transition.

## Lab link and arithmetic (LAB_CONTEXT.md)
All lab numbers agree (2.79 V/0.29 V, 0.09 mA, 0.67-1.7 mA, 52 kOhm, 54 kOhm -> 60 Ohm, 60.7/58.1 C, 2.7 C, 41.8 -> 19.9 kOhm, 32 %). Redone: 54k/60 = 900; 52k/(0.13-0.45k) = 400-115; C_off = 1/(2 pi 4e13 60) = 0.066 fF; TCR ln(19.9/41.8)/22 K = -3.37 %/K; 7.3 and 9.9 C below 68 C -> 0.28-0.5 at.% W at 20-26 K/at.%. All correct.
Note: Hillman's own switch had Ron ~1 ohm, Coff ~4 fF; our 60 ohm is 60x worse. Added to the source block.

## Physics changes
- Likely-question answer said 0.27 mW and 31 kOhm "points to strong self-heating"; LAB_CONTEXT says 31 kOhm corresponds to only 45-50 C. Softened to "consistent with, does not prove".
- Bolometer "hysteresis and drift would ruin calibration" marked as our reasoning (not in the review).

## Wrapped in \unverified (could not confirm)
- Wang 2021 window emissivity 0.21 / 0.61 (only the editor's summary is reachable; Science page blocked; web search budget was exhausted). Takeaway, source block and table.
- Liu 2012 THz: "by lowering the Coulomb barrier" (Nature abstract not reachable).

## Figures
All three exist and are legible. shukla_hyperfet: panels a-e as captioned (slope 13-29 mV/dec below the 60 mV line in c; NDR in e). seoane_memory: matches caption. own_rt_properties: values match (dashed lines 58.1 and 60.7 C). Credit lines present; CREDITS.json lacked the own plot: added. Pages 1, 6 (table), 9 viewed: no overflow, no empty boxes.

## Remaining doubts
- Driscoll 2009 and Liu 2012 THz are known only from summaries: no numbers; Briggs/Ryckman/Strelcov/Ito/Kats only from abstracts.
- Park: transition temperature 64 vs 67 C; per-switch power unreliable.
- "Only the microbolometer is mass market" and "glazing not sold at scale" are judgement, not stated in sources.
- Seoane 10^7: contrast faded above 10^6 cycles because of misalignment, so "no degradation" is the authors' interpretation.
- Estimate of C_off for a 30 nm gap is only an order-of-magnitude guess; pads and probes add fF.

## Doubts raised in proofreading (25 Nov)
- "current rises from 0.09 to about 0.7 mA" at the set (takeaway and lab box). Real error: along the RS load line I ~ 0.09 mA + (2.79 - 0.3) V / 2.17 kOhm ~ 1.2 mA, and the lab report (main.tex, Task 2) says the current "rises to more than 1 mA"; 0.67 mA is the current just before the reset. Both places now "from 0.09 mA to more than 1 mA" (unit added to the first number).
- Bulk T_IMT 68 C (341 K) vs F1's 334 K and Park/Liu 67-68 C: not an error (334 K is our 60.7 C; 340-341 K is bulk). Left.
- Hillman f_c = 40 THz from C_off ~ 4 fF, R_on ~ 1 Ohm (PDF p.1-2; 3.5 fF extracted, 1 Ohm measured) and our C_off = 0.07 fF for 60 Ohm: both consistent. Left.
- Bibliography shows raw "Si-VO_2" (ryckman2012photothermal title in bib/E5.bib, Crossref metadata): not a chapter-content error; bib entries are doi2bib output by rule (BRIEF), left.
