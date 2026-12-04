# E1 (Outlook, sample program 1): where every number and claim comes from

Figure: `Presentation/assets/exp_E1_maxcut_mismatch.png` (+ .pdf), script `Presentation/build/figures/exp_E1.py`
(prints every value below when run). Everything on the slide is SIMULATION (chapter G3b), except V_set (own measurement).

| Claim / number on the slide | Source | How to check |
|---|---|---|
| Oscillators use our measured thresholds (V_set 2.79 V, V_reset 0.29 V, R_S 10 kOhm, C 1 nF) | G3b sec. "Level 1, Model and assumptions" (lines 81-88); `Research/simulations/G3b/common.py` DEV | read DEV |
| Phase model with second-harmonic injection (Max-Cut) | G3b eq. G3b:eq:oim, sec. "Program (b)"; Wang & Roychowdhury 2019, key `wang2019oim` (bib/G3b.bib, doi 10.1007/978-3-030-19311-9_19) | |
| Phase model is tied to our device through K = 0.076 rad/cycle (two simulated R5C5 circuits, Cc/C = 5 %; +-30 % a guess) | `results/l1_waveforms.json` K_eff_per_cycle_Cc50pF = 0.0758; G3b "Calibration of the phase model" | |
| Solved instance: random 3-regular graph, 8 nodes, 12 edges; cut 10 of 12 = exact optimum; phases end at 0 / 180 deg | re-run of the chapter's Max-Cut program with the same schedule (tau_end 40, dt 0.05, ks 0 -> 1.5 over 60 %, noise 0.6 -> 0 over 80 %, read-out sign cos phi), graph and start from seed 11 in exp_E1.py; optimum by `maxcut_bruteforce` (phase_model.py) | run exp_E1.py: prints "cut found 10 of 12 edges, exact optimum 10" (assert) |
| "Best cut in 799 of 800 runs" (N = 8) | `results/l2_maxcut.json` sizes.8.p_mean = 0.99875 over 8 graphs x 100 runs; G3b "What to say" box: "solved in 799 of 800 runs" | 0.99875 x 800 = 799 |
| (not on the slide; for questions) one run = 530 cycles | t_run = tau_end / K = 40 / 0.0758 = 528 cycles; G3b sec. Program (b): "t_run = 40/K ≈ 530 cycles" | |
| Locking grid (green dot / cross) vs V_set mismatch 0-14 % and Cc/C 1-20 % | `results/l1_mismatch.json` keys delta, Cc_pF, locked (circuit model of two R5C5 oscillators; locked = |f1-f2|/f < 0.2 % and phase s.d. < 0.05 cycles over the last 30 cycles); G3b "Does locking survive..." | |
| "locking needs ≤ 5 % V_set mismatch"; "lock up to 5 % mismatch at Cc/C = 20 %" | same file: largest locked delta = 0 / 1 / 2 / 3 / 5 % at Cc/C = 1 / 2 / 5 / 10 / 20 %; next grid point 7 % not locked at 20 % (the true edge lies between 5 and 7 %) | G3b line 151: locking range 17-24 % detuning at 20 % = delta 5-7 % |
| "8 % = our fall, 2.90 -> 2.67 V" | _settled.md row 15 (2.90, 2.80, 2.78, 2.67 V; monotonic fall of 8 %); own measurement R5C5, 5 Nov 2026 | (2.90-2.67)/2.90 = 7.9 % |
| "3 % = s.d." | _settled.md row 15: s.d. 0.09 V of mean 2.79 V = 3.2 % | |
| "C = 1 nF" (source line) | G3b Level 1 assumptions; common.py DEV C = 1e-9 F | |
| "8 % = drift of one device, like a mismatch" (note) | _settled.md row 15 (monotonic fall, mostly a change of the device); G3b line 163-164: "drift would act like a slow static detuning" | |
| "Simulation with our thresholds, not measured" | G3b caution box (lines 38-43): no oscillator was measured, Task 5 not done | |

Caveats kept off the slide but true (for questions): the 8 % is a fall in ONE device over four loops (mostly a change of the
device, not noise: _settled.md 15), while the tolerance is for two DIFFERENT devices with a static V_set difference; the Max-Cut
network uses identical oscillators (no mismatch) in the phase model; success falls to 61 +- 7 % at 20 nodes and 6 +- 2 % at 64 nodes
(l2_maxcut.json); a single run of the mismatch grid per point, edges bracketed by the grid.
