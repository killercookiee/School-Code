# X2 check (independent checker, 25 Nov 2026)

## Build
check_chapter.sh X2 prints CHAPTER OK (10 pages). No LaTeX problems.

## References (7 entries, all read locally in Research/papers/)
- pouget2021basic: doi2bib.py 10.5802/crphys.74 returns the identical entry (Pouget, C. R. Physique 22(1), 37-87, 2021). Abstract p.2 of the PDF: first-order MIT at 340 K. OK.
- ni2019mydaq, owon2023xds3000, siglent2017sdg1000x, tisbaa275rtd, jcgm2008gum, yageo2022rcl: manufacturer or standards documents without DOI; checked the title, year and the quoted numbers in the local PDFs (below). Entries are hand-made and marked "no DOI", as the brief allows.

## Claims checked against the source
- myDAQ Table 1 (p.2): 10 V range, 22.8 mV typical, 38.9 mV maximum. OK. Output 2 mA, 1 Ohm (p.4). OK.
- myDAQ Table 7 (p.9): 2 kOhm range, 1 Ohm resolution, 0.8 % + 3 Ohm, footnote "exclusive of lead wire resistance". OK.
- OWON spec p.1: XDS3102A 12 bit, 100 MHz; p.3: input 1 MOhm +-2 % || 15 pF, 50 Ohm only for other models; p.4: rise time <= 3.5 ns (XDS3102A). OK.
- OWON p.5, DC gain accuracy: **WRONG in the chapter.** The XDS3102A row reads 1 mV: 3 %, 2 mV: 2 %, >= 5 mV: 1.5 %. The chapter used 2 % (>= 2 mV/div), which is the row of the XDS3102 without A. Both ranges used (10 and 500 mV/div) are >= 5 mV/div, so the gain term is sqrt2*1.5 %/sqrt3 = 1.2 %, i.e. 63 Ohm (was 84).
- Siglent data sheet p.2-3: 150 MSa/s, 14 bit, 60 MHz (SDG1062X); arbitrary-wave table: 1 uHz to 6 MHz, jitter 6.7 ns pk-pk. OK.
- TI SBAA275A: A = 3.9083e-3, B = -5.775e-7; class B +-(0.3+0.005|T|); two-wire lead resistance "cannot be separated". OK.
- Yageo RC_L p.3: four-digit marking on 0805 = 1 % / 0.5 % parts; p.4: 0805 TCR +-100 ppm/K for 10 Ohm < R <= 10 MOhm. OK.
- GUM: 4.3.2 Note [2(n-1)]^-1/2 (41 % for n=4); 7.2.6 two significant digits; 4.3.7 rectangular a/sqrt3. OK. (GUM 7.2.2 note advises against the +- format without saying it is u_c; the chapter says "standard uncertainty" each time.)
- Pouget abstract: T_MI = 340 K (= 66.85 C). OK.

## Arithmetic redone
R/RS = 5169.4/2170 = 2.3822; 5041/2.3822 = 2116 Ohm (2.5 % below 2170); 2000*2.3822 = 4764; 2Z0(1/eta-1) = 1.8 Ohm; amplification 3.38/2.38 = 1.42; u(R) gain mismatch 23 Ohm; CVD 1232.42 Ohm and 60.35 C; DMM bound 12.9 Ohm = 3.35 K; tau <= 17 s; 1/24 and 2/24; 68 C in F = 154.4 and 140.7; kelvin ratio 0.981; 54.3k/59.4 = 914; worst case 60.39+3.35+0.6+1.4 = 65.7 C; 66.85-60.39 = 6.5 K. All reproduced. The script x2_budgets.py was rerun (output in analysis/X2/x2_output.txt) and agrees with the chapter after the changes below.

## Changes made
1. OWON gain accuracy 2 % -> 1.5 % (XDS3102A, >= 5 mV/div). Propagated: gain term 84 -> 63 Ohm, combined pulsed uncertainty 105 -> 89 Ohm, R_pulsed = 5.04 +- 0.09 kOhm (was 0.11), DC-pulsed gap 1.2 sigma -> 1.4 sigma (takeaway, source block, budget table, result line, summary table, ourlab (ii), Q&A, notes/X2.json, script x2_budgets.py and figure x2_vset_pulsed.png panel b regenerated).
2. "RS = 2.000 kOhm nominal: DC 4.76 kOhm is 5.8 % below pulsed, 2.7 sigma" -> 5.5 % below (4764 vs 5041), 3.0 sigma with the new budget.
3. Talk sentence said "7 K below bulk even in the worst case": wrong, the worst case (all terms in one direction) is 65.7 C, about 1 K below 66.85 C. Reworded.

## Lab link
Figures agree with LAB_CONTEXT: R = 5.17 kOhm, V_set 2.79+-0.09 V (2.90 -> 2.67), V_reset 0.29-0.30 V, T_IMT 60.7/58.1 C raw, hysteresis 2.7 K, 54 kOhm -> 60 Ohm, eta 0.98, t50 0.12 us, 5 V shot (22 kOhm for ~30 ns, then 10.7 kOhm, 6 kOhm). Hysteresis 2.68 K and the 60.74/58.06 C values equal the context table.

## Figures
Both included PNGs exist, are legible, show what the captions say (panel b regenerated with u_c = 89 Ohm). Both carry \owncredit and have CREDITS.json entries.

## Still doubtful (do not rely on)
- Handheld meter accuracy, Pt1000 class, terminator tolerance, lead resistance: assumptions, labelled as such in the chapter. The "3 % meter scale error" is a hypothesis only.
- The sign of the sensor-gradient bias is an inference from geometry.
- The V_set drift (p = 0.08) is only suggestive; four loops, the first from a different file.
- The chapter's own raw-data numbers (V_set per loop, t50 variants, 5 V shot samples) were compared with the script output, not re-extracted from the raw files a second time.
- "12-bit" ADC: the scope has 12-bit resolution in the data sheet, while effective resolution in 8 bit vs 12 bit mode of the scope used was not checked.
