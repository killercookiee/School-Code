# S5 independent check (25 Nov 2026)

Chapter: `sections/S5_from_this_lab_to_quantum_neural_networks.tex` (synthesis: from this lab to quantum neural networks).

## Build
`check_chapter.sh S5` -> CHAPTER OK (16 pages) after the edits; 0 overfull boxes in the log; the only notes are the
18 cross-chapter `\ref{ch:..}`, which resolve in the full build (left in place). Pages 2-4 (the longtable "What carries
over", sections 1.3.1-1.3.4) looked at as images: table columns fit, no broken rows; `\unverified` marks render.

## References
- Every `\cite` key is in `bib/S5.bib` and every entry is cited (script check).
- Every entry except `govia2021quantum` is byte-identical (whitespace-normalised) to the entry in at least one topic
  chapter .bib. `govia2021quantum` (the author's one spot-check paper) re-fetched with doi2bib.py (no append): identical.
- All 15 papers of the reading path are present as `Research/papers/<key>.pdf` (12 entries = 15 papers, counted).
- Keys checked against the statement they carry; one misattribution fixed (king2025comment, see below).

## Checked in the source PDF (pymupdf text, ligatures normalised)
senanian2024microwave (>97 % at 10^3 shots, 0.3 photons per ~1 us round, 67 % linear, "over six" noise sources 93 % in
~2000 shots = ~10 ms, 60 dB, "easily simulated classically"); grimm2020stabilization (6 GHz, K/2pi 6.7 MHz, n ~ 2.6,
tau_X 105/106 us, tau_Y/Z ~2.5-2.6 us, 24 ns gate); reglade2024quantum (>10 s, >490 ns); putterman2025hardware (1.75(2) %,
1.65(3) %); bausch2024learning (2.901/2.748e-2, TN 3.028/2.915e-2, 1 us target not met); reuer2023realizing (48 ns of
451 ns); battistel2023real (1 us transmon, O(1) ms spin qubits, Table 1 per distance-9: 99 uW ... 20 000 uW);
maher2024cmos (Fig. 1d 220 K, Table 1: 9 nodes, 11 500 us, ~2 kHz, 180 uW, projected 13 uW / ~1 us, "mostly planar");
agliardi2025mitigating (87 vs 80 % at 10 qubits; 80/83/37 % at 156; "largest ... on IBM devices"); huang2022quantum
(40 qubits, 1300 gates); laydevant2024training (88.8 +- 1.5 % on MNIST/100); mohseni2022ising (T_sol formula,
T_sol ~ e^{c sqrt N}, "no evidence of an unqualified quantum speedup", digital best); hamerly2019experimental
(exp(-aN^2) vs exp(-aN), >50 vertices, cubic graphs); king2023quantum (5374 spins, 12 mK); appeltant2011information
(theta = 0.2, shift register 0.4); fehervari2024noise (1.5 %, 13.8 %, 40-50 %); wright2022deep (93 %, ~40 % in silico);
toomey2020superconducting (50.4 ns, s.d. 6.46 ns, ~10 aJ stated); toomey2019design (tau1 ~100 ps, tau2 ~1 ns, 400 W/W);
schneider2022supermind ("far more within reach", <1000 W per W); mouny2023memristor (multilevel at 4.2 K, 1 V / 100 uV
simulated, "a milliwatt or below"); mouny2024towards (13.4 mW at 1.2 K); khan2022superconducting (33 aJ before cooling,
from 1/2 L I^2); csontos2023picosecond (R <~ 20 kOhm); weber2012vanadium (0.6 eV, U = 4 eV); wang2019quantum
(brief superposition of both phases); markovic2020quantum ("decoherence to some degree is even beneficial");
govia2021quantum (Hamiltonian Eq. 6, Lindblad with kappa, X-quadrature expectation, ridge regression, sine phase,
"nonlinearity of quantum measurement"). Other statements checked against the topic chapters and their checker
reports (F1-F6, E3, E4, H1, C5 incl. its repair verification).

## Our measurement and arithmetic
Against LAB_CONTEXT.md and the lab report (main.tex): V_set 2.79 V, T_IMT 60.7 C, 30 nm gap, t50 = 0.12 us (device 2p2,
readout <= 0.95 V), eta = 0.98 +- 0.01, V_set 2.90 -> 2.67 V, one of five devices switched below 4 V: all agree.
Recomputed: T_IMT = 333.9 K, kB T = 28.8 meV; hf(6 GHz) = 24.8 ueV, hf/kB = 0.288 K; E_C = 0.5 nF (2.79^2 - 0.29^2)
= 3.85 nJ = 9.3e11 kB T(300 K) ~ 1e12; cat 2.6 x hf/kBT(10 mK) = 2.6 x 28.8 = 75 kB T; 1/0.01^2 = 1e4 shots; VO2 from
4 K: 330 K / R_th = 2.4-3.9 mW (F2). All correct. G-chapters: S5 uses only t50 (as G2b's checker confirmed it, 0.12(3) us)
and, after this check, G2a's T_eff ~ 44 C with the hot-spot caveat; it quotes no oscillator frequency, so the 55-60 kHz
correction of `_consistency.md` does not touch it. `_consistency.md` read: no S5 value conflicts with it.

## Changed (minimal edits)
1. Takeaway 4: "a network on an FPGA adds only 48 ns to a 451 ns loop" read as 499 ns; Reuer: 48 ns is part of the 451 ns. Now "takes only 48 ns of a 451 ns feedback loop".
2. Ising section: "D-Wave won on degree-3 graphs" -> "did slightly better" (Hamerly p. 5: "slightly better performance").
3. Kerr section: Kano 2026 "a neighbour's signal" -> "a weak injected signal" (abstract level), neighbour emulation in \unverified (F6 checker could not confirm it).
4. Superconducting section: Khan 33 aJ was called "measured"; it is computed by the authors as 1/2 L I^2, before cooling (consistent with how S5 already treats Toomey's 10 aJ).
5. Sceptic item 4: king2025comment was cited as tensor-network work contesting King 2025; it is D-Wave's reply defending the claim. Now: contested by tindall2026dynamics, "to which the original authors replied" king2025comment.
6. Sceptic item 7: Agliardi's "largest" label is "on IBM hardware" (added).
7. ourlab box: "sets by heating the gap towards T_IMT" now carries the G2a caveat (mean T_eff ~ 44 C before the set; hot spot inferred, not imaged).
8. First QA: "a quantum network must take its nonlinearity from measurement" contradicted S5's own table (engineered dissipation, Spagnolo); now "from measurement or engineered dissipation, since unitary evolution is linear" with spagnolo2022experimental added (already in S5.bib).
9. P5: Mouny 4 bits marked as "up to" 4 bits, as the source abstract says.

## Still doubtful
- Agliardi 2025 is internally inconsistent at 10 qubits: abstract/intro "87 % vs 80 % classical", but p. 5 says quantum and classical "perform identically" at 87 % test accuracy (perhaps another data set). S5's "called comparable by the authors" is safe; do not stress the 87 vs 80.
- F1 still calls Maher's machine room-temperature; S5's caution box corrects it (220 K for Fig. 1d and graphs C, E; graph G and others not logged, C5). F2's 2-4 mW estimate still rests on the old 45-50 C variant for its lower R_th; the conclusion (above the ~1 mW budget) holds for any R_th in the chapters. Neither file is mine; not edited.
- Kano 2026, Kornjaca 2024, Huang 2025, Pawlowski 2025: preprints, abstract level. Fujii 2017, Tang 2019, Ebadi 2022, Denchev 2016, Goto 2019 have no local PDF; checked only via the topic chapters' checkers.
- "Qubit lines are 50 Ohm coax" remains \unverified (no source opened).
- The 10^12 kB T and 75 kB T figures are framings (lower bounds, different quantities), not like-for-like efficiencies.
- Toomey 10 aJ and Khan 33 aJ are stated/computed values; superconducting energies exclude cooling (x400 to <1000).
- "Maher cooled to 220 K to cope with device spread" is the SI's reason as read by C5's repair; SI also names "a broader range of viable operation modes".
