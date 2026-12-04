# Final check, 26 Nov 2026 (final editor)

Inputs: INTEGRATION_REPORT.md, fragments/review_content.md (F1 to F20), fragments/review_layout_notes.md (L1 to L22).
Each finding was checked against the rendered slide, the spec, `_settled.md` or the raw simulation output before it
was fixed. A copy of the spec before this pass: `deck_spec.before_final.js`.
Rebuilt: `../Neuromorphic_VO2_talk.pptx` (34 slides, validation passed), `render/`, `../Speaker_script.pdf`,
`../Neuromorphic_VO2_talk.pdf`. make_script.py: "main part 20:00, 2354 words (about 19:37); every note fits its budget".

## The timing decision (F1, L1)
The main part was 26:30 of budgets. Six slides moved to backup, and they are not deleted. Every remaining note was
rewritten in labelled points and trimmed to a smaller budget.
- Moved to backup: the transition in context (was 11, now 29), non-linearity follows the power (was 13, now 30),
  R5C5 next to the group's devices (was 18, now 31), oscillator design in numbers (was 20, now 32), switch to neuron
  (was 22, now 33, retitled "from our switch to a spiking neuron"), Ising bridge (was 25, now 34).
- I followed the layout reviewer, not the content reviewer, on slide 22. Its Ising content ("inject at 2f, each phase
  is a spin: an Ising machine") went into the note of slide 17. Its integrate/fire/reset idea is now in slide 17's
  Picture point ("one oscillator: C charges, the switch fires and resets, like a neuron"). The neuron simulation (19)
  stays in the main part.
- Outlook order is now 17 coupled oscillators, 18 Max-Cut simulation, 19 neuron simulation, 20 four measurements.
- To restore a slide: set its `section` and `title` back (they are in `deck_spec.before_final.js`) and move its
  object into `main`. Backup count is 12, the DECK_API maximum.

## Findings handled

### Content review (review_content.md)
| # | Verdict | What was done |
|---|---|---|
| F1 time | fixed | See above. Budgets add up to 20:00; words/120 = 19:36. |
| F2 slide 26 row 4 | fixed (now slide 20) | Checked `G3b/results/l1_mismatch.json`: at a V_set mismatch of 0.03, df/f = 0.100, which locks at C_c/C = 10 and 20 %. At 0.10 it never locks. Row 4 now reads "10 % apart in frequency (3 % in V_set): 10 %". |
| F3 slide 18 credit to Pollner | fixed (now backup 31) | Row label "(device 2p2: supervisor's data)". Source line: "last row: supervisor's data (Pollner)". Note: "Whose data" point. |
| F4 slide 24, 207 kHz without a heat-memory caveat | fixed (now slide 19) | Source line: "instant switching, no heat memory". Takeaway: "Could suit edge sensing and small toy classifiers". Note Caveat: 207 kHz = a 4.8 µs period, shorter than our heat path. |
| F5 slide 21 overstated Max-Cut | fixed (now slide 17) | Checked C5 l. 6/64/95: optimum in 62 % of runs for the densest graph, > 42 % for 9 nodes, about 17 % for the worst graph. Takeaway: "VO₂ hardware [5]: maps of 3–6 nodes coloured; Max-Cut optimum in up to 62 % of runs". Note: "up to 62 % (densest graph), above 42 % at 9 nodes". |
| F6 slide 23, lines of one device on a mismatch axis | fixed (now slide 18) | Figure redrawn (`figures/exp_E1.py`). The labels are now "3 % = s.d. of 4 loops" and "8 % = fall of one device", moved above the top row of markers. The note says "one device" and "no real mismatch measured". |
| F7 slide 23, where 799/800 comes from | fixed | Checked `l2_maxcut.json`: N = 8, p = 0.99875. Takeaway: "(identical oscillators)". Note Numbers: "799 of 800 runs, identical oscillators". The 61 % at 20 nodes did not fit the word budget; it is in E1_sources.md. |
| F8 slide 22 title vs figure | fixed (now backup 33) | Title "from our switch to a spiking neuron". Takeaway marks 3.85 nJ as a "design value". The 5.6 fJ appears in the backup note as "about 6 fJ [4]". |
| F9 slide 26 labels | fixed (now slide 20) | (a) The note says "at 26 °C, a fit intercept". (b) "more than heat" removed. (c) Row 4 starts "Needs a 2nd switching device." |
| F10 slide 19 entered voltage | fixed | One rule on slides 16, 20 and backup 32: "design point 2.0 V entered (E = 4 V); start at 2.25 to 2.5 V". It is also in the slide 16 caption. The heat path is "inferred". |
| F11 label order | fixed | All 22 main notes are in vocabulary order, with no duplicate labels and 3 to 7 lines each (checked by script). |
| F12 "consistent" 0.201 vs 0.24 | fixed | The note now says "within 20 %". |
| F13 slide 6 title | fixed | "In a 30 nm gap the current can heat the VO₂ to its transition". |
| F14 "exact" | fixed | "Agree within 0.03 kΩ: accurate, but slow". |
| F15 slide 9 dashed line, slide 13 green line | fixed | Slide 9 Labels: "dashed line = jump to the LRS (top-left dot)". Slide 13 (now backup 30): "green = best line through 0". |
| F16 6 vs 6.5 K | fixed (backup 29) | Caption and note say "about 6 to 7 K (± 2 K) below bulk". |
| F17 missing Next bridges | fixed | Every main note except the last has a Next point. The chain was checked across the moved slides. |
| F18 2p2 used for more than relaxation | fixed | Acknowledgement: "used for the set-time and relaxation analysis". |
| F19 slide 24 caption | fixed | "Simulation, nothing measured (thresholds from our loops)". |
| F20 slide 25 takeaway | fixed (backup 34) | "Shared: the energy function · not shared: the device physics". |

### Layout and notes review (review_layout_notes.md)
| # | Verdict | What was done |
|---|---|---|
| L1 time | fixed | See above. |
| L2 slide 22 | fixed | Moved to backup 33 and retitled. Its note now explains the 1 2 3 steps. |
| L3 slide 24 note values | fixed (slide 19) | Checked on the render: 88 ± 2, 98.4 ± 0.9, 97 ± 2, 97 ± 3, 93 ± 9 %. All five rows and the green rate curve are now named in the note. The Message was rewritten. |
| L4 slide 16 title and notes | fixed (slide 14) | Title "Task 4 · Short pulses need far more power than the DC set" (one line). Note: one Axes point and one Labels point for both panels. Right caption kept (3 lines, fits). |
| L5 slide 18 title | fixed by the move | It is backup 31, one line. |
| L6 slide 17 order and colours | fixed (slide 15) | Labels name the orange dot, orange arrow, blue bar and shading. Meaning names the lower blue bars (4.4 to 29 ns at a 0.31 to 0.59 V offset; beyond 100 ns at 0.64 V). |
| L7 slide 19 | fixed (slide 16) | Single entered-voltage rule. The "90 kHz" stays on the slide caption only. Labels: "ticks at the top = clipped spikes". |
| L8 flow of Outlook | fixed | New order 17, 18, 19, 20 (see above). |
| L9 Next bridges | fixed | All main notes. |
| L10 slide 20 note ignores the table | fixed (backup 32) | Picture point for the table and the load lines. |
| L11 slide 26 note | fixed (slide 20) | Result lists measurements 2 to 4 in order. Capitalised. |
| L12 slide 27 | fixed (slide 21) | Starts with "[pause]", ends with "Next: Thank you." Title is now "Summary: a volatile VO₂ switch with strong self-heating", which states only the measured Joule heating and not a thermal trigger. |
| L13 small type in slide 11 and slide 5 figures | rejected for the main part | Slide 11 is now backup 29. Slide 5's sketch sub-labels repeat the text column on the left. Not redrawn, to avoid risk tonight. |
| L14 slide 6 gold | fixed | "Gold = Pt". |
| L15 slide 7 "exact" | fixed | Same as F14. |
| L16 slide 25 labels | fixed (backup 34) | Picture, Labels and Numbers in backup format. |
| L17 label order | fixed | Same as F11. |
| L18 digits for counted quantities | fixed in main notes | "2 kinds", "3 pulses", "4 loops", "5 devices", "8 oscillators". Titles stay in words. |
| L19 slide 13 note | fixed (backup 30) | |
| L20 slide 11 arrows | fixed (backup 29) | Both arrows named. Ea range given as 0.24 to 0.26 eV, rising to almost 0.30 eV. |
| L21 slide 28 | fixed | "Next: Questions welcome; backup slides 23 to 34 are ready." The "Set-up:" label used for thanks is gone (folded into Message). The proposed "Thanks:" label was rejected because it is not in the vocabulary. |
| L22 backup notes as prose | fixed | All 12 backup notes are now "[backup]", "Answers the questions:", "Short answer:", then labelled points (Picture, Axes, Graph, Numbers, Result, Meaning, Caveat, Whose data). The numbers of the old prose were kept. Two literature remarks of backup 27 were dropped: noise grows before the threshold, and R rises after the first thermal cycles. |

Totals: 42 findings listed (20 + 22). Three pairs are the same point (F1/L1, F11/L17, F14/L15), so there are 39 distinct
findings: 38 fixed, 1 rejected (L13). The "Thanks:" label proposal of F11 was also rejected.

## Final slide list (main part)
| # | Title | Budget | Words / limit |
|---|---|---|---|
| 1 | Neuromorphic electronics: VO₂ nanogap memristors | 0:25 | 50 / 50 |
| 2 | Computers move data; brains compute where they store | 0:55 | 103 / 110 |
| 3 | A neural network needs two devices: one stores, one fires | 0:50 | 100 / 100 |
| 4 | Contents | 0:25 | 47 / 50 |
| 5 | VO₂ turns from an insulator into a metal near 67 °C | 0:50 | 100 / 100 |
| 6 | In a 30 nm gap the current can heat the VO₂ to its transition | 0:50 | 99 / 100 |
| 7 | Task 1 · DC set-up: two voltage readings give bias and current | 1:00 | 120 / 120 |
| 8 | Task 2 · The device switches on at 2.8 V and off at 0.3 V | 1:05 | 129 / 130 |
| 9 | Task 2 · Only the lowest-resistance device switched below 4 V | 0:40 | 79 / 80 |
| 10 | Task 3 · The resistance falls about a thousandfold at 61 °C | 1:20 | 150 / 160 |
| 11 | Tasks 2 + 3 · A thermal set would need a hot spot | 1:25 | 167 / 170 |
| 12 | Task 4 · Pulsed set-up: the transmitted pulse gives R(t) | 0:55 | 105 / 110 |
| 13 | Task 4 · On a resistor, pulsed and DC agree to 2.5 % | 0:55 | 110 / 110 |
| 14 | Task 4 · Short pulses need far more power than the DC set | 1:20 | 159 / 160 |
| 15 | Task 4 · Device 2p2 recovers in 0.1–1 µs; a readout slows it | 1:20 | 159 / 160 |
| 16 | Task 5 · Our loop predicts an oscillator near 55 kHz (model) | 1:25 | 166 / 170 |
| 17 | Coupled oscillators settle into phases that encode the answer | 0:50 | 100 / 100 |
| 18 | Simulation: our oscillators could cut a graph, if they matched | 0:45 | 90 / 90 |
| 19 | Simulated: our switch spikes, rate-codes and classifies | 0:45 | 90 / 90 |
| 20 | Four measurements on this chip would test our open points | 0:45 | 87 / 90 |
| 21 | Summary: a volatile VO₂ switch with strong self-heating | 0:50 | 98 / 100 |
| 22 | Thank you | 0:25 | 46 / 50 |

**Total main part: 20:00 of budgets; 2354 words = 19:37 at 120 words per minute.**
Backup (12): 23 filament, 24 pulse powers, 25 recovery at higher readout, 26 error budget, 27 V_set fell, 28 what each
± means, 29 transition in context, 30 non-linearity follows the power, 31 R5C5 vs the group's devices, 32 oscillator
design, 33 switch to a spiking neuron, 34 oscillators and annealers share one Ising energy.

## Cross-references updated
- Slide 8 source: backup 33 -> 27.
- Slide 12 source: slides 16/17 -> 14/15.
- Slide 14 caption: backup 30 -> 24.
- Backup 26: "slide 15" -> 13 (table note and note).
- Backup 28 source: backup 30 -> 24.
- Contents item 7: "Coupled oscillators, two simulations, next measurements".
- Header comment of deck_spec.js, README.md slide count, DECK_API.md summary slide number. A note at the top of
  ../STORYLINE.md gives the final order; the slide numbers further down that file are older (not rewritten).

## What remains doubtful
1. There is no slack. Most notes sit at 95 to 100 % of their budget (slides 1, 3, 5, 7, 13, 15, 18, 19 at 100 %).
   20:00 of budgets leaves no time for pointing or slide changes. Rehearse with a clock. If it runs long, skip slide 19
   (0:45) or slide 9 (0:40); their Next bridges still read correctly.
2. Slide 19 (neuron simulation) has no integrate/fire/reset picture of its own. That idea now comes only from
   slide 17's "one oscillator" panel and slide 3. If an examiner asks, go to backup 33.
3. Slide 18: the drawn 8-node graph is a new random instance (seed 11), not one of the 8 graphs behind "799 of 800".
   Success falls to 61 ± 7 % at 20 nodes. This is not on the slide.
4. Slide 19: 207 kHz (current source) against about 55 kHz (slide 16, 10 kΩ drive) is explained only by the
   caption "left: current input".
5. Slide 20: the 10 V limit is from the manual. The 10 to 16 V needed for R5C5 is an extrapolation from 2p2, which
   has no DC loop.
6. Backup 32: "the larger reset current of one loop, 0.96 mA". `_settled.md` row 11 says loop 2. The promoted note
   said "our third loop (cycle 2 in the report)". The loop number is left out on purpose.
7. Figure captions stay 12 pt (design choice from earlier rounds). The small type inside figures on slide 5 and
   backup 29 is unchanged (L13).
8. ../Cheat_sheet.pdf was not rebuilt and was not checked for slide numbers. The Google Slides copy in Drive is older than this deck (no upload allowed). README now says so.
9. NUMBERS.md still has no rows for the numbers of slides 18 to 20 (they are in fragments/E1_sources.md to E4_sources.md).

## Full version (operator's request)
The operator asked for the five former backup slides and the expansion slides in the main part. This is that version.
The 20-minute version stays as it was: `deck_spec.20min.js`, `../Neuromorphic_VO2_talk_20min.pptx` (+ PDF),
`../Speaker_notes_20min.pdf`. The full version is `deck_spec.js`, `../Neuromorphic_VO2_talk.pptx`,
`../Neuromorphic_VO2_talk.pdf` and `../Speaker_script.pdf`.

What changed in `deck_spec.js`:
- Six slides moved from backup into the main part: 11, 13, 18, 20, 22, 25. "Backup: " is gone from their titles; they
  have a task prefix where the brief gave one. Slide content (captions, takeaways, sources, table notes) is the
  final editor's version; only the notes are new.
- The notes of the six are in main-talk format. They start from the integration-pass notes and carry the final
  editor's corrections: F3 (slide 18: a "Whose data" point for the 2p2 row), F8 (slide 22: 3.85 nJ "stored in C",
  a design value; brain "about 6 fJ per synaptic event"), F15 (slide 13: green right = best line through 0), F16 (slide 11: 6 to 7 K, ± 2 K),
  F20 (slide 25: shared energy, not shared physics), L10 (slide 20: a Picture point for the table and load lines),
  L16 (slide 25: Picture, Labels, Numbers), L19 (slide 13: circles = data, green left = linear fit; the Vc number moved into Graph), L20 (slide 11: both arrows; Ea 0.24 to 0.26 eV, rising
  to almost 0.30 eV). Slide 20 uses the single entered-voltage rule of F10 and keeps "probably latched".
- Their question-and-answer notes are appended to `PROMOTED_BACKUP_NOTES.md`, under "Question-and-answer notes (final
  versions, 26 Nov)". In the non-linearity note, "(slide 20)" became "(slide 26)".
- Next points changed: 10 ("How does 61 °C compare?"), 11, 12 ("Power or voltage?"), 13, 17 ("Against the group's
  devices."), 18, 19 ("The design in numbers."), 20, 21 ("One oscillator as a neuron."), 22, 23 ("The neuron,
  simulated."), 24 ("Quantum annealers."), 25.
- Slide 21 note: the Ising sentence is gone (slide 25 now covers it). The note keeps the three steps (the wiring is
  the problem, the settling is the computation, the phases are the answer) and one short line on injection at 2f.
  The neuron phrase is gone from its Picture point, because slide 22 now shows the neuron.
- Cross-references: slide 8 source backup 27 -> 33; slide 14 source slides 14/15 -> 16/17; slide 16 caption
  backup 24 -> 30; backup 32 table note and note "slide 13" -> 15; backup 34 source backup 24 -> 30; slide 28
  "backup slides 29 to 34". Contents item 7: "Coupled oscillators, neuron, quantum link, next steps" (one line).
  Also changed: the header comment of deck_spec.js, ../../README.md, a top note in ../STORYLINE.md, and the summary
  slide number in DECK_API.md.
- No other budget was cut and nothing else moved to backup.

Build: 34 slides, validation passed. make_script.py: "main part 24:05, 2835 words (about 23:38 at 120 wpm); every note
fits its budget". A stricter check also passes on all 28 main notes: words ≤ 2 × the budget in seconds, labels from the
vocabulary in order with no duplicates, 3 to 7 lines, no em dash or backtick. I looked at all four contact sheets and
at slides 4, 11, 13, 18, 20, 22 and 25 on their own (slides 17, 21, 23, 24 and 26 on the sheets). Titles are at most two lines (only slide 18 uses two). Nothing overflows.

### Final slide list (main part)
| # | Title | Budget | Words / limit |
|---|---|---|---|
| 1 | Neuromorphic electronics: VO₂ nanogap memristors | 0:25 | 50/50 |
| 2 | Computers move data; brains compute where they store | 0:55 | 103/110 |
| 3 | A neural network needs two devices: one stores, one fires | 0:50 | 100/100 |
| 4 | Contents | 0:25 | 47/50 |
| 5 | VO₂ turns from an insulator into a metal near 67 °C | 0:50 | 100/100 |
| 6 | In a 30 nm gap the current can heat the VO₂ to its transition | 0:50 | 99/100 |
| 7 | Task 1 · DC set-up: two voltage readings give bias and current | 1:00 | 120/120 |
| 8 | Task 2 · The device switches on at 2.8 V and off at 0.3 V | 1:05 | 129/130 |
| 9 | Task 2 · Only the lowest-resistance device switched below 4 V | 0:40 | 79/80 |
| 10 | Task 3 · The resistance falls about a thousandfold at 61 °C | 1:20 | 149/160 |
| 11 | Task 3 · The transition in context, and the activation energy | 0:40 | 78/80 |
| 12 | Tasks 2 + 3 · A thermal set would need a hot spot | 1:25 | 167/170 |
| 13 | Tasks 2 + 3 · Below 0.8 P_set the non-linearity follows the power | 0:40 | 80/80 |
| 14 | Task 4 · Pulsed set-up: the transmitted pulse gives R(t) | 0:55 | 105/110 |
| 15 | Task 4 · On a resistor, pulsed and DC agree to 2.5 % | 0:55 | 110/110 |
| 16 | Task 4 · Short pulses need far more power than the DC set | 1:20 | 159/160 |
| 17 | Task 4 · Device 2p2 recovers in 0.1–1 µs; a readout slows it | 1:20 | 159/160 |
| 18 | Tasks 2–4 · R5C5 next to the group's published nanogap devices | 0:40 | 79/80 |
| 19 | Task 5 · Our loop predicts an oscillator near 55 kHz (model) | 1:25 | 167/170 |
| 20 | Task 5 · The oscillator design in numbers | 0:40 | 78/80 |
| 21 | Coupled oscillators settle into phases that encode the answer | 0:50 | 99/100 |
| 22 | From our switch to a spiking neuron | 0:40 | 80/80 |
| 23 | Simulation: our oscillators could cut a graph, if they matched | 0:45 | 88/90 |
| 24 | Simulated: our switch spikes, rate‑codes and classifies | 0:45 | 89/90 |
| 25 | Oscillators and annealers share one Ising energy | 0:45 | 90/90 |
| 26 | Four measurements on this chip would test our open points | 0:45 | 87/90 |
| 27 | Summary: a volatile VO₂ switch with strong self-heating | 0:50 | 98/100 |
| 28 | Thank you | 0:25 | 46/50 |

**Total main part: 24:05 of budgets (20:00 + 5 × 0:40 + 0:45); 2835 words = 23:38 at 120 words per minute.**
Backup (6): 29 filament, 30 pulse powers, 31 recovery at higher readout, 32 error budget, 33 V_set fell, 34 what each
± means.

### If the talk must be shorter
Skip these four first. They are the former backup slides with the least new information, and each skip saves 0:40.
For each one, the slide before it needs a different Next sentence:
1. Slide 20, the design in numbers (slide 19 already gives R_S > 4.3 kΩ and the 2.0 V rule). On 19, say "Many such oscillators".
2. Slide 18, R5C5 next to the group's devices. On 17, say "Task 5: an oscillator".
3. Slide 13, non-linearity follows the power (slide 12 already says "mostly Joule heating"). On 12, say "Task 4: pulses".
4. Slide 11, the transition in context (slide 10 already gives 61 °C and the 5 K to the group's device). On 10, say
   "Now R tells us the temperature".
Skipping all four saves 2:40 and leaves 21:25 of budgets, still not 20:00. To get further down, skip slide 24 (neuron
simulation, 0:45) as well, which leaves 20:40 (on slide 23, say "Quantum annealers"). For exactly 20:00, use the saved 20-minute deck: it has rewritten,
shorter notes and is not this deck with slides skipped.

### Doubtful points, updated
- Point 2 of "What remains doubtful" is resolved. Slide 22 now shows integrate, fire and reset in the main part.
- Points 3 to 6, 8 and 9 still hold. Their slide numbers in the full version: Max-Cut simulation 23, neuron
  simulation 24, four measurements 26, oscillator design 20. The neuron simulation (24) comes after the 55 kHz slide
  (19), so the 207 kHz against 55 kHz point (4) still rests only on the caption "left: current input".
- No slack: slides 1, 3, 5, 7, 13, 15, 22 and 25 sit exactly at their word limit.
- ../Cheat_sheet.pdf was not rebuilt and still uses older slide numbers.
