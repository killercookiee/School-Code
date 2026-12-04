# F3 check (independent)

## Build
check_chapter.sh F3: CHAPTER OK before and after edits (14 pages).

## References
All 29 .bib entries re-fetched with doi2bib.py (25 DOIs, 4 arXiv ids): every field (title, authors, year, journal, volume, pages) identical to the Crossref/arXiv record. dwave2026system (manufacturer data sheet, no DOI) read: "Average power 12.5 kW", "Coolant 15 kW (4.3 refrigeration tons)". \source labels match the entries.

## Claims checked against the source (local PDF text or abstract page)
- Maher 2024 (PDF): abstract "up to nine", "stability within 25 oscillation cycles"; graph colouring within 10 cycles; Max-cut within 15 cycles (13 for eta>0.4); graph C "over 62 %", nine-oscillator graph "exceeding 42 %"; Max-3SAT "up to 75 % ... six coupled oscillators", "within 23 cycles"; Table 1: 9 nodes, 11,500 us, ~2 kHz, <=0.75, 180 uW/osc; projected >64, ~1 us, ~30,000 kHz, >0.9, 13 uW; "quadratic increase" of couplers; coupling >= ~1 % of net capacitance; decaying noise / SHIL annealing gave no improvement; graphs mostly planar; "assumes nearly identical oscillators".  HfO2/SiO2/Si shown in Fig. 2.
- Dutta 2021 (PDF): 100 nm two-terminal VO2 + NMOS, 8-node Mobius ladder, ~20 uW/osc simulated, 87 MHz at 100 nodes, 1.3e7 solutions/s/W, "operate at room temperature"; 25 kW D-Wave cooling quoted by them.
- Hamerly 2019 (PDF abstract): exp(-a N^2) vs exp(-a N), >50 vertices, several orders of magnitude, D-Wave wins degree-3 Max-cut.
- Mohseni 2022 (PDF): T_sol ~ exp(c sqrt N); D-Wave better fitted by exp(cN); "no evidence of an unqualified quantum speedup"; deceptive cluster loops constant-factor; no QAOA N>50; best SK/MaxCut machines digital (RBM, TBM); Fig. 4 labels.
- King 2025 (PDF): 12 mK set point, 5627 (Pegasus) / 1222 (Zephyr) qubits, "millions of years on Frontier". King 2023 (PDF): 5374 spins, 12 mK, QPU2 12-21 mK, Kibble-Zurek, scaling-advantage wording.
- Munoz-Bauza & Lidar (PDF): >1300 logical qubits, degree 5, PT-ICM, gap >=1.0 %, "elusive".
- Schmid 2024 (PDF): 20 ps, <1.7 V, 15 ps incubation, few fJ, 100s of ps metal-to-insulator.
- Wang & Roychowdhury (PDF): Lyapunov function with SHIL, noise + SHIL on/off, CMOS prototypes.
- Web abstracts: Pawlowski (simulated bifurcation, small instances, no clear advantage); King comment (did not attempt most complex geometry etc., "narrows"); Tindall (belief-propagation tensor networks, 2D/3D, hundreds of qubits); Ronnow (503 qubits, no evidence of speedup); Denchev (PDF: 945 variables, ~10^8 vs SA, QMC, other heuristics comparable); Harrigan (23 qubits, native vs compiled); Ebadi (289, superlinear, vs simulated annealing); Farhi 2014 (0.6924); Lucas (21 Karp, at most cubic); Goto (2000-node, 0.5 ms, ~10x faster than CIM); Honjo (100,512 pulses); Inagaki (2000-spin, beats SA); Kadowaki (much larger probability than thermal).
- Lab link: LAB_CONTEXT numbers (2.79, 0.29, 0.09, 0.67 mA, 31 kOhm, 2.90->2.67 V, 30 ns delay, <=10 ns, t50 0.12 us, 4.3 kOhm, 100 kHz) all agree. Arithmetic redone: 4*31/41 = 3.02 V; (4-0.29)/10k = 0.371 mA; (2.79-0.29)/(0.67-0.09) = 4.31 kOhm; (4-2.79)/10k = 0.121 mA, mean ~0.245 mA, P ~ 1 mW; 25 x 10 us x 1 mW = 0.25 uJ; 1/1.3e7 = 77 nJ; 1/0.15 us = 6.7 MHz. All correct.
- Power figure: 12.5 kW / 5627 = 2.2 W; other bars match Maher Table 1 / Dutta.

## Changed
1. "12.5 kW plus 15 kW coolant load" (takeaways, table): the 15 kW is facility cooling capacity (heat removal), not extra electrical power. Reworded.
2. Maher temperature: the main text shows a single oscillator at 220 K (Fig. 1d) and says low-temperature operation is motivated in the SI. The chapter said "room-temperature" for oscillator machines generally. Takeaway 6, table row and the talk sentence now attribute room-temperature operation to Dutta only.
3. Johnson 2011 sentence (not opened): wrapped in \unverified{}.
4. Tindall: "state-of-the-art accuracy" -> "competitive with leading methods" (as the abstract summary reads).
5. Figures mohseni_fig4_tts.png and mohseni_fig1d_landscape.png: cropped away the cut-off caption text at the bottom of the page crop. All 4 figures exist, are legible, match captions, have credit lines and CREDITS.json entries.

## Still doubtful
- Network temperature of Maher's experiments (SI not read).
- Johnson 2011, Farhi 2001, McMahon 2016, Yamamoto 2017, Albash 2018 descriptions rest on abstracts/not opened.
- Dutta large-network numbers are simulations (peer-reviewed version vs the preprint read may differ).
- The D-Wave data sheet is marked "Confidential" in its header though publicly hosted; power is a nominal spec.
- Dispute King 2025 vs Tindall/D-Wave comment and Munoz-Bauza vs Pawlowski is unresolved; Pawlowski is a preprint.
- Our 1 mW/oscillator and ~100 kHz are design estimates, not measurements.

## Doubts raised in proofreading (25 Nov)
- Maher "settled within 25 oscillation cycles" vs 10/15/23 cycles in the source paragraph: not an error. The abstract says "stability within 25 oscillation cycles" (conclusion: "less than 25"); 10, 15 (13 for eta > 0.4) and 23 are the per-problem values below that bound. Left.
- "up to 75 % (Max-3SAT, 6 nodes)": the paper says "up to 75% in the case of six coupled oscillators" (F1). Takeaway correct; source paragraph just less detailed. Left.
- D-Wave 15 kW cooling capacity vs Cilasun's "15 kW (cryogenic cooling only)": both verified (data sheet "Coolant 15 kW"; Cilasun PDF); the chapter already states the difference. Left.
- No edits to F3.
