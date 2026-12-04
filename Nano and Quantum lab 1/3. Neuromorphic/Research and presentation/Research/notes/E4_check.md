# E4 check (independent)
Build: check_chapter.sh E4 -> CHAPTER OK (12 pages, no overfull boxes).

## References
All 17 .bib entries re-fetched with doi2bib.py (16 DOIs, arXiv 2608.04856): title, authors, year, journal, volume, pages identical. No entry removed. Note: Crossref lists "Volk, Janos" twice in molnar2026neural; cosmetic.

## Claims checked against the local PDF text (page = pdf page)
- Appeltant 2011: theta=0.2, N=400, WER 0.2 % exp / 0.14 % sim, 308-node 0.2 %, NARMA NRMSE 0.15, 0.18 (N=100), shift register 0.4, T=10 ms, digital delay loop, TI-46 500 words, 5 female speakers, 86 channels (pp. 4-6, Methods).
- Torrejon 2017: 375 nm / 6 nm FeB, few hundred ns, theta=100 ns "about one fifth", N=400, +70 % to 80 % without cochlear filter, 99.6 % with, 95.7-99.8 % others.
- Zhong 2021: t0 ~400 us, NRMSE 0.14, WER 0.4 %, Henon 0.046 "half" of ESN, stack Ti/TiOx/TaOy/Pt.
- Zhong 2022: 24 DMs, Ti/TiOx/Pd 110/80/50 nm, 72 Hz, 700 ms, 96.6 % vs 98.2 %, 97.9 %, 1.1 % loss, >99.9 % power saving (estimate in supplement).
- Du 2017: 88 WOx, ~50 ms, 88.1 % on 2000 images.
- Zhang 2024: 187 ns, 241 ns, 7.57 us, MNIST 96 %, KS dynamics, "challenges" criticality; arrays simulated.
- Molnar 2026 (high): 1 ms -> 1 us, +0.2 V, kHz->MHz, NMSE 3.13e-3 (90 volatile, earlier work) vs 3.03e-3 (2 channels); 6 channels slightly better. Molnar (neural): Ta2O5 + one VO2 oscillator, spike detection.
- Velichko 2020: two VO2 relaxation oscillators, thermal coupling, XOR, model only.
- Wright 2022: 87/93/97 %, SHG vowels 93 %, in-silico training ~40 %.
- Tanaka 2019: Du device = independent memristors; million words/s, ~17 GHz (cited there from Larger 2017); edge-of-chaos heuristic.
- Jaeger/Noheda/van der Wiel 2023 (open PDF): quotes "evolution of a dynamical system", "bistable switching", "processes structures / structure processes", fluent computing: all present.

## Changed
1. Table row Zhong 2022: memory "ms (beats at 72 Hz)" -> "not stated": the paper gives no device relaxation time (delta=0.2-0.6 ms is a pulse parameter).
2. Takeaway 6: added the theta=33 ns case (1.65 us, 0.6 MHz) so it agrees with the ourlab box and the Q&A.
3. Talk sentence: "close to a million samples per second" and "a thousand times faster than earlier oxide reservoirs" overstated (our own numbers give 0.6-0.8 MHz, and the factor from memory times is 3e3, not a measured speed). Rewritten as a conditional design estimate.
4. Energy paragraph: 2.9 mW marked as chapter B4's estimate from the entered amplitude, not a measurement.
5. Toy figure: label "one AWG sample" was hidden behind the legend; script fixed, figure regenerated (numbers identical); CREDITS.json entry added for it.

## Lab link and arithmetic (redone, all correct)
ln(41.8/19.9)/22 K = 3.4 %/K; theta=0.2*120=24 ns; 50*33=1.65 us -> 0.61 MHz; 50*24=1.2 us -> 0.83 MHz; N=400: 13.2 us, 76 kHz; 0.2*1.05=210 ns (6.4 samples); 50*210=10.5 us -> 95 kHz; 1.05/0.12=8.75 (~9); 400/0.12=3.3e3; 2.9 mW*33 ns=0.096 nJ, x50=4.8 nJ; Vset drop 0.23 V; 71.5/54.3=+32 %. Toy simulation rerun: minimum 0.483 at theta/T=0.5, 0.497 at 0.3, linear baseline 0.579: matches text.

## Doubtful
- Zhong 2022 numbers come from the preprint; published version not opened. Power saving is an estimate.
- Million words/s and 17 GHz are Larger 2017 as reported by Tanaka; Larger not opened.
- Appeltant figure licence (CC BY-NC-SA 3.0) as stated in the chapter, not re-verified.
- Maass 2002, Jaeger 2004, Kaspar 2021, Liang 2024, Moon 2019: metadata only; nothing numeric relies on them.
- 2p2 power 2.9 mW and "set time" depend on the entered-amplitude assumption (B4).
- The toy model does not beat the linear baseline of the paper; do not present it as a VO2 reservoir.

## Doubts raised in proofreading (25 Nov)
- Synthesis (iii) "variability is tolerated" cited only Tanaka (weak). Real: added du2017reservoir (p.4: ten repeated tests without retraining the readout to check cycle-to-cycle variation, 100 % accuracy; p.3: device-to-device variation, same trend). Entry already in E4.bib.
- Ta2O5 "non-volatile" (table) vs Synthesis (iv) "Volatile memristor reservoirs ... the move to us is recent [molnar2026high]". The preprint abstract says "Ta2O5 nonvolatile memristors", so the table is right and (iv) was inconsistent: now "... recent, made with non-volatile Ta2O5 devices whose forgetting is set by offset pulses". Dating "2025/26, Adv. Electron. Mater." (molnar2026neural) vs "preprint (August 2026)" (molnar2026high, arXiv 2608.04856) are two different papers: not an error, left.
