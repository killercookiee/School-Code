# H1 independent check (25 Nov 2026)

## Build
check_chapter.sh H1 -> CHAPTER OK (12 pages, no overfull boxes). Pages 9-10 viewed as images: no broken tables or empty boxes.

## References (24 bib entries)
doi2bib.py re-run on every DOI and arXiv id; title, first author, year, journal, volume, pages identical for all entries. No entry replaced.
Source labels agree with the entries. Wang 2024 label "Neuromorph. Comput. Eng." matches DOI 10.1088/2634-4386/ad752b (Crossref lists reviews of that paper under it).
Not cited in the text but present in the bib: ackley1985learning, hinton2002training, nikonov2015coupled, stern2023learning (only cited in the Synthesis) - harmless.

## Claims checked against the source (22)
- Nobel background: p.6 "The symmetry of the weights guarantees stable dynamics"; p.6 Weiss molecular field and magnetic energy; p.6 "methods from spin glass theory"; p.7 "without instructions from a central unit", quantum annealing named as recent example; p.7 P(s) ~ e^{-E/T}, T "fictive temperature"; p.9 RBM, contrastive divergence, pre-training. The document is numbered (12) pages (14 PDF pages with cover).
- Amit et al. (APS abstract): alpha_c >~ 0.14, 2p stable states, ground states below alpha ~ 0.05.
- Krotov-Hopfield p.1-2: K_max ~ 0.14 N; "many more patterns than the number of neurons".
- Ramsauer (arXiv abstract): exponential storage, one update, equivalent to attention.
- Hopfield 1982 (Europe PMC abstract): collective properties, weakly sensitive to details or device failure. Hopfield-Tank 1985 abstract: "within an elapsed time of only a few neural time constants", TSP.
- Hu 2015: HfO2 memristors, +-2 V pulses, robust to device and threshold-voltage variation (abstract/p.2). Counts confirmed on p.2: nine synapses realized with six memristors and three neurons.
- Cai 2020 (preprint pp.1,5,6,8-9): 60-node max-cut, 60x60 sub-array of 128x64 chip, 10 cycles vs 300 cycles, "over four orders of magnitude" throughput/power, >=10-fold time, >=10,000-fold energy vs CPU/GPU, D-Wave 2000Q in the comparison, noise added in the control computer (p.5), TaOx in Fig. 1.
- Fehervari 2024 (pp.6-10): P_conv 1.5 % at zero noise; peak at 13.8 %, P_conv 40-50 %, colour independent; 13.2 % mean, 2.6 % variance (the paper says "variance"; chapter says spread), 11-16 %; optimum at top end of experimental noise; static > 0.025 gives sharp decrease; 300x300 largest matrix.
- Dutta 2021 p.1,3,9: 1.3e7 solutions/s/W, 100 nodes, 5x over memristor Hopfield network, VO2 length 100 nm in series with transistor.
- Maher 2024 p.1,2,3,5: up to nine oscillators, eta > 0.4, stability within 25 cycles, SHIL. Coupling is CAPACITIVE (p.2-3).
- Delacour 2021 pp.6-8: -4 % / +4 % in V_H give -20 / +40 % in R0; period almost doubles; larger positive V_H no oscillation; tau_d/tau_c large needed for 180 degree locking; 60 oscillators (Fig. 13).
- Kendall 2020 p.2: 100 hidden neurons, 10 epochs, 3.43 % test error.
- Laydevant 2024 pp.3-5: 2000-5000 spins, 4-6 bit couplings, 784-120-40, 40 outputs, ~5000 spins, ~six physical spins per neuron, MNIST/100 (1000 train, 100 test), 98.8 (+-0.8) train, 88.8 (+-1.5) test, 97 (+-1) with 10,000 images in simulation, 20 us free phase.
- Scellier 2017 (Frontiers abstract): 0.00 % train error, 2-3 % test, 1-3 hidden layers of 500 units; quote on the only local difference.
- Dillavou 2022 (arXiv abstract): twin networks, no central processor, minimising power dissipation, damage tolerance, 500 edges as a projection.
- Wang-Roychowdhury 2019 p.1,2,4,7: Lyapunov function with SHIL, equal to Ising Hamiltonian at 0/pi, frequency spread adds a linear term; "inherently resistant to variability even without such calibration" (footnote p.2); they also say calibration can remove the spread.
- Wang 2024 (arXiv abstract): laser arrays, mechanical limit cycles, superfluids, exciton-polaritons; multistability; "general-purpose neuromorphic platform". Hoppensteadt 1999 abstract: lasers, MEMS, Josephson junctions named.

## Lab link and arithmetic (redone)
- V_set 2.79 +- 0.09 (sample std of 2.90, 2.80, 2.78, 2.67 = 0.094), V_reset 0.29, 0.09/2.79 = 3.2 %, drift (2.67-2.90)/2.90 = -7.9 %: OK.
- Oscillation threshold (2.79-0.29)/(0.67-0.09) = 4.31 kOhm: OK. t_c = 10 us x ln(3.71/1.21) = 11.2 us, sensitivity 0.09/(1.21 x 1.12) = 6.6 %: arithmetic OK.
- Physics objection: the 7 % ignored the high-resistance state of the device in parallel with R_S = 10 kOhm. With R_HRS = 52 kOhm the asymptote is 3.35 V, sensitivity ~9 %; with 31 kOhm (HRS at the set point) 3.02 V, ~16 %. Text now says "order of 10 % (7-16 %)", no longer "at most 7 %".

## Changed
1. ourlab box, Maher source block and table text: Maher et al. couple the VO2 oscillators with capacitors, not resistors. The old text said they ran nine oscillators "this way" (resistive coupling), which is wrong; now stated and noted that resistive coupling is only simulated (Delacour).
2. Period-jitter estimate: 7 % no longer called an upper bound; HRS leakage added, 7-16 % (takeaway and ourlab box).
3. CREDITS.json: entries added for the two own figures (own_oim_energy.png, own_hopfield_capacity.png).

## Figures
All three files exist and are legible. laydevant_fig1.png: panels a-c as described (annealing 20 us free, then nudge; Delta W = 0 case), credit CC BY 4.0 present. own_oim_energy.png: curves checked analytically (K=1/2, J12=-1: E(pi) = -1 at Ks=0; -4 at Ks=1.5; triangle phases 2pi/3 and 4pi/3 without SHIL, pi with SHIL, two of three bonds satisfied). own_hopfield_capacity.png: recall perfect up to 0.12, 0.87 at 0.14; consistent with caption (3 runs per point, noisy curve).

## Still doubtful
- Dillavou quote "by the physical imperative to minimize power dissipation" - confirmed only as a paraphrase of the abstract.
- Cai: numbers are from the arXiv preprint; the Nature Electronics version may differ in details.
- Fehervari: the paper says "variance 2.6 %"; the 11-16 % range is the authors' own statement.
- The Nobel document's local-field notation uses 0/1 nodes, chapter uses +-1 (noted in the chapter).
- Thermodynamic computing statement (debate 4) is already marked \unverified.
- The statement that a resistor-coupled relaxation-oscillator network is a "physical Hopfield network" is a design idea (simulation only in Delacour); strong coupling is outside the phase-model assumptions of Wang-Roychowdhury (stated in the chapter).

## Doubts raised in proofreading

- "-8 % drift is twice the +-4 %": delacour2021mapping p. 7: +4 % and -4 % V_H give +40 % and -20 % R0, so the comparison is with a 4 % change of one sign; the +-4 % wording was loose. Edited to "twice the size of the -4 % (or +4 %) change in V_H". The 8 % drift vs 3.2 % SD are different quantities, already explained in the text.
- Margins 0.56 / 0.23 V and 9 % / 16 % jitter: recomputed (V_th = 3.355 / 3.024 V, margins 0.565 / 0.234 V, ln factors 1.69 / 2.46, jitter 9.4 % / 15.6 %). Correct, unchanged.
- (F6 "four cycles" vs H1 "four loops") see F6_check.md; same data, no change in H1.
