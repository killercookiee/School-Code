# C5 independent check (25 Nov 2026)

## Build
check_chapter.sh C5 builds; CHAPTER OK (14 pages). No LaTeX fix needed. Built pages 1, 9, 10, 11 looked at: table, boxes, equations fine.

## References
All 18 bib entries (17 DOIs + arXiv 2403.02822) re-fetched with doi2bib.py: title, first author, year, journal, volume, number, pages identical. None wrong. \source labels match authors/year/journal.

## Claims checked against the source (full text read unless noted)
- Maher 2024 Nat Commun (PDF): Table 1 (9 nodes, 11,500 us, ~2 kHz, 180 uW/osc; projected >64, ~1 us, 13 uW); stable within 25 cycles (abstract), 23 (Max-3SAT, p.7), 15/13 (Max-cut), 10 (colouring); 62 % graph C, >42 % 9 nodes, 75 % Max-3SAT (p.7, Fig. 6/8); eta>0.4 and spectral-radius argument (p.6-7); planar / polynomial-time remark (p.7); Fig.1d 220 K, Rs 50 k, CL 11.27 nF; 3.5 % amplitude; cluster diameters 33.5/30.0 deg; 1 % capacitance rule; annealing gave no improvement (Discussion); unbalanced degrees 2-4 (graph F). Fig. 1b thresholds about 2.6 V / 0.5 V read from the figure; period about 0.58 ms read from Fig. 1d.
- Maher 2024 arXiv: IMT 58 C, 6 C hysteresis, 1.5 orders, "typical 68 C"; 10 % transition-voltage spread "at the boundaries of tolerance", choose <5 %; 3.5 % over 250 cycles, seven devices, 5 kHz; HfO2 10 nm, 10 min anneal, grain 38 nm, roughness 2.4 nm, 80 C for 45 min anneal; TEMAV/water/150 C/0.5 A per cycle/420 C in sample (520 set point); resistivity 1.46-3.82e6 and 1.88e4-1.11e5 Ohm um (ratios 2.6 and 5.9, so "factor 2.6 and 6" is right; these are 750 nm crossbars on 1 um SiO2).
- Posa 2021 Nanomaterials: 400 C, 3.0-3.5 h, contrast 44-68, 49 +- 7 C vs 68 +- 6 C.
- COBI (Cilasun 2025): 59 spins, 63x63, 65 nm, 2.4x2.0 mm, +-14 (29 levels), 5.19-5.36 MHz, 8.2-10.0 mW, 100 us sampling, success = 99 % of tabu optimum, time up to 2x lower except WalkSAT 3SAT, energy up to 2 / 5 orders lower, 15 kW and 7 kW, D-Wave no non-planar MIS solutions because of chaining.
- Dutta 2021: 8 PTNOs, 100 nm, VDD 2 V, VGS 0.8 V, Mobius ladder, 10 V pp ramp, 30 % -> 96 % (>600 cycles), 20 uW + 5.51 uW, 500 -> 87 MHz, 1.3e7 sol/s/W, 5x over mem-HNN; "100-760 cycles" = 100 readout + up to 660 anneal.
- Honjo 2021 (Europe PMC full text): 100,512 pulses, 56 FPGAs, 5 km, 593 us vs 0.698 s (~1000x), 785 us vs 725 ms, SA 1200 s exceeds CIM, FPGA size/power O(N^2).
- Goto 2019 (Europe PMC): 2000 nodes, 0.5 ms, about 10x CIM (5 ms), SA 50 ms, 100,000 spins on GPU cluster.
- Aramon, Ahmed, Inagaki, Lucas: abstracts (OpenAlex). Chou 2019: 98 % / 84 % / 4 nodes / 5 cycles. Jiang 2023: 2.3x, 3.1x, 4.10e7, 46x at N=120. Cai 2020: >4 orders. Hamerly 2019 abstract: exp(-aN^2) vs exp(-aN), >50 vertices. Mohseni 2022: "best performing" quote, T ~ e^{c sqrt N}, D-Wave e^{cN}, predictions (MRT, PRIS, CIM3).
- King 2023: only title/5000-qubit read; "deg. 15" for Pegasus not found in the PDF.

## Lab link and arithmetic (all redone, all correct)
T99 = 11.5 ms * 4.605/0.545 = 97 ms; 11.5 ms/2 kHz = 23 cycles; 10 mW/59 = 169 uW; 5.3 MHz/2 kHz = 2650 (text: about 2500, fine); 0.5*1 nF*(2.79^2-0.29^2) = 3.85 nJ; at 60-100 kHz 0.23-0.39 mW; 25/60 kHz = 0.42 ms, 25/100 kHz = 0.25 ms, ratios 27 and 46; 0.23/2.90 = 7.9 %; 1 % of 1 nF = 10 pF; 2^8 = 256 cuts. Numbers agree with LAB_CONTEXT (V_set/V_reset, 52 vs 83-91 kOhm, 4.3 kOhm, T_IMT 60.7 C, 2.90 -> 2.67 V) and with chapter C4 (60 kHz, 100 pF). Eq. (1.3)/(1.4) gradient-flow check by differentiation: correct signs.

## Changed
1. Takeaway: HfO2 interlayer "removed" the spread -> "greatly reduced" (source says greatly reduced).
2. Table: Pegasus "deg. 15" wrapped in \unverified (not in the PDFs read).
3. Synthesis: COBI "first chip result" wrapped in \unverified.
4. Q&A: CIM described as "classical-quantum hybrid" (overselling) -> OPO network with classical measurement-feedback loop, cited Inagaki 2016.
5. ourlab: "lower T_IMT less heating per switch" is our reasoning; wrapped in \unverified.
6. Figure maher_fig6_cuts.png was cropped with half-cut graphs and text bleed; recropped from p.7 of the PDF (graphs C, D, E, G now complete).
7. CREDITS.json: added entry for own_oim_sim.png.

## Remains doubtful
- Honjo/Goto PDFs are not in Research/papers (text read from Europe PMC); fine for facts, but no local copy.
- Maher SI not read: reason for 220 K, run conditions of each Max-cut experiment; the "cooling" explanation in the caution box is flagged \unverified.
- Maher arXiv preprint: not checked whether it was published since.
- Synthesis: "[5] suggests memristive couplings in its outlook" only partly read (the paper does mention resistors/memristors for positive coupling); the combined architecture sentence is the chapter's own inference.
- Mapping of manual "Ref. 6" to [5]: the manual figure is Maher's colouring figure (page 6 of the manual), but the manual says South Africa on p.6 and South America on p.5; the chapter's remark stands.
- Comparison table times are not like for like (stated in caption). Pósa 2021 is described by Maher as a sputtering example; Pósa 2021 itself is oxidation of V, a minor inconsistency in Maher's citation, not checked further.

## Verification of the repair (independent verifier, 25 Nov 2026)

Scope: the C5 repair of 25 Nov (operating temperature of course reference [5]), against `_gaps.json` entry C5 and `notes/C5_repair.md`. Verdict: the repair is sound and answers the gap; four small corrections and one added caveat, no change to its conclusions. Rebuilt: `check_chapter.sh C5` prints CHAPTER OK (17 pages); pages 7, 8 and 13 (new table, new figure, ourlab) were inspected as images and render cleanly.

Confirmed against the sources
- SI (`maher2024cmos_si.pdf`) pp. 3-5: Table S1 values (220-300 K: VTH 2.60/2.15/1.80/1.44/1.12 V, VTL 0.46/0.45/0.40/0.34/0.29 V, f_nat 2.90-4.90 kHz, f_cpl 2.75-4.75 kHz, 5/5/7/3/5 cycles; 320 K no oscillation), the quoted reason ("This motivates our decision to operate at low temperature (220 K)"), Fig. S3b (320 K, one device insulating, one metallic). The script `C5_maher_temperature.py` and the plotted figure match Table S1 exactly.
- Arithmetic: windows 2.14 V and 0.83 V (factor 2.58), slope 18.5 mV/K = 1.65 %/K of VTH(300 K), 2.79/1.12 = 2.49, margins 121/41/35.8 K. All correct.
- Peer-review file pp. 2, 6-9: referee 1 asked for temperature-dependent characteristics; the reply added the 220 K statement to the Fig. 1 caption and Figs. S2-S3; CL >= 10 nF chosen for sampling resolution and parasitics, "not dependent on waiting for each device to return to its initial state". Received 3 Nov 2023 (main paper p. 1).
- Main paper: Fig. 1d at 220 K; "Low temperature operation is further motivated in SI"; 62 % graph C (eta > 0.7), > 42 % with nine oscillators; Zenodo DOI 10.5281/zenodo.10879440 in the Data availability statement. Fig. 1b dashed threshold lines read about 0.5 and 2.6 V, consistent with the 220 K row (the match stays labelled as inference, correctly).
- Zenodo: record API gives licence cc-by-4.0, 45 files (43 waveform .txt + 2 .m). I re-fetched headers of B14 1749 (220.0663/215.5779 K, identical to the extract), B04 2121 (220.0183 K; supply 6 V on 8 channels, 8 per-device resistors 41-45 kOhm, sine at 4070 Hz = SHIL for graph E, f = 2.04 kHz in SI) and C05 2272 (5.5 V supply). The extract file has 43 lines, 13 with the frozen 290.000/288.880 value, as stated.
- File-to-row matches checked against SI Tables S2-S5 for every row of C5:tab:maherT (C: 9 V/40k/Cc 1 nF/CSHIL 0.68/6 V/2x4.15 kHz; D: 50k/0.47 nF; E: 6 V/1.0/1.5 nF/2 V; F: 0.68/0.27 nF/4 V/2x2.92; G: 5.5 V/1.5 nF/2x1.69; A and S5 X/Y/Z; maps by RS/CL/Cc). All consistent. Note E and G share Cc/CSHIL/VSHIL; they are separated by device count, supply and frequency, which the files do give.
- Our data: R(T) file starts at 24.93 C (2026-11-12 13:19); the Task 2 R5C5 file header has no temperature. G2a predicts dVset/dT0 = -2.2 %/K (range -2.0 to -2.6), about -60 mV/K.
- C4, E1, F3 one-line corrections read; consistent with the SI and with C5.

Corrected (minimal edits in `sections/C5_ising_machines.tex`)
1. ourlab "Operating temperature": "[5] gives no T_IMT of its devices" was wrong. SI Fig. S3d is an R(T) of a 100x50x60 nm3 device: heating drop near 340 K, cooling near 330 K (my reading of the plot; no number in the text). The sentence now cites it as consistent with the borrowed 68 C = 341 K, so the 41 K margin at 300 K now rests on [5]'s own device too.
2. Same paragraph: the slope was given without a sign and G2a's prediction as -2 %/K. Now -18.5 mV/K = -1.7 %/K, and G2a -2.2 %/K (range -2.0 to -2.6).
3. Table C5:tab:maherT: the column "SI parameters" showed RS ranges (41-45, 40-48, 40-47 kOhm) that come from the data files; the SI gives 43, 44 and 44 kOhm. The caption now says so. In the temperature-scan row, RS is 30 kOhm at 320 K as well as at 300 K.
4. Caution box: "a workaround for device-to-device variability, not a requirement of the physics" is now marked "our reading", with the SI's own second reason quoted ("a broader range of viable operation modes under large biases").
5. Added caveat after the table: the SI contradicts itself on Fig. S4 (caption: 8-node Moebius ladder; text: seven oscillators). The matched file B09 has 7 devices, which fits the graph-D row.

Still doubtful (left as stated, correctly hedged in the chapter)
- The temperature of graph G (9 nodes, 42 %), graphs D and A and three maps is unknown (frozen header). "Headline Max-cut runs at 220 K" in C4/E1/F3 holds for graph C (and E) only. C5 says this precisely; the one-liners in the other chapters are shorter but not wrong.
- Which sensor sits at the chip (2.5-4.8 K apart) is not documented.
- No BibTeX entry exists for the Zenodo data set (DataCite DOI, doi2bib refused). It is cited through the Data availability statement of maher2024cmos, which is acceptable.
- Why R5C5 has a 2.5 V window at a 36 K margin stays open. Its temperature for the Task 2 loops is inferred from the R(T) start a week later.

## Doubts raised in proofreading

- (C4/C5) Drift: t_charge 18.2 -> 13.6 us called a 30 % frequency change. With t_dis = 0.80 us, f goes 1/19.0 us = 52.6 kHz -> 1/14.4 us = 69.4 kHz, +32 %, the same (high-low)/low convention as the 7 % detuning (60.7/56.6 kHz); the 25 % is the period change. Not an error, left (talk sentence and Likely question likewise).
- (C4/C5) Maher Fig. 1d period 0.58 ms (C4) vs about 0.6 ms (C5): re-read from the plot, peaks at about 1.55, 2.12, 2.70, 3.27, 3.84 ms -> 0.57-0.58 ms; consistent rounding, not an error, left.
- (C4/C5) Maher "75 %, stable within 23 cycles" vs "settling within 25 cycles": both in the source. Abstract: stability within 25 cycles (all experiments); p.7: Max-3SAT success up to 75 % (six oscillators), within 23 cycles; Max-cut best > 62 %. The C4 takeaway read as if 75 % held for Max-cut too: now "up to 75 % (Max-3SAT; Max-cut above 62 %), settling within 25 cycles (23 for Max-3SAT)". C5 text already correct, left.

No edit to the C5 text was needed (C5 not rebuilt).
