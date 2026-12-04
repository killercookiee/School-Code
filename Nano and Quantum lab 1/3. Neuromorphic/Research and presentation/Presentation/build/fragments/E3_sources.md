# E3 "Our oscillators and quantum annealers share one Ising energy": sources of every statement

Figure: `Presentation/assets/exp_E3_ising_bridge.png` (own drawing, script `Presentation/build/schematics/exp_E3.py`).
Nothing on this slide is our measurement or our simulation; every statement is literature, as summarised in the study file.

| Statement (slide / notes) | Where it is in the study file | Reference key |
|---|---|---|
| Ising energy H = −Σ_{i<j} J_ij s_i s_j, s_i = ±1 (field term h_i left out) | F3 line 6 and eq. at line 20; H1 line 18 | `lucas2014ising`, `mohseni2022ising` |
| Minimised by quantum annealers, QAOA circuits and coupled VO₂ oscillator networks ("the same H on gates") | F3 takeaways (line 6), QAOA section (lines 35 to 40, 92 to 95); S5 Table carry, row "The Ising formulation" | `mohseni2022ising`, `farhi2014quantum` |
| Oscillator phase 0 or π acts as the spin (second-harmonic injection) | F3 Fig. caption (line 120); H1 line 96; S5 row "Phase-encoded bits" | `maher2024cmos`, `wang2019oim` |
| Max-Cut: J_ij antiferromagnetic, the best cut alternates the spins (the 4-node ring of the picture) | F3 line 23 | `lucas2014ising` |
| Hopfield networks: their energy is an Ising energy | H1 lines 42 to 49 ("The Hopfield network is an Ising magnet") | `hopfield1982neural` |
| VO₂ network: classical phases plus noise; no superposition, no entanglement | F3 Q&A line 184; S5 row "The Ising formulation" | `wang2019oim` |
| 9 oscillators, Max-Cut, 220 K [5] | S5 Section "Ising machines" and caution box (1); NUMBERS.md row 17/29 | `maher2024cmos` (Fig. 1d caption: 220 K) |
| Qubits in superposition; annealer: tunnelling (QAOA = the gate-model version) | F3 line 33; S5 row "The Ising formulation" | `king2023quantum` |
| Annealer: 5374 spins (12 mK in the notes of the chapter, not on the slide) | F3 line 70; S5 Section "Ising machines" | `king2023quantum` |
| Neither side has an accepted speed-up / no quantum advantage shown yet | S5 takeaways ("in none of them is a quantum computational advantage established"; "for Ising problems no quantum advantage is accepted"); F3 line 87 and line 137 | `mohseni2022ising` |
| Annealer as a neural network: 88.8 % on a 100-image MNIST test (classical equilibrium-propagation rule, annealer only relaxes the network, no speed-up claimed) | H1 takeaways (lines 26 to 29: 88.8 % (± 1.5), 784-120-40 network), H1 line 341 and 447; S5 row "Hardware-aware training" | `laydevant2024training` |
| Parametron → Kerr cat qubit; phases 0 and π held in superposition | S5 takeaways and Section "Kerr parametric oscillators and cat qubits"; F6 | `goto1959parametron`, `vonneumann1957nonlinear`, `grimm2020stabilization` |
| Quantum reservoir: fixed dynamics, trained (linear) readout | S5 Section "Quantum reservoir computing"; S5 row "Reservoirs"; F1 | `senanian2024microwave` |
| Memristors next to qubits: TiO₂ memristors programmed at 4.2 K | S5 Section "Superconducting neurons and cryogenic memristive electronics"; F2 line 9 | `mouny2023memristor` |
| Takeaway "shared: the problem and the method; not shared: the device physics" | S5 Section "What carries over" (closing sentence: "the middle column is mathematics and laboratory practice, the right column is physics") and the "ourlab" box | S5 synthesis |

Source line references: Mohseni et al., Nat. Rev. Phys. 4, 363 (2022) · [5] Maher et al., Nat. Commun. 15, 3334 (2024) ·
King et al., Nature 617, 61 (2023) · Grimm et al., Nature 584, 205 (2020) ·
Laydevant et al., Nat. Commun. 15, 3671 (2024) · Mouny et al., IEEE Trans. Electron Devices 70, 1989 (2023).
Not in the source line (statements without a number, to keep the line on one line): Senanian 2024 (quantum reservoir),
Farhi 2014 (QAOA, arXiv:1411.4028, covered by Mohseni), Hopfield 1982 (PNAS 79, 2554), Goto 1959 (parametron).

Agreement with `_settled.md`: no settled row concerns these statements. Row 1 (the oscillator frequency) and the
other device numbers of our lab do not appear on this slide.
Doubt: 5374 is the spin count of the 3D spin-glass runs in King 2023 (the processor has 5627 qubits, King 2025);
the slide says "5374 spins", which matches the paper.
