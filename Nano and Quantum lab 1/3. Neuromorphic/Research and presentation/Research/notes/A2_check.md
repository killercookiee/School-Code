# A2 check (independent)

Build: check_chapter.sh A2 -> CHAPTER OK (12 pages, tables/boxes/figures look intact).

## References
All 19 .bib DOIs re-run through doi2bib.py: title, first author, year, journal, volume, pages identical. All \source labels match their entries. (chua2014if and yi2018biological are in the .bib but not cited; harmless.)

## Claims checked against the source (local PDF unless noted)
- Kim 2020: Ron 19.5 k, Roff 150 k, Vt+ 0.7 / Vt- -0.8 V (p.2); 10 uF capacitor, triangular pulse (p.1); RM = 53 k, V0 = 0.4 and 1 V, end state Ron (p.2); pinched-hysteresis quote (p.1). OK.
- Driscoll 2009: 340 K, 50 V 5 s ramp, five 50 V 1 s pulses, 0.5 % steps, memory > hours, sol-gel on sapphire, 10^4 (p.2-3). OK.
- Yi 2025: Fig.1 (50x50 nm VO2, ~1 V/s sweep, TaOy/Ta2O5), Tc 340 K, dT 43 K, rch 36 nm, Lch 50 nm (Table 1, p.9-10), equations (1)-(2), isolated 1D device cannot oscillate and Pearson-Anson/Hopf (p.1, 6), S/lambda types (p.3), Brown et al. remark (p.6), OTS mention (p.2). OK.
- Kumar 2017 NbO2: ~400 K Poole-Frenkel, ~1000 K Mott, TMIT 1000-1100 K, 290 nm thermoreflectance resolution (p.2), "temperature is the state variable for both", uniform under current source / filament under voltage source (p.2), sub-100 nm TiN plug, NDR-1 single-valued, NDR-2 rectangular hysteresis (p.2). OK.
- Kumar 2022 review: order of complexity definitions, chaos 3rd, hyperchaos 4th, integrate-and-fire 1st, periodic action potential 2nd, oscillation >= 2nd, volatile=neurons, non-volatile=synapses (pp.3-4, 6). OK.
- Posa 2023 abstract: "purely thermal or electronic effects fail ...", V-shaped electrode. OK.
- Di Ventra 2009: thermistor, VO2 films, no-energy-discharge property, capacitive energy storage remark. OK.
- Vongehr 2015, Abraham 2018 (quotes, Intel author), Chua 2011 and 2013 abstracts (OpenAlex). OK.
- Pickett 2013, Kumar 2017 chaotic, Kumar 2020: abstracts via web search (closed access). Consistent with the text.
- Arithmetic redone: Rth = 36 K/0.27 mW = 1.33e5 K/W; C = 0.12 us/1.3e5 = 9e-13 J/K; 1/(2 pi 0.12 us) = 1.33 MHz; P_LRS = 0.30x0.67 = 0.20 mW and 0.23x1.7 = 0.39 mW; 9 V on 51 k = 1.6 mW (6x 0.27); 1.6 mW x 1.3e5 x (1-e^-3) = 198 K; RS limit 2.50 V / 0.58 mA = 4.3 k. All correct. Lab numbers agree with LAB_CONTEXT.md.

## Changed
1. Strukov: the quoted sentence from the abstract could not be confirmed (paywalled); wrapped in \unverified{}.
2. Kumar NbO2 figure caption: said "both curves are single-valued in I"; wrong for NDR-2, which is hysteretic under current drive. Corrected.
3. Takeaway 6: "signature of a channel held at T_IMT" softened to "what ... would show (our interpretation)".

## Figures
Three files exist, legible, match captions (Yi Fig.1: set negative / reset positive, VO2 loop closes at finite V; Kumar Fig.1c; own simulation: set ~2.1 V bias in the plot). Two have CREDITS.json entries; the simulation has \owncredit (own plot, no entry needed). 

## Doubtful
- Strukov, Chua 2011/2013, Pickett, Kumar 2017 chaotic, Kumar 2020 read from abstracts only.
- The simulation script was not re-run; the plot is only an order-of-magnitude illustration (its set voltage 2.1 V vs measured 2.8 V, as the caption admits).
- Rth and C are crude (tau_th taken equal to t50, set power taken as pure Joule heating); the failed 9 V / 333 ns prediction (200 K) shows the lumped model does not hold for fast pulses.
- Kumar 2022 (periodic action potential 2nd order) vs Kumar 2020 (3rd order) are not reconciled by the sources; chapter says so.

## Doubts raised in proofreading

- "Roughly 1 MHz" (takeaways, Q&A) vs 1/(2 pi 0.12 us) = 1.33 MHz: rounding, not an error. But the takeaway attributed the 0.12 us relaxation time to R5C5; per LAB_CONTEXT, t50 = 0.12 us belongs to the supervisor's device 2p2. Fixed: takeaway now says it was measured on device 2p2 (not R5C5) and is taken as the thermal time; the simulation caption marks tau_th = 0.12 us as t50 of device 2p2.
- Kumar 2022 (periodic action potential 2nd order) vs Kumar 2020 (3rd order): a genuine tension between the sources, already stated in the chapter and the open questions. Not an error: left.
