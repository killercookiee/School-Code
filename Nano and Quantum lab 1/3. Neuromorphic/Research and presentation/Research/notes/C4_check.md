# C4 check (independent)

Build: check_chapter.sh C4 prints CHAPTER OK (12 pages). Built PDF pages inspected: no broken tables or margin overruns.

## References (doi2bib.py re-run on every DOI / arXiv id)
All 18 entries match Crossref/arXiv (title, first author, year, journal, volume, pages). The only defect: the hand-made ETHW entry had an empty year; added year = 2025. Hoppensteadt-Izhikevich is PRL 82, 2983 (1999); the review's Table 2 lists it as 2000, the chapter text now says 1999.

## Claims checked against the source (local PDFs, ETHW page)
- Maher 2024: about 2 kHz, 180 uW/osc, 11.5 ms, accuracy <=0.75, projected >64 nodes / ~1 us / ~30 MHz / 13 uW (Table 1, p.9); success up to 75% and 23 cycles for Max-3SAT (p.7, abstract says 25); colouring in 10 cycles, cluster diameters 33.5 / 30.0 deg (p.3-4); Max-cut 13-15 cycles, >62% densest graph, >42% nine nodes, eta<0.4 harder (p.6-7); CC >= ~1% of oscillator capacitance (p.3); <3.5% amplitude variation and off-chip CL to equalise frequencies (p.2); annealing "failed to yield improvements, inconclusive" (p.9); Fig. 1 caption data (220 K, 50 kOhm, 11.27 nF, 100x50x60 nm3). All correct.
- Shukla 2014: 48.43 / 37.27 kHz, 38 / 47 kOhm, 680 pF, 22.95 kHz, narrowing, 1.15 nF injection, 1 MHz, 18 C (p.3-5). Correct.
- Delacour 2021: Rc<10k in phase, >40k out of phase, 10-40k coexist, 60 oscillators (p.1, 4). Correct, but the thresholds are quoted there from Corti et al. 2018 (ICRC), not from corti2020scaled; wording fixed.
- Parihar 2014 (abstract: anti-phase for C, in-phase for R, bistable, D-R), Parihar 2017 (10 nm VO2 on TiO2, up to five vertices coloured optimally, eigenvector link). Correct.
- Dutta 2021 preprint: eight oscillators, Mobius ladder, 500 -> 87 MHz, 1.3e7 solutions/s/W, 5x mem-HNN, FHIL/SHIL phase statistics. Correct. It also reports an experimental annealing gain (30% -> 96% success, over 600 cycles), which the chapter had wrongly placed on the "simulation only" side; fixed.
- Corti 2021: 95% vs 97% MNIST, 20 uW at 3 MHz, 0.6 and 3.4 uJ, CPU 20 uJ (Table 2 lists 3.4 uJ for the whole ONN; note added). Correct.
- Nunez 2021: patent 2,815,488, ">order of magnitude" vs CMOS ring oscillators (Csaba and Porod), inverting/non-inverting weights. Correct.
- Todri-Sanial 2024: Table 2 (1968 ring oscillators 2022, 560 in 2021, 400 analog differential, 9600 analog LC 1959, relaxation 3-16), Kuramoto limits (p.~12). Correct.
- Wang-Roychowdhury: Lyapunov function ~ Ising Hamiltonian, Karp's 21. Correct. Dutta 2019: 4-oscillator ring, 1T1R, gaits. Correct.
- ETHW parametron: 1954 Goto, Univ. Tokyo, half drive frequency, two phases pi apart, PC-1 1958 with 4200 parametrons, 10-30 kHz. Correct. (The review quotes up to 9600 parametrons in machines of the early 1960s; different statement.)
- Manual caption "South Africa" confirmed on p.6 of the manual; map is South America.

## Lab arithmetic (redone)
tau_H = 8.0 us, V_H = 3.20 V, t_charge = 15.7 us, t_dis = 0.80 us, f = 60.6 kHz; 1/2 C(Vset^2 - Vreset^2) = 3.85 nJ; supply energy 14.0 nJ (re-ran the simulation script: 14.0 nJ, 0.85 mW, 60.7 kHz); drift 18.2 -> 13.6 us, +32% frequency at 4 V, +17% at 5 V; 8% drift of Vset (2.90 -> 2.67); report's 11 us / 90 kHz. All agree with LAB_CONTEXT and the report. Simulation re-run: 20 pF no lock; 100 pF locks at 250 deg; 500 pF at 201 deg, 46.8 kHz.

## Changes made
1. Takeaway 1: the 10/40 kOhm thresholds are simulation results quoted from earlier IBM measurements; Corti 2020 cited only for reversible phase switching.
2. Hoppensteadt-Izhikevich: year 1999; removed the unsupported "with Kuramoto's model, associative memory"; now says Hopfield-like attractor networks for pattern recognition (as in the review); gradient-flow statement now says "for identical omega_i".
3. Fig. 1 caption: period 0.58 ms (read from the plot), upper voltage 2.75 V.
4. Delacour block: "as Corti et al." now says the earlier 2018 work.
5. Open question (i) on annealing: Dutta's 8-node preprint shows a gain (30% -> 96%); Maher found none.
6. Corti 2021: Table 2 total 3.4 uJ; network is VGG-13-inspired.
7. Ourlab: detuning stated as 5% in R_S but 7% in frequency; "six times" became "about four times"; 100 pF locks at 250 deg, "roughly anti-phase" rather than exact anti-phase.
8. Fig. 4 file: cropped off a stray line of the original caption at the bottom.
9. ethw bib entry: year added.

## Still doubtful
- Corti 2020 (SSE), Csaba-Porod 2020, Raychowdhury 2019, Avedillo 2023: abstract only; Wigington 1959 and Hoppensteadt-Izhikevich 1999 not opened. Statements resting on them are limited to the abstract level.
- Dutta 2021: preprint read, not the journal version; whether the Max-cut run is hardware or simulation is ambiguous in the preprint ("in silico" in the abstract).
- Shukla: "locked frequency is lower because the coupling capacitor adds to the load" is an interpretation (effective-capacitance formula in the paper), not a stated measurement.
- Our own pair simulation is a simple piecewise-linear model with one set of assumed R_H = 40 kOhm, R_L = 0.3 kOhm; locking thresholds (20 vs 100 pF) depend on them. The 14 nJ is a supply energy in this model, not a measurement.
- Maher's 180 uW per oscillator: definition not in the main text.

## Doubts raised in proofreading

- (C4/C5) Drift: t_charge 18.2 -> 13.6 us called a 30 % frequency change. With t_dis = 0.80 us, f goes 1/19.0 us = 52.6 kHz -> 1/14.4 us = 69.4 kHz, +32 %, the same (high-low)/low convention as the 7 % detuning (60.7/56.6 kHz); the 25 % is the period change. Not an error, left (talk sentence and Likely question likewise).
- (C4/C5) Maher Fig. 1d period 0.58 ms (C4) vs about 0.6 ms (C5): re-read from the plot, peaks at about 1.55, 2.12, 2.70, 3.27, 3.84 ms -> 0.57-0.58 ms; consistent rounding, not an error, left.
- (C4/C5) Maher "75 %, stable within 23 cycles" vs "settling within 25 cycles": both in the source. Abstract: stability within 25 cycles (all experiments); p.7: Max-3SAT success up to 75 % (six oscillators), within 23 cycles; Max-cut best > 62 %. The C4 takeaway read as if 75 % held for Max-cut too: now "up to 75 % (Max-3SAT; Max-cut above 62 %), settling within 25 cycles (23 for Max-3SAT)". C5 text already correct, left.
- (C4) Fig. 1.1 (Maher Fig. 1) panel labels a, b cut at the top of the image: real. Re-cropped from maher2024cmos.pdf p.2 (right column, figs.py crop at 230 dpi) to the same file name; all four labels visible, caption not included; CREDITS.json entry unchanged and still valid. Layout checked in _build/C4/test.pdf.

Build after the edits: check_chapter.sh printed CHAPTER OK.
