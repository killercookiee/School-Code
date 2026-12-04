# X1b independent check (25 Nov 2026)

## Build
check_chapter.sh X1b built (14 pages). No LaTeX problems found; rebuilt after the edits below.

## References (8 entries, each re-fetched with doi2bib.py / --arxiv)
All 8 entries (pollner2026vo, molnar2026neural, molnar2026high, torok2026memristor, schmid2026voltage,
schmid2024picosecond, posa2023interplay, pollner2025vo2) are identical to the Crossref / arXiv record in title,
first author, year, journal, volume and pages. No entry replaced. The \source{} labels (authors, year, journal)
agree with their entries. Note: the Crossref record of molnar2026neural lists "Volk, Janos" twice; the paper's own
author line does the same, so it is not a copying error.
The local file papers/pollner2026vo.pdf is in fact the arXiv preprint (v of 12 Sep 2025). The chapter's page
numbers refer to the published open-access version (https://real.mtak.hu/231189/1/AdvElectMaterials-2025-Pollner-VO2.pdf),
which I downloaded to the scratchpad and checked: page numbers p.2, 3, 5, 8, 9 are correct for the published version.

## Claims checked against the source (all found unless stated)
Pollner 2026 (published version):
1. RS > 4500 Ohm for self-oscillation: p.3. OK.
2. 167 MHz record, previous record 9-11 MHz: p.3 ("world record of 9-11 MHz"); p.2 Fig. 1d. OK.
3. 35 % of >50 devices have Vset < 2.5 V; of these about 50 % > 50 MHz, about 20 % > 100 MHz; >2e13 cycles;
   13 % frequency change over life, < 3 % over 1e7 cycles: p.9. OK.
4. 2.2 ns build-up, 68 bounces (d = 6.5 mm, RS = 22 k, RM,HRS = 28 k, V0 = 5 V, Vset = 2.4 V): p.5. OK; I also
   evaluated the chapter's Eq. (build-up) numerically with reflection coefficients: gives 68 trips, 2.2 ns. OK.
5. Fig. 2a simulation parameters (22 k, 28 k, 180 Ohm, 5 V, 2.4 V, 0.45 V, 0.25 m, 2e8 m/s): caption p.3. OK.
   Readings of the black curve (about 1.6e8 Hz at 1 pF, 1.6e5 at 1 nF, 1.6e10 at 10 fF) checked on the figure:
   1 pF and 1 nF fine, at 10 fF the curve is nearer 2e10 (text said 10 %; now 20 %).
6. Fig. 5 times (set 5.4 ns, reset 9.6 ns; 3.7/2.8 ns and 36.4/54.4 ns; offsets 0.31/0.53/0.59/0.64 V give
   4.4/9.6/28.8/>>100 ns; ten pulses 6.8 -> 16.6 ns; set < 2 kOhm, reset > 10 kOhm): p.8. OK.
7. Fig. 6: 103 MHz, rise 1.2 ns, fall 3.4 ns, RS = 16 k: p.8-9. OK.
8. Fig. 4 values (76.3 MHz, 6.4 MHz, 47.7 MHz, tails 2 and 5.3 ns; f versus V0 readings): read on the figure. OK.
9. SI: Simulink 173 MHz vs 167 MHz, tau_set 600 ps, tau_reset 1.5 ns, Vset 1.08, Vreset 0.55; SI S5 89 and 72 MHz:
   in the arXiv SI. OK. 55 fF / 2 fF stray capacitance p.5. OK. About 50 periods per measurement: Experimental. OK.
10. Fig. 1c (406 kHz, 0.5-2.2 V, 4 mA), Fig. 1d (0.1-0.6 mA), Fig. 1g (set about 2.7 V, LRS 0.6-0.7 V): read on the figure. OK.
Molnar 2026 (neural): 99 % (50+50 streams, 0.2 V rms), 98 % (100 streams), 13 ms delay, reset within 1 ms,
RL = 50 k, Rs,V = 1 k, C = 4.4 nF, NMSE 3.03e-3 vs 3.13e-3 (90 WOx), 1e5 pulse pairs, 2 % failures from
partial set: all in the text. Tonic period of Fig. 5d read from the figure: about 60 us (15-18 kHz). OK.
Torok 2026: R = 15 k, C = 611 nF, 26-60 nm -> 100-800 Hz, 467 Hz / 481 Hz (+3 %), 640 uW for 16 channels,
40 uW amplifiers, 0.14-1.4 uW, 634 years, 15-30 % over 70 devices, destabilisation near 50 C, Q about 200,
Fig. 7 spikes 8.5 mA every 2.7 ms: all found.
Molnar 2026 (preprint): nine Ta2O5 devices, 1 ms -> 1 us pulses, +0.2 V, no VO2, accuracy slightly better, GHz would need
impedance matching: all found.
Schmid 2026: order-of-magnitude noise increase near both thresholds; consistent with threshold variability: abstract.

## Changed
- Torok: "467 Hz at 26 C" -> "at room temperature" (3 places; the paper does not state 26 C; also in X1b.json).
- Molnar neural: "A preprint version dates from 2023" wrapped in \unverified{} (not in the paper).
- Pollner summary: gap "30-60 nm" -> "about 30 nm" (30-60 nm is Torok's range; Pollner says about 30 nm).
- Pollner Fig. 1 caption said the LRS voltage is "very similar" to our R5C5: Pollner 0.6-0.7 V against our 0.23-0.30 V,
  so only the set voltage matches; reworded. The ourlab box said "almost the same device" and the talk sentence
  "same oscillation condition": toned down to "similar" with the LRS difference named.
- Likely-questions answer 1: said our Task 2 loop "set once and stayed metallic"; the sweep did reset at 0.29 V.
  Reworded to say the device sat in the LRS on the way down until V_reset.
- Fig. 2a reading precision 10 % -> 20 %.
- Figure files pollner_fig1.png and pollner_fig5.png trimmed to remove the cut-off remains of the original caption.

## Lab arithmetic (redone, all agree)
4.3 kOhm = 2.50/0.58; R_L = 0.433 kOhm; t_ch (no leak) 11.2 us, t_dis 1.26 us -> 80 kHz; leak: 7.56 kOhm||, V_inf 3.02 V,
t_ch 18.6 us -> 50 kHz; 52 kOhm HRS -> 64.5 kHz; energy 3.85 nJ; R_H > 23.1 / 26.4 kOhm; upper V0 limit 6.99 V;
Pollner Fig. 2a recomputation 1.6e-4 F/s, 45 MHz at V0 = 5 V; Torok 52 Hz; 634 years. Numbers in LAB_CONTEXT agree.

## Still doubtful
- The 1 pJ per period at 167 MHz is the chapter's own order-of-magnitude estimate, not a published number.
- All "our reading" values of figures (set/reset voltages of Molnar and Torok devices, Fig. 2a, Fig. 4a) are +-10-20 %.
- The back-calculation for Torok's device (Vset about 0.9 V) and the claim that Torok's published R, C, Vin do not close
  with Fig. 3d are the chapter's inference; the paper does not say which device was used.
- Pollner SI sections S2-S5 were checked in the arXiv SI only; the published SI (S10 finite elements, S1) was not opened.
- Physical explanations in the Q&A (why reset slows with residual voltage; why 1 pF rescues the on-chip resistor) are plausible
  restatements of the paper's discussion, not quotes.
- The chapter's leak-corrected 50 kHz is a model estimate of an unmeasured oscillator.
