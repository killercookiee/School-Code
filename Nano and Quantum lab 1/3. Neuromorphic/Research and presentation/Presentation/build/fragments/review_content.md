# Content review of slides 1 to 28 (26 Nov 2026, independent check)

Method: every slide spec and note read against `_settled.md` (18 rows), `NUMBERS.md`, `LAB_CONTEXT.md`, the lab report,
the lab manual (p. 26, contributions), chapters B3, B4, C4, C5, H1, S5, F2, F3 and the output files
`Research/simulations/G3b/results/*.json` and `G3c/*.out`. Every rendered `render/slide-01.png` to `slide-28.png` was looked at
against its Labels / Graph points. The deck was not edited. 20 findings, sorted by severity.
Word limits: a fix that adds words says what to drop (notes sit at their limit on slides 1, 3, 9, 11, 13, 15, 18, 20, 23).

## High

### F1. Whole deck: 26:30 of budget for a 20-minute slot
- Evidence: INTEGRATION_REPORT.md; the budgets of the 28 main slides sum to 26:30, the notes hold 3078 words = 25:40 at 120 wpm.
- Fix (decide tonight, in this order of least damage): move slides 11, 13, 18, 20 back to backup (saves 2:40) and slide 22 (0:50),
  and one of 24 / 25 (0:45): total 22:15. To reach 20:30 also skip slide 21 (0:40) or 23. Keep 26 (the open points answer the examiners).
  If the four Outlook slides stay, skip 11, 13, 18, 20, 22 and say slide 21 in one sentence. Do not shorten the 2p2 slides 16 and 17.

### F2. Slide 26, row 4, vs slide 23: "10 % detuned ones need 10 %" reads as a contradiction
- Evidence: slide 26 text "identical ones lock in anti-phase for C_c >= 5 % of the oscillator's C; 10 % detuned ones need 10 %".
  Slide 23 plots V_set mismatch and shows NO lock at 10 % mismatch for any C_c/C up to 20 %
  (`G3b/results/l1_mismatch.json`: `locked` is False for delta 0.10 in all five rows). The "10 %" of slide 26 is a FREQUENCY detuning
  (`df_over_f` at delta 0.03 = 0.100, i.e. 3 % in V_set; E4_sources row 4), but the slide does not say so.
- Fix, slide 26 row 4 text: "Simulation: identical ones lock in anti-phase for *C*_{c} ≥ 5 % of *C*; ones 10 % apart in frequency
  (3 % in *V*_{set}) need 10 %". Slide 26 note, Result: add "(10 % in frequency = 3 % in V_set)" and drop "Coupled oscillators." (3 words) to stay at 90.

### F3. Slide 18: device 2p2 values sit in the column "This work (R5C5)" without credit to the supervisor
- Evidence: last row, "Set time, HRS recovery (our set-up: device 2p2)": "<= 30 ns; 0.1-1 µs under a readout of 0.6 to 2 V (entered)" is in the column headed
  "This work (R5C5)"; the source line has no "supervisor's data". `_settled.md` row 18 and the brief (e): 2p2 data are Zsigmond Pollner's, evaluation ours.
  The note says only "last row is 2p2" and no "Whose data" point. Pollner is an examiner and first author of [8].
- Fix: cell text "≤ 30 ns; 0.1–1 µs under a readout of 0.6 to 2 V (device 2p2: supervisor's data, Zs. Pollner)"; row label "Set time, HRS recovery (device 2p2)";
  source line add "· last row: supervisor's data (Zs. Pollner), own evaluation". Note: replace "last row is 2p2" by "last row: Pollner's data, device 2p2" (same length).

### F4. Slide 24: 207 kHz maximum rate and "Suits ..." are stated without the thermal-memory caveat
- Evidence: figure/caption/source: "instant switching"; `g3c_1_lif.out` line 8: 207 kHz at 0.66 mA = a period of 4.8 µs. `_settled.md` row 5: the heat path of R5C5 is
  "more than about 5 to 12 µs" (inference) and row 1: "the device may warm up during a burst and the frequency may drift or the oscillation stop".
  So the top of the curve lies at a period SHORTER than the inferred heat path; slide 19 says "slower or none if the slow heat path matters", slide 24 does not.
  Also the classifier is a two-moons toy with a software-trained read-out (g3c_5_classifier.py header: "a toy"), yet the takeaway says "Suits ... small classifiers".
- Fix: source line, replace "instant switching" by "instant switching, no thermal memory (R5C5's heat path, > 5–12 µs, is longer than the 4.8 µs period at 207 kHz)".
  Takeaway: "Could suit event-driven edge sensing and small toy classifiers · 3.85 nJ per spike (capacitor, 1 nF)". Note Caveat: add "207 kHz ignores heat memory." (5 words; drop "Meaning: Edge sensing, ..." to "Meaning: Edge sensing, small classifiers.").

### F5. Slide 21 takeaway "solved Max-Cut (4–9 nodes) [5]" overstates the hardware
- Evidence: C4 line 69 and C5 line 6/11: ground state found in "more than 62 % of runs for the densest graph and above 42 % for nine oscillators";
  oscillation at about 2 kHz, 11.5 ms to solution, 220 K. Slide 23 then shows our SIMULATION at 799 of 800 runs, which a listener will set against it.
- Fix, slide 21 takeaway (verb missing as well, "coloured" reads as an adjective): "Coupled VO₂ oscillators have coloured maps (3–6 nodes) and found the Max-Cut optimum in 42–62 % of runs (4–9 nodes) [5]".
  Slide 23 note Caveat: add "Hardware [5]: optimum in 42 to 62 % of runs." (drop "Caveat: Not measured." since the takeaway says it).

## Medium

### F6. Slide 23: the 3 % and 8 % lines put changes of ONE device on a "mismatch between two oscillators" axis
- Evidence: `_settled.md` row 15: 2.90, 2.80, 2.78, 2.67 V are four loops of R5C5; the s.d. 3 % and the 8 % fall are mostly a change of the device. Only R5C5 switched in DC
  (row 18 / LAB_CONTEXT), so no device-to-device mismatch was measured at all. The note covers the 8 % ("drift of one device") but the slide does not; "3 % = s.d." has no explanation anywhere.
- Fix: figure labels "3 % = s.d. of 4 loops (one device)" and "8 % = fall over 4 loops (one device)" (the figure script `exp_E1.py`), or the slide takeaway: add "(lines: drift of one device, not a mismatch)".
  Note: replace "Orange = our 8 % fall, amber = 3 % s.d." by "Orange = 8 % fall, amber = 3 % s.d.: both one device."

### F7. Slide 23: provenance of "799 of 800" and of the drawn graph is not on the slide or in the note
- Evidence: E1_sources.md: 799/800 = 8 random graphs x 100 runs, IDENTICAL oscillators (no mismatch), phase model with noise annealing (`l2_maxcut.json`, p_mean 0.99875);
  the drawn 8-node graph is a new instance (seed 11, INTEGRATION_REPORT "Not resolved" 4). Success falls to 61 ± 7 % at 20 nodes and 6 ± 2 % at 64 nodes (same file).
- Fix: note Numbers: "cut 10 of 12 = best (one graph). 799 of 800: 8 graphs, 100 runs each, identical oscillators, 8 nodes; 20 nodes: 61 %." (+14 words: drop the Labels sentence "grey dashed = uncut" and shorten Result).
  Takeaway: "799 of 800 runs (8 nodes, identical oscillators)".

### F8. Slide 22: the title promises Ising machines, the figure and takeaway show none; two orphan or unmarked numbers
- Evidence: figure `neuron_analogy.png` = neuron vs VO2 circuit only. Note lines "Meaning: ... the settling is the computation" and "Result: Max-Cut needs injection locking at 2x ... That is an Ising machine"
  describe nothing on the slide. Source line cites "Yi et al. [4] (brain: ≈ 5.6 fJ per synaptic event)" but no 5.6 fJ appears on the slide or in the note (NUMBERS.md row 46 moved it to the source line).
  The takeaway "3.85 nJ stored per spike at 1 nF" is arithmetic from the measured thresholds and an ASSUMED C = 1 nF (settled row 16), not marked as model.
- Fix: title "From our switch to a neuron, and the step to Ising machines"; note Picture: add "The Ising part is the next slides." ; source line: delete the 5.6 fJ clause or add it to the note
  ("brain: about 6 fJ per synaptic event [4]; our 3.85 nJ is a million times more"); takeaway "… · 3.85 nJ per spike (design value, C = 1 nF)".

### F9. Slide 26: figure label "measured" at 26 °C, "more than heat", and row 4 needs a second device
- Evidence: (a) E4_sources: the black diamond is plotted at T_stage = 25.9 °C, a fit intercept; the room temperature of 5 Nov was not recorded (`_settled.md` row 8). The note says "black diamond = measured".
  (b) Note: "pink 0.13 mW = more than heat". `_settled.md` row 9: Pósa 2023 find neither a purely thermal nor a purely electronic model fits; the paper leaves "temperature-dependent thermal transport or non-linear conduction" open (NUMBERS.md row 32).
  (c) Row 4 ("Two oscillators, coupled by a capacitor") needs a SECOND switching device; on this chip only R5C5 switched in DC, 2p2 has no DC loop (E4_sources row 4 caveat), but the title says "on this chip".
- Fix: Labels: "black diamond = measured power; its temperature (26 °C) is a fit intercept"; Graph: "pink 0.13 mW = more than a simple heating law"; row 4 text add "needs a second device that switches"
  (drop "Coupled oscillators." from Result to pay the words).

### F10. Slide 19 note: "none at 4 V" is ambiguous, and the heat-path bound is stated as a fact
- Evidence: the caption of the same slide says "4 V would probably latch the LRS" (4 V ENTERED, E = 8 V); the note says "lower frequency, or none at 4 V" meaning E = 4 V (= 2.0 V entered; `_settled.md` row 1:
  "no oscillation below 4.5 V with a purely thermal set rule"). Next sentence "Start at about 2.3 V entered". The "slow heat path is above 5 to 12 µs" is an inference (row 5), said without that word.
- Fix: "Caveat: No heat memory assumed. Our heat path, inferred above 5 to 12 µs, is close to the period: lower frequency, or none at E = 4 V (2.0 V entered). Start at 2.25 to 2.5 V entered." (same length; also makes 2.3 -> 2.25–2.5 as on slide 20 and in NUMBERS.md row 107).

### F11. Notes label order and duplicates on the slides the supervisor will watch (16, 17), and on 7, 15, 19, 22, 28
- Evidence (order required by DECK_API.md: Message | Set-up | Picture | Axes | Labels | Graph | Numbers | Result | Meaning | Caveat | Whose data | Next):
  slide 16: Message, Labels, Graph, Whose data, Axes, Labels, Numbers, Next (Labels twice, Axes after the right-hand "Whose data");
  slide 17: Message, Whose data, Labels, Graph, Meaning, Picture, Next (Whose data first, Picture last); slide 15: Labels before Axes; slide 19: Numbers before Labels;
  slide 7: Picture before Set-up; slide 22: Picture, Meaning, Result; slide 28: "Set-up:" is used for thanks to Halbritter, Török, the laboratory; "Whose data" before it.
- Fix: slide 16: "Message | Axes (left) | Labels (left) | Graph (left) | Whose data (right) | Axes (right) | Labels (right) | Numbers | Next", with each label word followed by "Left:" / "Right:";
  slide 17: Message | Picture | Labels | Graph | Meaning | Whose data (after Caveat/Meaning) | Next; slide 28: rename "Set-up:" to "Thanks:" (same word count).

## Low

### F12. Slide 12 note says "consistent" for 0.201 mW against 0.24 ± 0.02 mW
- Evidence: NUMBERS.md row 96: the measured value is 16 % below the hot-spot estimate (2 sigma); backup 29 says "within 20 percent".
- Fix: "Reset: 0.201 ± 0.001 mW in 3 of 4 loops; a hot spot at 58 °C needs 0.24 ± 0.02 mW: within 20 %." (same length).

### F13. Slide 6 title states the mechanism as fact
- Evidence: title "the current heats the VO₂ to its transition"; `_settled.md` row 9 and row 8: mean temperature at the set 38–44 °C, a hot spot is inferred, field-assisted not excluded; slide 12 says so.
- Fix: title "In a 30 nm gap the current can heat the VO₂ to its transition" (or "…self-heating switches the VO₂ (lab manual)").

### F14. Slide 7 note: "Set-up and multimeter agree: exact, but slow"
- Evidence: the same slide says the resistor reads 10 % above nominal, cause open (settled/LAB_CONTEXT Task 1); "exact" overclaims.
- Fix: "Result: Set-up and multimeter agree; the DC method is slow."

### F15. Slide 9 note does not explain the orange dashed line and the top-left orange dot (known open item 10 of the integration report)
- Evidence: figure: orange dot at about 1.3 mA joined by a dashed line to the set point; note Labels name only "orange dot = its set at 2.9 V".
- Fix (words: drop "Meaning: A first hint that heat matters." to "Meaning: heat matters."): Labels add "Top-left dot and dashed line: the jump to the LRS." Same for slide 13: add "Green line, right: best line through 0." and drop "Caveat: A weaker field term not excluded." only if words are over; otherwise cut "rms" in "rms 0.9 %" twice.

### F16. Slide 11 caption/note "about 6 ± 2 K below bulk" against NUMBERS.md row 90
- Evidence: row 90: shortfall against the bulk 340 K = 6.5 ± 2 K (66.85 − 60.39); the plain difference is 6.2 K. The slide says 6. Not wrong within the error; the two documents differ.
- Fix: "about 6 to 7 K (± 2 K) below bulk" on the slide and in the note (same words), or update NUMBERS.md.

### F17. Slides 23 and 24 have no "Next" bridge; slide 22 says "Next: Our sample programs"
- Evidence: notes of 23, 24 end with Caveat; slide 22 Next names "sample programs", but slides 23/24 are titled "Simulation…/Simulated…" (README calls them sample programs, the audience will not).
- Fix: 22: "Next: Two simulations." ; 23: "Next: The neuron." ; 24: "Next: And the quantum link." (3 to 4 words each; trim Caveat sentences as needed).

### F18. Slide 28: the data of device 2p2 were used for more than "the relaxation analysis"
- Evidence: slides 16, 17, 27 use 2p2 for delay, set time and relaxation (`_settled.md` row 6/18: "Set time, delay and relaxation: device 2p2").
- Fix: "the data set of 22 October 2026 (device 2p2) used for the set-time and relaxation analysis". (The claim "the set-up, which he developed" is correct: lab manual p. 26, "developed and assembled by Zsigmond Pollner".)

### F19. Slide 24 caption wording
- Evidence: "Simulation with our measured thresholds, not measured" is a double use of "measured"; fine for sense but a listener may hear "measured".
- Fix: "Simulation with thresholds taken from our measured loops · nothing here was measured".

### F20. Slide 25: every claim traced, one wording point
- Evidence: 5374 spins (King 2023, F3 line 70), 88.8 % on a 100-image MNIST (H1 lines 28, 280; S5 line 122), 220 K (C5), 4.2 K TiO2 (F2 line 9) all agree with the chapters. The takeaway says "Shared: the energy function and the method"; the "method" is not shown in the figure.
- Fix: takeaway "Shared: the energy function · not shared: the device physics" (drops 4 words, no note change).

## Clean (no finding)
- Slides 1 to 5: no finding (numbers 415 TWh, 200 x, 20 W, 86 billion, 0.6 eV, 10^3 match NUMBERS.md rows; Labels and Graph points match the figures).
- Slide 8 and 10 and 14 and 15: no finding on numbers (2.79 ± 0.09 V, 0.29 ± 0.03 V, 61/58 ± 1 °C, 2.7 ± 0.4 K, η = 0.98 ± 0.01, 5.04 ± 0.09 / 5.17 ± 0.01 kΩ agree with settled rows 12, 13, 15 and NUMBERS rows 70 to 74, 87 to 89); notes match the rendered figures (only the label-order point F11 on 15).
- Slides 12, 13, 16, 17, 20, 27: numbers agree with settled rows 3 to 11, 15, 16; the 2p2 credit is present (F3 concerns slide 18 only). Slide 20 window arithmetic redone: 2.79 + 0.092 x 10 = 3.71, 0.29 + 0.67 x 10 = 6.99, 4.3 = 2.5 / 0.578; 4.7 kΩ: 3.22 to 3.44; 22 kΩ: 4.81 to 15.0: all agree with the table.
- Cross-references to slide numbers: slide 8 "backup 33", slide 10 "slide 5", slide 14 "slide 16 / slide 17", slide 16 "backup 30", backup 32 "slide 15": all correct for the new order. "Next" chain 1 to 22 and 25 to 28 correct.
- Whose data: 2p2 is credited on slides 16, 17, 26, 27, 28 (and its note on 16, 17, 27, 28); only slide 18 is missing it (F3).
- Language: no em dashes in the notes of slides 1 to 28; British spelling consistent; every note fits its word limit (my recount: 3078 words).
