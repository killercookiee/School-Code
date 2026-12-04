# E1 independent check (25 Nov 2026)

## Built
check_chapter.sh E1 prints CHAPTER OK (13 pages). Pages viewed as images: tables, boxes and figures render; no overflow.

## References (13 entries)
Every DOI (and arXiv 2204.00276) re-run through doi2bib.py: title, first author, year, journal, volume, pages all identical to the .bib. No entry wrong or missing. All \source labels match their entries. Note: Mohseni et al. appeared in Nat. Rev. Phys. 4, 363 (2022); the chapter cites the arXiv version (fine, stated). dutta2020ising is the Research Square preprint, the journal version is dutta2021ising; the numbers were read in the preprint (local PDF dutta2021ising.pdf is the preprint text).

## Claims checked against the source (all in local PDFs unless stated)
- Maher: <25 cycles (conclusion); 10 cycles colouring (p.3), 13-15 cycles Max-Cut and eta>0.4 (Fig.5/p.7); 62 % and 42 % (p.7); planar remark (p.7); Table 1 (p.9) all rows used incl. FPGA 16,384/1200 us/262 MHz, CMOS LC 240/3500/5 MHz/21 mW, VO2 9/11,500/~2 kHz/<=0.75/180 uW, projected >64/~1 us/~30 MHz/13 uW; 220 K, Rs 50 k, CL 11.27 nF, 80x80x60 nm3, 3.5 % amplitude (Fig.1/p.2); annealing "no improvement" (p.9).
- Dutta 2020 preprint: 8 PTNOs, 96 % vs 30 %, >600 cycles (Fig.4e), 22 pF parasitic, 500 -> 87 MHz, 15/44/86 %, 1.3e7 sol/s/W, 5x vs mem-HNN, VDD 2 V, VGS 0.8 V, 100 nm.
- Dutta 2019: 12 Hz, VDD 0.7 V, VG 1.19 V, 200 nF, L 200 nm, W 0.1-2 um, dVG 15 mV (walk) and 30 mV (gallop; trot-gallop transition), FitzHugh-Nagumo remark.
- Yang 2024: 2.6 MHz, 8 modes, 3.07 pJs, "1000x vs CMOS", ~20 us sync (all abstract/p.7-8).
- Yuan 2022: 20 nm, 400 nm, 1000 cycles, 90.33 %, 2.9 nJ/spike, few pJ best, D2D 5.12-7.16 %.
- Parihar 2017: up to five vertices experiment; eigenvector statement and dense-vs-sparse statement (p.7).
- Mallick 2020: 30 oscillators, 65 nm, 71 %, >90 % within 1 node, 64 % in simulation, 256 nodes.
- Corti 2021: 80 nm film, 70 nm devices, 20->10 % and 10->~5 %, 95 % VGG13, 9 MHz, 0.15n capacity, 4 nodes / 5 filters.
- Abernot 2023: 35 neurons, hundreds of us, earlier applications (abstract and intro).
- Delacour 2024: abstract from OpenAlex (linear energy scaling, competitive above 100 MHz, edge detection vs Sobel/Canny).
- Torrejon 2017: 99.6 %, 375 nm, 250-400 MHz, N=400, theta=100 ns, TI-46 five speakers, x15, +70 % to 80 %.
- Romera 2018: 89/88 %, 84.3 %, 94 % ideal, 97 % vs <65 % at 27 params, 30 params, 37 speakers, 375 nm.
- Mohseni 2022: the "classical digital ... best performing" quote and "crafted instances" (key points box).

## Changed
1. Own estimate: frequency range was stated as 53-64 kHz for R_HRS 31-52 k with R_LRS 0.2 k; recomputed 52-68 kHz (caption) and 50-69 kHz over all combinations of the ranges (53-64 only for the paired extremes). Fixed in takeaway, ourlab box, caption, notes JSON. Central value 62 kHz, t_up 15.7 us, 3.9 nJ, ~14 nJ, 90 nJ, 0.4 pJ, 4.3 kOhm, 15.4 us, 2.66 V all re-derived and correct.
2. "10^4 times above the projection" -> about 3x10^4 (14 nJ / 0.4 pJ).
3. Maher temperature: only the single oscillator is stated at 220 K; table, figure bar label, takeaway now say "low T" (220 K for the detailed oscillator).
4. Dutta 2019: 30 mV is a gate-voltage difference between oscillator pairs, not "one gate voltage changed by 30 mV" (takeaway, example 2).
5. Yuan: 0.5-0.73 % is the minimum cycle-to-cycle variability, not the typical spread; table footnote: the 0.44-1.16 MHz are Fig. 2 values for different R_L and V_in; sensor frequencies 105-283 kHz and 576-656 kHz.
6. Yang figure was cropped after panel a; re-cropped from the PDF so panels a-c are complete. Caption corrected: capacitive (not resistive) sensors set the natural frequencies; voltages: thresholds 3.55-4.10 V, 10 V/300 us supply pulses (not "about 4 V").
7. Mallick is not "the same group" as Parihar; now: Shukla and co-workers (co-author of Parihar).
8. Delacour: the abstract says competitive above 100 MHz, not "only".
9. Kuramoto energy function holds for equal natural frequencies: stated.
10. Unsourced "time to solution grows exponentially" wrapped in \unverified.
11. "4 to 9 oscillators" -> 3 to 9 (Yang uses 3); "so far" limited to these sources.
12. "like ours" capacitor: our 1 nF is an assumption, stated.
13. Sparse-graph answer now attributes the spectral-radius wording to Maher and the eigenvector argument to Parihar.
14. math-mode \SIrange artefacts (31 - -52) fixed.

## Still doubtful
- Delacour full text not read (abstract only). Note the tension: Maher claims advantage for ~30 MHz devices, Delacour only above 100 MHz.
- Dutta numbers come from the preprint; the Nature Electronics version may differ in details; the 96 % figure's panel mixes experiment and simulation (caption says both).
- Yang's "1000x vs CMOS" and Maher's projected values rest on the authors' own references, not checked.
- Our speed ceiling (few MHz) is a rough own estimate; the oscillator frequency estimate ignores temperature dependence of V_set and device capacitance.
- Maher's statement that sparse graphs have a larger spectral radius is as quoted; physically unusual, do not elaborate on it in the talk.
- Maher network experiments' temperature (only Fig. 1d states 220 K; SI not read).

## Doubts raised in proofreading
- "within 25 cycles" (takeaway) against 10 and 13-15 cycles (Maher paragraph) and 10-25 (Synthesis): the 25 is Maher's abstract ("stability within 25 oscillation cycles"); colouring 10, Max-Cut 13-15. Consistent; text left.
- 50-69 kHz (text, takeaway) against 52-68 kHz (figure caption): different sweeps (all R_HRS x R_LRS combinations against R_HRS only at R_LRS = 0.2 kOhm), each stated. Text left.
- Max-Cut: TTS 11500 us at about 2 kHz (= 23 cycles, consistent with 25) and accuracy <= 0.75 against > 62 % / > 42 % ground-state hits: different quantities. Added after "accuracy <= 0.75": "(the table's accuracy column, not defined further there and not the same as the per-graph ground-state rates above)". Maher Table 1 p. 9 gives no definition.
- Label E1:sec:lab resolving to the Synthesis section: the ourlab box sits inside the Synthesis section, so "Sec. 1.3" points to the section that contains it. Not an error; text left.
