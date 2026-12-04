# F6 check (independent checker)

Build: check_chapter.sh F6 -> CHAPTER OK (13 pages).

## References (28 bib entries)
Every DOI re-run through doi2bib.py (arXiv ids for wang2019oim, kano2026change): title, first author, year, journal, volume, pages all identical to the entries. Patent (vonneumann1957nonlinear) and ETHW page checked on their web pages (title, dates, assignee). Nothing replaced. nigg2017robust is in the .bib but not cited (harmless). \source labels match their entries.

## Claims checked against the source (place in source)
- Patent US 2,815,488: filed 28 Apr 1954, granted 3 Dec 1957, IBM; quotes "lock in on either one of 2 distinct", "majority (of three)" (Google Patents full text).
- Wigington abstract quote (OpenAlex/Crossref abstract): confirmed. Note: it says "granted ... last December" in an April 1959 paper, while the patent was granted Dec 1957; the discrepancy is Wigington's, not ours.
- Goto 1959 abstract: "one-half the driving frequency", two phases pi apart (abstract).
- ETHW: 4200 parametrons, first computation 26 Mar 1958, MUSASINO-1 Mar 1957, 10-30 kHz vs 1 MHz, replaced by mid-1960s, NEAC sold in hundreds: confirmed.
- Maher 2024 (local PDF p1, p8, p9): nine oscillators, within 25 cycles, eta>0.4, 13 uW and <1 us are projections (p8), external load capacitors compensate variability (p2).
- Wang/Roychowdhury OIM (p1): quotes correct.
- Marandi 2014 (p1, p3): four OPOs, 1045 nm, 1000 runs no error.
- McMahon 2016 (Europe PMC abstract): 100 spins, 10,000 connections. Inagaki 2016 (OpenAlex abstract): 2000 spins, beats simulated annealing.
- Goto-Tatsumura-Dixon 2019 (PMC abstract): 2000-node MAX-CUT in 0.5 ms, ~10x faster than CIM.
- Goto 2016 (p2-3): Hamiltonian, fixed points +-sqrt((p-Delta)/K), Fig. 1 (Delta=K, p=0.9 Delta, 5 Delta): matches the figure and caption.
- Puri 2017 (p1-2): alpha=(Ep/K)^1/2, energy |Ep|^2/K, robust against loss; abstract of Puri 2017 quantum: four-body local couplers.
- Wang 2019 PRX (p1-2): chi/2pi=17.3 MHz, kappa/2pi 1.1 MHz, 8 GHz to below 4 GHz, "well-defined phase of either 0 or pi".
- Grimm 2020 (p2-6): 6 GHz, K/2pi 6.7 MHz, eps2/2pi 15.5 MHz, n=2.6, T1 15.5 us, T2 3.4 us, tau_X 105/106 us, tau_Y/Z about 2.6 us, 24 ns gate, F=0.74.
- Iyama 2024 (p3-4, Fig. 2c): K/2pi 3.1, P/2pi 3.13 MHz, alpha_c 1.0 to 1.7 for Delta 0-6 MHz (formula gives 1.0 and 1.72).
- Reglade 2024: >10 s, "four order of magnitude", >490 ns, 10 mK, 2 kappa_a |alpha|^2.
- Putterman 2025 (p1, p6): 1.75(2) % (d=3), 1.65(3) % (d=5).
- Lescanne 2020, Yamaji 2022 abstracts: quotes correct. Kano 2026 abstract: bit-flip time drops by an order of magnitude.
- Own arithmetic: E_C = 0.5 nF*(7.784-0.084) V^2 = 3.85 nJ; kT(300 K)=4.14e-21 J; ratio 9.3e11; hf(100 kHz)=6.6e-29 J = 1.6e-8 kT; 3.85e-9/6.6e-29 = 5.8e19 quanta (~1e20); hf/kT at 6 GHz: 29 (10 mK), 9.6e-4 (300 K); 2.6*29 = 75. V_set drift 0.23/2.90 = 7.9 %. All consistent with LAB_CONTEXT.

## Changed
1. Takeaway: Reglade superposition time was "about 490 ns"; the source says phase-flip times ABOVE 490 ns -> ">490 ns".
2. Frattini: the published PRX abstract gives 98.5 % QND fidelity, the chapter had ">99 %" from the arXiv version; text now gives 98.5 % and says the arXiv version differed; the 485 us well-switching time (arXiv version only, not checked in the PRX) is wrapped in \unverified.
3. 3.8 nJ -> 3.85 nJ (exact arithmetic, text and takeaway).
4. QA on parametron vs transistor: the claim about ferrite heating/miniaturisation is in no source opened -> \unverified.
5. CREDITS.json: added the missing entry for own_energy_scale.png.

## Doubtful (do not rely on)
- Frattini 2024 numbers other than the 98.5 % abstract value (K/2pi=320 kHz and 485 us come from the arXiv version).
- Wigington and Goto 1959: only abstracts were read.
- Lescanne 2020: abstract only. Kano 2026: preprint, abstract only; "weak signal emulating a neighbour" detail not confirmed.
- "Goto invented it independently of von Neumann" is an inference, not stated in a source.
- Energy comparison (E_C vs photon energy) is a framing, not a like-for-like quantity; it is a lower bound.
- Coherent Ising machine vs simulated bifurcation speed comparison is the authors' own benchmark.

## Doubts raised in proofreading

- "8 % in four cycles" (2.90 -> 2.67 V = 7.9 %) vs H1 "four loops": same four I(V) loops, the sentence already says "over four loops". Not an error. In the same paragraph "our ~100 kHz estimate" contradicted the confirmed leakage-corrected 55-60 kHz: changed to "our ~60 kHz estimate (the report s order-of-magnitude 100 kHz neglects the HRS leakage)".
- PC-1 4 200 parametrons (takeaway and table): confirmed by the checker on the ETHW page; the disagreement the page notes concerns memory sizes (256 vs 512 words), not the parametron count. Unchanged.
