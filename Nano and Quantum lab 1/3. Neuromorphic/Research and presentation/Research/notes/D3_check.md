# D3 check (independent checker, 25 Nov 2026)

## Build
check_chapter.sh D3 -> CHAPTER OK (before and after the edits). PDF pages read as images: no broken table, no text in the margin, no empty box.

## References (19 entries)
Every DOI re-fetched with doi2bib.py and compared (title, authors, year, journal, volume, pages): all 19 identical to Crossref (differences only in the Unicode hyphen of two titles and trailing whitespace). All \source{} labels match their entries. No entry removed.

## Claims checked against the source (>= 12)
- Csontos 2023 (local PDF): 20 ps FWHM pulses, +-4 V amplifier, 100 GSa/s AWG (p.3); DSO 256 GSa/s, 113 GHz, 3.9 ps (p.3, p.6); Ta 60 nm / Ta2O5 5 nm, 180x150 nm overlap (Fig. 1); C_MEM = 3 fF (p.3); R_LRS ~2 kOhm, R_HRS 10-30 kOhm, 1000 DC cycles (p.2-3); V_TRANS/V_IN = 2Z0/(Z_MEM+2Z0) (Eq. 1); R <~ 20 kOhm resolution (p.4); pulse electroforming "as a matter of experience" gives higher endurance (p.4); reset lags pulse, thermal diffusion (abstract). Fig. 2 labels read: set panels 3.4/2.2/2.1 kOhm, reset panels 2.1/1.4/1.7 kOhm.
- Torok 2023 (local PDF): 3-8 Ta atoms, diameter unchanged (abstract); ~30 nm Ta2O5 on 30 nm Ta; R_S = 300-3600 Ohm, V_drive 1-2 V (p.2); T = 1.3 K (p.2); multilevel 4-7 G0, regime 1-15 G0 (p.1-2); Fermi energy >> kT room-temperature statement (p.1).
- Chanthbouala 2012 (local PDF): BaTiO3 2 nm on LSMO, >2 orders of magnitude, 10 ns, pulses 10-200 ns (p.2, p.4).
- Rao 2023 (Research Square preprint, downloaded): 2048 levels, 50-4144 uS, 2 uS interval, 256x256 on CMOS (p.5 and abstract).
- Le Gallo 2020 (open PDF): 3-4 decades contrast, >1e12 cycles, <10 uA reset, ~25 ns set, 3 bits/cell, targets >1e8 cycles, <=200 uA, <=100 ns, 10 y at 85 C, few tens of ps amorphisation, ~1000 K.
- Jung 2022 (PubMed abstract): 64x64, 28 nm CMOS, 93.23 % vs 95.24 %, resistance summation.
- Lee 2011 (PubMed abstract): TaOx asymmetric, >1e12 cycles, 10 ns, Schottky pair removes selector.
- Fuller 2019 (OpenAlex/Science abstract): <10 nA, >1e9 write-read, >1 MHz.
- Onen 2022 (Crossref abstract): nanosecond protons, 20x range.
- Lanza 2021 (Crossref abstract): >1e6 cycles claims, <20 points, one device; one point per cycle recommended.
- Yi 2016 (Crossref abstract): 1/f^2 -> 1/f, noise peak at G_Q.
- Kwon 2010 (Europe PMC abstract): Pt/TiO2/Pt, Magneli Ti_nO_2n-1, ~130 K.
- Wedig 2016 (PubMed abstract): 2 nm TaOx/HfOx/TiOx, cations mobile, TaO2, amorphous carbon layer.
- Waser 2009, Valov 2011 (abstracts): taxonomy and ECM content as stated.
- Li 2015 (PMC full text): Table 2 has 20 systems; 3 kOhm series resistor, jump to ~20 G0 without limit; 2 s vs 0.2 s pulse interval; current sweep gives more levels; G0 = 77.5 uS.

## Changed
1. Rao 2023: the device is a HfO2/Al2O3 bilayer with Pt bottom and Ti/Ta top electrode (not a Ta-oxide device). Fixed in the takeaway, the source block and the table row (first-column note). The statements "every reading within 1 uS of target" and ">1e6 cycles on all devices" are not in the preprint: wrapped in \unverified; the preprint says 0.4 uA (= 2 uS) fluctuation over 1000 s. notes/D3.json key_numbers adjusted.
2. Li 2015: half-integer steps are not "mostly in oxygen-vacancy filaments"; Table 2 lists them in both cation (Ag/SiO2, Cu/HfOx, ...) and vacancy (Pt/HfO2/Pt, ...) cells. Text corrected.
3. Lee 2011: "the cycle count is on a single device" is not in the abstract: wrapped in \unverified; the Q&A reworded.
4. Wuttig and Yamada 2007 bonding sentence (not opened): wrapped in \unverified. "other reduced phases" in the open debates wrapped in \unverified (the source of the Ti2O3 claim was never opened).
5. Lanza 2022: invented summary of contents replaced by what the title supports.
6. Fig. 1.1 caption: LRS values 2.1-3.4 kOhm after set (reset panels 1.4-2.1 before reset).
7. Fig. 1.2 (Torok) was cropped and cut off at the bottom (axis labels missing); re-cropped from the arXiv PDF, now complete.
8. Estimate 2: "fiftyfold" replaced by the arithmetic 100/1100 = 0.091 vs 1.96e-3, i.e. 46-fold.
9. Talk sentence: "within about a tenth of a microsecond" -> "0.1 to 1 microsecond" (t50 grows from 0.12 to 1.05 us with readout voltage, LAB_CONTEXT).
10. Q&A on the 9 V pulse: "Very likely" -> "Probably", with the note that 9 V is far above the +-4 V of Csontos et al.

## Lab link and arithmetic (all redone, agree with LAB_CONTEXT)
V_set 2.79(9) V, V_reset 0.29(3) V, T_IMT 60.7 C, t50 0.12(3) us, 333 ns / ~9 V, R5C5 52 kOhm: consistent. G/G0 = 12.9/52 = 0.25; 12.9/0.45 = 29, 12.9/0.13 = 99: correct. 100/51100 = 1.96e-3; 9 V -> 17.6 mV, 0.5 V -> 0.98 mV: correct. Rao range 50-4144 uS = 0.65-53.5 G0: correct.

## Still doubtful
- Rao: published Nature version not opened; endurance and read-accuracy claims unverified.
- Lee 2011 device count; Wuttig 2007 bonding; the Ti2O3 versus Magneli debate; Lanza 2022 content.
- The comparison "VO2 HRS/LRS ~1e2" is a rough ratio from DC loop numbers (52 kOhm / 0.13-0.45 kOhm = 115-400); R(T) gives 3 decades.
- "Examiners' circle" for the Csontos cells assumes the Halbritter (BME) group is the audience; the paper has a BME co-author.
- Csontos 3.9 ps is the raw oscilloscope sampling; the 1000x comparison with our 10 ns per point is fair only for that.
- Several abstracts only (not full text): Waser, Valov, Kwon, Wedig, Fuller, Onen, Jung, Lee, Lanza, Yi 2016.

## Doubts raised in proofreading
- "cells of the examiners' circle" (takeaway): wording only; LAB_CONTEXT.md says the examiners are the group that built the exercise, and Csontos et al. 2023 has co-authors from that group (Halbritter). Text left.
- Table: VCM R_HRS/R_LRS approx 5-15 (Csontos): derived from R_LRS approx 2 kOhm and R_HRS 10-30 kOhm (Csontos p. 3, local PDF). Consistent; text left.
