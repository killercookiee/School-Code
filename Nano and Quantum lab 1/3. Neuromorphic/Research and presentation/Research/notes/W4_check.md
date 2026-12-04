# W4 check (independent)

Build: check_chapter.sh W4 prints CHAPTER OK (12 pages, no LaTeX fixes needed).

## References
All 9 DOI entries re-fetched with doi2bib.py: title, first author, year, journal, volume, pages identical (balogh20211, schmid2026voltage, santa2019universal, santa2021noise, nyary2025benchmarking, fehervari2024noise, topalian2015resistance, singh2015proliferation, kumar2025noise). \source labels match. ni2019mydaq (hand entry, no DOI): all quoted data-sheet values re-read in the PDF (16 bit, 200 kS/s, +-10/+-2 V, DC-400 kHz, audio input AC-coupled 1.5 Hz-400 kHz, CMRR 70 dB DC-60 Hz, >10 GOhm). Schmid 2026: open-access licence CC BY of the published version confirmed (papers.py oa); arXiv 2606.01872 has no CC licence, figures come from it, credit line says so.

## Claims checked against the source (all in the local PDF unless stated)
1. Schmid: 100 Hz-50 kHz band, zero-bias subtraction, Delta I/I = Delta G/G = Delta R/R (p.2-3, Methods). OK.
2. Schmid: HRS ~1e-4, independent of base temperature while R changes x2 (p.3-4, Fig. 2b). OK.
3. Schmid: HRS relative increase 3.24 (R change 0.37); LRS 25 (R change 14) (p.2). OK.
4. Schmid: exponents -0.82 and -12 (p.5); 5x5x40 nm cells; Landau transition probabilities (p.3). OK.
5. Schmid: Vset (Vreset) spread 1 % (2 %) <-> 2 % (4 %) p-p <-> 8e-4 (1e-3); "lower bound" (p.7). OK.
6. Schmid: 40 nm VO2 on 180 nm V2O5, 400 C 4.5 h, Ti 10/Pt 50 nm; 33220A, DLPCA-200, PXI-5922; Rs 380 (DC, Fig.1b) and 440 ohm (noise, Fig.1d) (Methods). OK.
7. Schmid Fig. 1/2 read as images: HRS noise ~2e-4 rising to ~7e-4 at 1.2 V (x4); Fig. 2: floor ~4e-5, 300 K curve up to ~2.5e-4 at ~2.85 V (x6), R ~40 kOhm. OK.
8. Santa 2019 (PDF): 2.5 Hz sweep, Rs 50-1050 ohm, LI-75A x2 cross-correlation, PCI-5922 1 MS/s 22 bit, 100 Hz-500 kHz, Faraday cage, <=100 uA, gamma -1.17+-0.07 and -1.12+-0.12, CNR 0.0017/0.0029, crossover 378 ohm, seven decades -> factor <3. OK.
9. Santa 2021 (PMC7899176, open page): DLPCA-200, PCI-5922 22 bit 500 kS/s, 100 Hz-50 kHz, crossovers 1.5 kOhm Nb2O5 / 2.5 kOhm Ta2O5 / 400 ohm Ag2S, factors 14 (Nb) and 31 (Ta), >20 junctions. OK.
10. Balogh 2021: gamma 1.12+-0.12, V^2 slope over 100 Hz-500 kHz, Delta d = 0.05 nm graphene, cross-correlation, Hooge form, voltage-driven noise as precursor (p.2, 6, 10). OK except the "10 nm" statement (see changes).
11. Nyary 2025: 476 ms plateaus, 262 ms FFT window, 2 uS resolution of 11-bit crossbar, Delta G/G < Delta Gref/8G, order-of-magnitude spread, voltage-boosted region, denoised state. OK.
12. Topalian 2015: 100 nm on sapphire, 10 x 100 um, factor ~2000 between 50-70 C, ~7 C hysteresis, tau > 1000 s, car battery, gamma ~1.1, exponents -2.6 / +2.6, Hooge 1.3e-4 and 3.8e-2, PTR model. OK.
13. Singh 2015: Tc 342/333 K, Ea 0.30+-0.03 eV, 1.234/12.3433/123.433 Hz, 3f seen, 2f absent. OK.
14. Kumar 2025: 512 points/s, Gaussian at 0.5 V, RTN near V1 with ~4 decades rise, anomalous RTN at V2 = 1.5 V with up to 2 decades, time-lag plots; Fig. 2 image read: axis 0.01-4 Hz. OK.
15. Fehervari 2024: band 10 Hz-250 kHz, G^-3/2 and G^-1.13 (SiOx), Pconv 1.5 % -> peak at 13.8 %. OK.
16. Own-data claims re-derived from raw files: Form1.cs 10 kS/s, 20 samples/point (file headers), 150 ms interval; floor 195 uV rms (script re-run, n = 400); loop 1 jump 45.3 -> 33.2 kOhm at bias 1.878 V (drive 1.95 -> 2.00), current 41 -> 57 uA, return at drive 2.70 V / bias 2.56 V to 39.8 kOhm, 14 points, 2.2 s. OK.

## Lab link and arithmetic (all redone, all correct)
I = 0.3/54.17k = 5.5 uA; LSB 20/65536 = 305 uV, /sqrt12 = 88 uV, 195/88 = 2.2; 305 uV/2170 = 141 nA (2.6 %); 61 uV -> 28 nA; 195 uV/11.5 mV = 1.7e-2; 1e-4*5.5 uA = 0.55 nA = 1.2 uV; 195/1.2 = 162 (text 170), 305/1.2 = 254 (260); Johnson sqrt(4kT*2083*49900) = 1.30 uV (series loop gives 4kT(Rs||R), checked); dlnR/dT = ln(41.8/19.9)/22 = 3.4 %/K; 1e-4/0.034 = 2.9 mK; 1e6 V/A: 5.5 V DC, 0.55 mV = 9 LSB on +-2 V; near set 195/(150-195 mV) = 1.0-1.3e-3, ratios 1.3-5. V_set numbers agree with LAB_CONTEXT and chapter E3 (-69 mV/loop, 0.9 %).

## Changes made
- Takeaway 2 and the Kumar/QA sentences: "order of magnitude" rise of the precursor replaced by the factors the figures show (4 in Fig. 1, ~6 in Fig. 2, almost 10 at the lowest base temperature, as the paper says). The chapter itself gave 4.2 elsewhere.
- Balogh paragraph: "below about 10 nm the bulk picture breaks down" was not in the source; reworded to what Balogh says (nanometre-scale devices, Lorentzian on 1/f background).
- Fig. 2 caption: "steps over about 15 K show the film switches in patches" is not what the paper says; replaced by the paper's attribution (distribution of T_IMT, among other causes).
- Kumar: first NDR is at V1 (trace shown at 1.2 V; V1 ~1.25 V read from Fig. 2c), not "1.2 V".
- Loop-1 two-level event: added that a needle-contact event cannot be excluded.
- CREDITS.json: added entry for the own figure W4_own_noise_floor.png.

## Still doubtful
- The loop-1 event is a single event; "single metallic domain" is a guess, a contact artefact is possible.
- The myDAQ floor comes from a 7-point quadratic residual (corrected for the fit degrees of freedom); the mains-pickup reason stays \unverified.
- Table band "0.3-250 Hz, sparse": points are 0.157 s apart (aliasing possible), the 2 ms window gives 250 Hz; this band is only indicative.
- Fig.-read values (4e-5, 2.5e-4, 40 kOhm, 2.85 V, V1) are read from images, +-20 %.
- Schmid 2026 is brand new (arXiv Jun 2026); the "factor 4.2" and figure values come from the arXiv version, not the published one; no independent replication.
- Comparison of the Fig. 2 device with R5C5 uses V_Drive vs our bias (difference ~0.03 V, negligible).
