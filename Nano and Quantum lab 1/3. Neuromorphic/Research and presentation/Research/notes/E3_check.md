# E3 independent check (25 Nov 2026)

Build: check_chapter.sh E3 prints CHAPTER OK (13 pages incl. bibliography; chapter body about 10).

## References
All 15 DOIs and the arXiv id re-fetched with doi2bib.py; title, authors, year, journal, volume, pages identical to the .bib. \source labels match. No entry removed.

## Claims checked against the source (local PDF text, or OpenAlex/PubMed abstract)
- Cheng 2021: 5,020 ohm +-30 (p.2 text, Fig 1E); Vth histogram 0.340-0.346 V (Fig 1D, read from image); sigma ratio 1.286 (p.4); T_IMT ~335 K device (p.2); 150 nm VO2 / SiO2 cap / FIB / Pt (p.2). Fixed "More than 150" to "At least 150" loops.
- D'Anna 2026: 0.26 mA sub-threshold, memory ~1000 s (p.3-4); 4 mA, stochastic below ~200 cycles, deterministic after ~1000 (p.4-6). Corrected sample description: two 5x5 um2 devices, one with central region Ga-irradiated, one pristine (not a "FIB defect line to guide the filament"); data shown are from the irradiated one.
- Parihar 2018: 10 nm VO2 on TiO2, Pd/Au, 200 uA, >10 devices, 300+ cycles, ~10x thermal-only CV, EP distributions, sigma_t<5 (p.5-6); Fig 5 read: IQR +-0.05 V, whiskers +-0.17..0.19 V, outliers to 0.25 V -> changed "about +-0.2" to +-0.18 (three places). OU process applies to the insulating-phase drift, not the "discharge": reworded.
- Yi 2018: 576 devices, 98-100 % yield, CV 7-13 %, >26.6 M cycles, 82.5 uA, 5-50 uApp, ISI median 29.3 us, thresholds 0.4-1.3 V: all confirmed.
- Bhar 2020: 1x2 um2, ~5 V, 200 mV below oscillation, ~25 kHz, 5 kHz suppressed, 50/100 mV vowels: confirmed.
- Jiang 2017: 120 kohm, 0.4-0.9 V, ~130 us delay, relaxes in 100 us, 76 M bits, all 15 NIST: confirmed.
- Kim 2021: 5x5 um2 NbOx, 2 kohm, 1.65 V 34 us, >=40 kb/s, 130 Mb, 300-390 K, 1070 K model temperature: confirmed.
- Woo 2022: 20 sweeps 1.5-2.5 V, >10^6 endurance, V_O ~5.23 V, 150 us / 800 us, 500 samples (p.3). Corrected: logic is a simulation with fitted sigmoid; full adder and factorisation are only "suggested" (half adder, 2-bit multiplier shown); sigmoid width read from Fig 2b is ~0.4 V (was 0.3).
- Camsari 2017 (32-bit adder, 2^33, 10 ps-1 ns, 40-60 kT, 4-bit multiplier), Chowdhury 2023 (2 fJ, 10X vs TPU/GPU, 20 W, kT/C, ns fluctuations), Fehervari 2024 (1.5 %, 13.8 %, 40-50 %, G^-3/2, 1.13, 10 Hz-250 kHz, sizes 60-300), Dutta 2021 (1.3e7, 5x, 0.5 % jitter), Dalgaty 2021 (16,384, 96.3 %, 130 nm, normal distribution), Cai 2020 (>4 orders, 60x60 in 128x64): confirmed. Cai: added that an extra memristor row injects tunable RTN.
- del Valle 2022 and Borders 2019: only abstracts (OpenAlex; PubMed via search) read; statements match (945, eight p-bits).

## Lab link (LAB_CONTEXT, lab report main.tex, raw data)
Recomputed: mean 2.785 V, s 0.0915 V (3.3 %), slope -0.0691 V/loop, residual scatter 0.0248 V, chi2 95 % CI of sigma 52-341 mV, P = 0.175/0.522/0.897, 10-90 width 233 mV and 64 mV, n=13/51: all correct.
ERROR found and fixed: the quantisation estimate assumed 50 mV steps for all four loops. Raw data header: loop 1 used 0-4 V, 50 mV; loops 2-4 (3-cycle file) used 0-3.5 V, 20 mV. New figures: 14 mV (loop 1), ~5 mV (loops 2-4), 8 mV rms; remaining noise sqrt(25^2-8^2)=24 mV (0.9 %). Loop time: measured 0.157 s/point, 25 s (loop 1) and ~55 s (3-cycle loops); 50 loops = 20 or 46 min. Takeaway, ourlab box and the QA updated consistently.

## Figures
parihar2018_fig5.png, woo2022_fig2.png, E3_vset_sigmoid.png exist, legible, match captions; the two paper figures have CREDITS.json entries and credit lines, own plot has \owncredit.

## Still doubtful
- Cheng's "+-30 ohm variance" is the paper's own wording (a spread, not a statistical variance); Cheng's 1.286 conductivity ratio is a band-gap estimate.
- Cheng/Parihar thresholds are for different geometries; comparison with our <1 % is order-of-magnitude only.
- D'Anna is an unreviewed preprint; pristine-device results (supplement) not read.
- Borders and del Valle: abstract level only. Dutta/Cai advantage factors are simulation-based projections.
- Four loops cannot separate drift from noise; loop 1 read with a coarser step biases it low by ~half a step.
- Chapter is about 10 pages plus bibliography (longer than 4-8 target; not shortened by instruction).

## Doubts raised in proofreading (25 Nov)
- Fig. caption "+-0.09 V from four loops" vs the text's s = 0.091 V; table compares Parihar's IQR with our s.d. Real (different quantities, not like for like). Caption now says "our standard deviation of 0.09 V" and adds that a Gaussian IQR half-width is about 0.67 sigma; lab table cell labelled "s.d. 91 mV". Numbers unchanged (sample s.d. of 2.896, 2.797, 2.775, 2.673 V = 0.0915 V; 2.79(9) vs mu = 2.785 is rounding).
- Parihar box +-0.05 V / whiskers +-0.18 V / outliers to 0.25 V read off Fig. 5B: consistent between takeaway, source paragraph and caption; the like-for-like issue is handled by the item above.
- Q&A "thermal noise near the bifurcation point": not an error; the paragraph "Thermal noise versus threshold noise" argues it (Parihar OU model, threshold switch amplifies a small fluctuation near threshold). Left.
