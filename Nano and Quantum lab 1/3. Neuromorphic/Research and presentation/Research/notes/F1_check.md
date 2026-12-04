# F1 independent check (25 Nov 2026)

## Build
check_chapter.sh F1 printed CHAPTER OK before and after the edits (14 pages). Built pages looked at: no broken table, no text outside the margin, no empty boxes (page 8 is half empty, harmless).

## References
All 27 DOI entries re-run through doi2bib.py (title, first author, year, journal, volume, pages identical, no DOI wrong) and the 3 arXiv entries (cao2017quantum 1711.11240, kornjaca2024large 2407.02553, farhi2018classification 1802.06002) match. Searched Crossref for journal versions of cao2017 and kornjaca2024: none found, so they stay arXiv preprints. The \source labels match their entries. No entry removed.

## Claims checked against the source (local PDF text unless noted)
- Senanian 2024: 6 GHz, 2 kHz linewidth (p.3); n = 0.3 photons per ~1 us round, >97 % at 10^3 shots, linear 67 %, 64-dimensional two-layer digital reservoir (p.4); 10-class RF >90 % in <2000 symbols, linear 20 % (p.5); noise: 93 % in 2000 shots, ~10 ms of signal (Fig. 4 caption), 60 dB attenuation (p.3); "easily simulated classically" (p.2); 3D aluminium cavity (Fig. 1 caption); 10 mK is printed in Fig. 1b.
- Spagnolo 2022 (arXiv v2 text): 100 ms window, ~5 Hz cutoff, T_osc = 10 s, F = 99.7 %, purity 0.66 exp / 0.67 theory, 16 states F = 98.8 %, "drawbacks" sentence on the earlier proposal (pp.2-4); reservoir advantage only simulated (p.5).
- Tacchino 2019: nonlinearity "immediately obtained by performing a quantum measurement", IBM Q-5 Tenerife 2-qubit run, 4+1 qubits on the IBM simulator.
- Kornjaca 2024: 108 qubits, "largest QML experiment to date", "comparative quantum kernel advantage" on synthetic data (abstract).
- Markovic 2020: decoherence quote, "compromised when encoding classical data" quote (p.6).
- McClean 2018: variance decreases exponentially in n by Levy's lemma. Larocca 2025: "exponentially flat and featureless", "moving pieces" quotes. Cerezo 2025: "Yes and No", curse of dimensionality, small classically simulable subspaces.
- Huang 2021: "competitive with quantum models" quote, up to 30 qubits. King 2023: 5000-qubit title, critical exponents distinguish annealing from Monte Carlo. Maher 2024: up to nine crossbar VO2 oscillators, sub-harmonic injection locking, silicon platform. Torok 2023: 3-8 Ta atoms, diameter unchanged, subgap spectroscopy. Schmid 2024: 20 ps pulses, 15 ps incubation, few fJ.
- Pfeiffer 2016 abstract quote and storage/memory distinction. Ghosh 2019: entropy, purity, logarithmic negativity.
- Abstract-level (web): Fujii and Nakajima arXiv:1602.08159 (7 qubits, 500 nodes), Abbas (effective dimension, trains faster), Schuld 2014 (no proposal fully exploits both), Rebentrost (logarithmic in data dimension), Amin (transverse-field Ising Boltzmann machine, D-Wave), Cong 2019 (O(log N) parameters, SPT phases), Farhi and Neven, Cao et al. All as stated.
- Not opened: Havlicek 2019, Benedetti 2019, Cerezo 2021 review, Mujal 2021, Salmilehto 2017, Sanz 2018; they are cited only for one-line descriptions that agree with their well-known abstracts (not re-read here).

## Lab link and arithmetic (LAB_CONTEXT.md)
V_set 2.79 V, T_IMT 60.7 C, P_set 0.27 mW, t50 0.12 us, eta 0.98, 30 nm gap, device 2p2 timing: all agree. Redone: hf/kB = 0.288 K; hf = 24.8 ueV; E_in = 0.3 hf = 1.2e-24 J; 0.27 mW x 10 ns = 2.7 pJ; few fJ / E_in ~ 1e9; exp(-28.8) = 3e-13 at 10 mK; kB T/hf ~ 1040 at 300 K; 333.9 K -> kB T = 28.8 meV, ~1.2e3 x hf. All correct.

## Changed
1. Noise-classification sentence: the "linear baseline 20 %" belongs to the 10-class modulation task; for the zero-mean noise task the paper says a linear classifier does no better than guessing. Corrected.
2. Tacchino readout: the ancilla probability is |sum i_j w_j|^2 / m^2; takeaway and Fig. 1 caption now say so.
3. Takeaway "Every quantum neuron so far" (overselling) became "The quantum neurons discussed here".
4. ourlab box: added that comparing photon energy with a device switching energy shows the scale gap, not an efficiency ranking (cryostat and electronics dissipate far more).
5. Spagnolo purity: added a visible note that Eq. 8 of the paper at its own example (|beta|^2 = 0.3, R = 0.7) gives 0.96, not 0.67 (flagged \unverified).

## Figures
All four files exist, are legible, show what the captions say (Tacchino Fig. 1, Senanian Fig. 1 with the 10 mK label, Spagnolo Fig. 1 with ten-times-frequency curve, own timescales plot). Credit lines present; CREDITS.json has entries for the three paper figures (own plot is covered by \owncredit).

## Doubtful
- Spagnolo numbers are from the arXiv version; the Nature Photonics text may differ in details, including the purity formula.
- Kornjaca and Cao are preprints; Kornjaca's "advantage" is only on constructed data sets.
- The sources not opened (see above) were not verified claim by claim.
- Torok's "from the group that built our exercise" rests on the lab context, not on the paper text.

## Doubts raised in proofreading (25 Nov)
- Spagnolo: Eq. (8) gives purity 0.96 at |beta|^2 = 0.3, R = 0.7, not the quoted 0.67 (was \unverified). Resolved from the paper (arXiv v2, Appendix B): Eq. (8) is the single-rail purity, where the lost-photon vacuum overlaps the output superposition. The experiment is dual-rail; its density matrix Eq. (18) is a block of weight p = |beta|^2 R = 0.21 on |00> plus a rank-1 block of weight 1 - p, so purity = p^2 + (1-p)^2 = 0.668, matching the 0.67 theory / 0.66 measured (the paper's Eq. (19) restates the single-rail form). Note rewritten, \unverified removed.
- T_IMT ~ 334 K (our 60.7 C) vs E5's bulk 341 K: different quantities, not an error. Left.
