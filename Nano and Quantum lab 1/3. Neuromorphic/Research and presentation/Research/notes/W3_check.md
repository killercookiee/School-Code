# W3 check (independent)

Build: check_chapter.sh W3 gave CHAPTER OK before and after the edits; 10 pages, tables and boxes fine, no overfull text seen.

## References
All 11 .bib entries re-fetched with doi2bib.py (Crossref): title, authors, year, journal, volume, pages identical. Ko 2008 and Basak 2023 abstracts re-read from Crossref. \source labels match their entries.
Minor doubt: Paul 2026 is APL 128(5) per Crossref but the arXiv preprint is dated May 2026.

## Claims checked against the source (local PDF text)
- Posa 2023 p.3: Tc = 66.22 C, ratio > 600 (30-100 C), 7.2 C lower on cooling, few grains; p.3 0.2 s sweeps every 1 s for structural relaxation; V2O5 180+-10 nm, VO2 30-50 nm (p.2-3); Ti/Au on Si/SiO2; transition shifted slightly lower after electrical study. No ramp rate or thermometer position is given (confirmed).
- Ramirez 2009: 3 K/min (p.2); two Pt sensors, one in thermal contact with sample (p.2); ~200 FORCs; 100 nm/40 nm grains, 150 nm/130 nm; peak T_R = 334 K, tail below 325 K, loop opens ~329 K (p.3-4); 1x6 um device jumps at 321.57/321.68 K (Fig. 5); bulk ~1 K, films a few degrees; rho formula with log R. r-cut sapphire.
- Sharoni 2008: 90 nm film, 338 K, >3 decades over ~8 K, hysteresis 7 K, jumps from >2000 ohm, <0.5 mK per point, 1-3 large jumps up to 50 %, largest jump linear in 1/L, smooth above 6 um, alpha = 2.45+-0.1 (2.35-2.65), 0.1-3 K/min, 10-100 cycles (p.1-3).
- Paul 2026: 348 K / 3 orders / 9 K; 341 K / 2 orders / 16 K; grains 40 and 20 nm (Scherrer); FORC domains 305-338 and 342-380 K; ~100 nm on c-sapphire; air oxidation 450 C 20 s.
- Lopez 2002 p.1: "on the order of 1-10 K ... up to 50 K". Kepic 2026 p.4-5: 4, 10, 13, 50 C; IMT below 60 C; oxygen vacancies at grain boundaries. Vardi 2017: 60 nm, 310-365 K, 15 %, 0.15+-0.05 K, 3 days, erased. Mani 2007: 350 nm, 50-400 um, loop factor 2 wider in 2nd cycle (Fig. 3b), grain reduction explanation. Ko 2008 abstract: ~100 cycles, 3 %. Park 2013: c_R = 5.700, c_M1 = 5.755 A (0.965 %), "domain structure, hysteresis, and cracking".

## Corrected
1. Takeaway: ratio R_c/R_h range "1.46-1.53" -> 1.41-1.53 (w3_results.json: 1.51 ... 1.41).
2. Sharoni electrode spacing "0.2-6 um" -> 0.2-4 um (the text says 200 nm to 4 um); table likewise. The 1/L extrapolation to 30 nm is now flagged as a suggestion far outside the measured range.
3. Lag needed: 7.2 K -> 2.7 K is 28 s, 7.5 K -> 2.7 K is 30 s; the takeaway now says both.
4. The +32 % "relaxed within an hour" statement omitted that B5's 51 kOhm re-reading came after re-landing the needles (B5 itself lists contact shift as an alternative). Added to takeaway, ourlab box, talk sentence and Q&A.
5. Removed "cited about 120 times" (not verified). "same steps" -> "similar steps" for the group's gaps.

## Lab link and arithmetic (redone)
Widths 60.74-58.06 = 2.68 (LAB 2.7); rates 5.06 / 4.68 K/min -> 0.162 K/s; midpoint 0.003 K/s; 4.83/0.162 = 30 s; 12-15 K / 0.162-0.168 = 73-91 s; 71.5/54.3 = 1.32; 63.6-61.7 = 1.9 K. Raw file: the 289 -> 73 ohm drop is rows 3.2 s and 0.5 K apart. Lag sign equations derived again: correct. Figures: both exist, legible, match captions, CREDITS.json has both entries.

## Still doubtful
- Digitised Posa loop (7.5 K) is an estimate; stated value 7.2 K.
- Whether the sensor lag is small: only a weak top-turn test, single run.
- Reversible vs contact-shift origin of the +32 % change; Kepic (narrow loop for fine grains) vs Paul (wide loop) conflict stays open.
- Basak 2023 and Ko 2008: abstracts only. Mani 2007 mechanism is the authors' proposal.
