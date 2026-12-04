# D4 check (independent)
Build: CHAPTER OK (12 pages). References: all 17 DOIs re-resolved with doi2bib; title, authors, year, volume, pages identical to the .bib entries; \source labels match.
## Claims checked against the PDF text (all local PDFs)
- Davies: 131072 neurons/128 cores (p3); "modest if any benefit" (abstract); 6x10^4 EDP vs GPU batch 1, 37x larger batches, 83x robot navigation (p7 text). Fig 3 shows LSNN points at energy ratio 2.5e2-1e4 (checked image).
- Bellec: TIMIT framewise 34.6 (e-prop) vs 32.9 (BPTT), Fig 2c image; 12 Hz max rate; 61 phonemes per 10 ms.
- Boybat: 49/8/0 for N=1/3/7, 97.8 ideal, <15 % two-device, >88.9 %. CORRECTED: 49/8/0 belongs to the smaller experiment; the >1e6-device run (144000 inputs, N=7) reports 99.91 % correct.
- Du: tau~50 ms, 88 devices, 176x10 readout, 2000 test images, 88.1 %, 85.6 % one rate, 91.1 % simulation. CORRECTED: 1 ms/3 ms frames belong to the 5x4 demo; MNIST used two rates (0.8 ms and 4 ms frames).
- Zhong: Ti/TiOx/TaOy/Pt 50/16/30/50 nm, 3 V 1 ms write, 1.9 V 10 us reads, t0~400 us, NRMSE 0.14, WER 0.4 %, Henon 0.046 (ESN 0.091).
- Yuan 2023: Vth 3.4 V, Vhold 1.45 V, CV 0.31-1.68 %, <70/<60 ns, 95.83/99.79 %, 530 C PLD; frequency 135-460 kHz read from Fig 2i (R_L 8-20 kOhm) and 165-385 kHz Fig 2j (7.5-11.5 V). CORRECTED: film is a 20 nm epitaxial VO2 on c-Al2O3 (chapter said only "planar"); table updated.
- Yuan 2022: Vth 1.35, Vhold 0.85, <200/<75 ns, 1000 cycles, 90.33 % (simulated).
- Zhang 2024: 96 % MNIST, 28x28 array, 100x500 nm devices with 500 nm gaps. CORRECTED: "15680x10 readout" is not in the paper (removed); criticality statement reworded to what the paper says (best parameters in a rigid synchronised phase, LRO from time-nonlocal response, criticality not a prerequisite).
- Prezioso: 20x20 Pt/Al2O3/TiO2-x/Pt, 50-200 % conductance change, 20 epochs = 1.68 s, discrete Si LIF neuron (quote).
- Neftci: derivative sentence quoted verbatim. Removed the unverified "over 2500 citations".
## Lab link / arithmetic
All redone: 8.3 MHz, 0.95 MHz, 4.2e5, 4.8e4, 3.3e3, 3.8e2, 3.2 % spread, 8.75-fold, 33 ns samples. CORRECTED: speech frame is 1e4 (1.05 us) to 8e4 (0.12 us) relaxation times, not 1e4; scope has about 12 points per t50; oscillator text said our V_set is "higher" than Yuan's 3.4 V, it is lower (2.79 V); the C_p comparison is wrapped as unverified.
## Physics
Mechanisms fine. Fig 3 caption of Davies re-described (conversion points scatter, they do not cluster at parity).
## Figures
5 files exist, legible, credits in CREDITS.json and in captions.
## Doubtful
- Wang 2017 (Ag diffusive) and Milano 2022: abstracts not reachable (paywall), statements wrapped in \unverified.
- Davies: Fig 3 open light-blue point (batch>1) implies EDP ~2e3, text says 37x; source inconsistency, not resolved.
- The "4e2-4e5 faster" comparison mixes t50 with fitted tau (chapter already says so).
- Yuan 2023 frequency range 140-460 kHz is read off plots (panel i), not stated in the text.

## Doubts raised in proofreading
- "4e2 to 4e5 times faster" against the ourlab arithmetic and the talk sentence: the range is correct as min-max (400 us / 1.05 us approx 4e2; 50 ms / 0.12 us approx 4e5). The talk sentence's "a thousand to a hundred thousand times" did not match: changed to "a few hundred and a few hundred thousand times". In the same sentence "the relaxation we measured" changed to "measured on a device of our chip" (t50 is the supervisor's device 2p2, LAB_CONTEXT Task 4); takeaway "Our VO2 devices relax" relabelled as device 2p2, the supervisor's data set.
- Fig. caption "t50 at low and at 2.0 V readout (supervisor's data set)" against 0.12-1.05 us: consistent; text left.
