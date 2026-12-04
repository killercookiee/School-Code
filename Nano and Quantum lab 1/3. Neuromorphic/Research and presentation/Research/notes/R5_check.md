# R5 independent check (25 Nov 2026)

## Build and references
- check_chapter.sh R5: CHAPTER OK (15 pages). Only BibTeX warnings: no year for the TI app note.
- All 14 DOI entries re-fetched with doi2bib.py: title, first author, year, journal, volume, pages all match. arXiv 2001.08361 and 2005.14165 match. No entry replaced.
- Non-DOI entries (patent, IEA, Koomey, data sheets, ETHW): patent bibliographic data (US 2,815,488, filed 28 Apr 1954, granted 3 Dec 1957, IBM) confirmed on Google Patents; IEA text confirmed on iea.org; ETHW confirmed (Goto 1954, 4200 parametrons in PC-1). Year added to ETHW entry.
- \source labels match their entries.

## Claims checked against the source (place in source)
1. Koomey: EPRI high case about 8 % of US electricity 2030, about 2 % 2020, world about 1 % (p.12); "no evidence" of explosive national growth (p.3, p.8); Georgia/Virginia, Form 714, NVIDIA funding (pp.2, 8). OK.
2. Andrae: 8/21/51 % in 2030 (Fig. 8, p.138, plot looked at), data centres 3-13 % (Sec. 5), IEA 20000 -> 28000 TWh (Sec. 7); about 1800 citations (OpenAlex: 1776). OK.
3. IEA exec. summary: 1.5 %, 415 TWh (2024), about 945 TWh 2030, one tenth of growth. OK.
4. Brown abstract: 175 billion parameters. OK. Kaplan Eq. 2.2: C_forward = 2N + 2 n_layer n_ctx d_model. OK; arithmetic 10^13/3.5e11 = 29-57 tokens OK.
5. Mehonic: 10^10 neurons, 10^14 synapses, about 20 W. OK.
6. Pouget abstract: 340 K, rutile to monoclinic. OK.
7. Posa 2023: Tc 66.22 C, 7.2 C lower on cooling, ratio >600 (30-100 C), 565 meV, 80 C extrapolation, "neither the pure thermal model nor the pure electronic model", 99.5 nm, 30-50 nm VO2 over 180 nm V2O5, Ti/Au, 30 nm gap, T about 68 C, Zener (alpha about 1). OK.
8. Schmid 2024: 20 ps, <1.7 V, 15 ps, 5 fJ = 4 + 1, 600 ps (Fig. 5, looked at), R_HRS 30 kOhm, 550/250 mV, 40 nm VO2, Au electrodes, 100 GSa/s AWG, prior art >=300 ps / >>1 ns / >=100 fJ, 5-100 fJ brain. OK. Licence CC BY (OpenAlex, PMC).
9. Yi 2018: 23 behaviours, 2 VO2 + 4-5 R,C, HRL, 1.8e14 spikes/J = 5.6 fJ (a simulation projection for neurons <3 um^2), <0.1 pJ target. OK.
10. Maher 2024: IBM first/last author, 3-6 oscillators graph colouring, 10 cycles, "can only approximate the minimum vertex coloring", Max-cut/3SAT up to 9, 13 uW and <1 us are projections (Table 1: this work about 2 kHz, 11500 us, 180 uW/oscillator). Figure looked at: 6 nodes, 4 colours, South America.
11. Aguirre: Table 1 (W/Ta2O5/TaOx/W MLP/MNIST 2 Mb 180 nm), "ADCs are commonly the largest and most power-hungry". OK.
12. Ambrogio: 35 M PCM on 34 tiles, 45 M weights on >140 M PCM on five chips. OK.
13. Le Gallo: 64 cores 256x256, 14 nm, 63.1 TOPS, ResNet/LSTM. OK.
14. Wan: 3 million RRAM, 99.0 % MNIST, 85.7 % CIFAR-10. OK.
15. myDAQ: 16 bit, 200 kS/s, 2 mA, 1 ohm, 500/100 mW, Table 7 +-(0.8 %+3 ohm) on 2 kohm. Siglent: 60 MHz, 150 MSa/s, 14 bit, 20 Vpp <=10 MHz HiZ, Note 1, arb 6 MHz / 6.7 ns, 16.8 ns / 32.6 ns, 4.2 ns. OWON XDS3102A: 100 MHz, 12 bit, <=3.5 ns, 500 MS/s dual, 1 Mohm || 15 pF, 50 ohm only on other models. OK.
16. TI SBAA275A: A, B, C as quoted. OK.
17. von Neumann patent content (subharmonic, phase memory, majority, diode) confirmed from the patent page.
18. Arithmetic redone: R_true(60 C)=1232.42 ohm, 60.35 C; DMM 12.9 ohm / 3.84 = 3.36 K; 0.26 K digit; chord error 0.35 K (max 0.37); 2R/(R+100)=1.996; 9 V -> V_i 4.5 V; 2e-3 * 4.5 = 9 mV; 66.9-60.7=6.2, 66.22-60.7=5.5, 59.02-58.1=0.9; 0.18 dB; 9 V^2/51 kOhm = 1.6 mW.

## Changed
- Takeaway and QA: Koomey "treat only the USA" -> "mainly" (its Appendix C surveys world estimates: a little under 1 % of world electricity in 2018); trust line adjusted.
- Table row on "tens of millions of memristors": Le Gallo's chip has 4 PCM devices per unit cell, so 16.8 M PCM devices (4.2 M weights), not "4.2 M PCM".
- Maher: the chapter said our ~100 kHz oscillator estimate is "in a similar regime" to their kilohertz demonstration. Their Table 1 gives about 2 kHz (R_s 50 kOhm, C_L 11.27 nF), so ours is about 50x faster; text corrected. Added their Table 1 numbers (11500 us, 180 uW/oscillator) and that the single-oscillator trace (Fig. 1d) was taken at 220 K.
- Wrapped in \unverified: the Wigington abstract quotes (not available in Crossref) and "ChatGPT model sizes were not published".
- CREDITS.json: added an entry for the own-work plot pt1000_error_budget.png. Year added to the ETHW bib entry.

## Remains doubtful
- The 45-50 C that the 31 kOhm HRS value "corresponds to" is copied from LAB_CONTEXT; interpolating the two insulating-branch points given there (41.8 kOhm at 33 C, 19.9 kOhm at 55 C) gives about 42-44 C. The conclusion (well below T_IMT) does not change, but check the number against the R(T) data before quoting it.
- Wigington abstract wording and the "NSA author" remark are unverified. Morin full text not read. Huang 2024 review not opened.
- The Andrae figure crop cuts off the chart title (harmless); the 2030 "expected 21 %" was read from the labels and the plotted curve ends.
- Schmid's 600 ps recovery: the last plotted point (617 ps) is slightly below the HRS line; "recovered within 600 ps" is the authors' wording.

## Doubts raised in proofreading

- Section 1.3 item 4 "6.2 K lower" (vs bulk 66.9 C) and Table "5.5 K vs Posa heating" vs takeaway 66.22 C: 66.9 - 60.7 = 6.2 K, 66.22 - 60.7 = 5.5 K, 66.22 - 7.2 = 59.0 C vs 58.1 C = 0.9 K, Posa 0.7 K below bulk. Different references, all consistent with posa2023interplay and LAB_CONTEXT. Unchanged.
