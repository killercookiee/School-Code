# Integration report (26 Nov 2026)

## First: the main part is too long for a 20-minute slot
The time budgets of the 28 main slides add up to **26:30**. The notes hold 3078 words, which is **about 25:40** at
120 words per minute. Every note fits its own budget, but the total is 6:30 over a 20-minute talk. I did not cut
slides or budgets on my own: the brief fixed 28 main slides. The operator must decide tonight.
Slides that could be skipped, or moved back to backup, with the seconds each saves:

| Slide | Budget | Note |
|---|---|---|
| 11 The transition in context | 0:40 | was backup; slide 10 already gives 61 °C and its error |
| 13 Below 0.8 P_set the non-linearity follows the power | 0:40 | was backup; slide 12 already says "mostly Joule heating" |
| 18 R5C5 next to the group's devices | 0:40 | was backup |
| 20 The oscillator design in numbers | 0:40 | was backup; slide 19 already gives R_S > 4.3 kΩ and 2.0 V |
| 22 From our switch to a neuron and to Ising machines | 0:50 | was backup; slides 24 and 25 overlap with it |
| 23 to 26, the four new Outlook slides | 4 × 0:45 | new today |

Skipping all of these saves 6:30 and gives exactly 20:00 (the deck as it was before today, with the new notes).
A middle way: skip 11, 13, 18, 20 (2:40) and two of the four new slides (1:30): 22:20.

## Final slide list (main part)
Words / limit: words of the note, labels included and "[pause]" left out, against 2 words per second of the budget.

| # | Section | Title | Budget | Words / limit |
|---|---|---|---|---|
| 1 | Motivation | Neuromorphic electronics: VO₂ nanogap memristors | 0:25 | 50 / 50 |
| 2 | Motivation | Computers move data; brains compute where they store | 1:05 | 116 / 130 |
| 3 | Motivation | A neural network needs two devices: one stores, one fires | 0:50 | 100 / 100 |
| 4 | Motivation | Contents | 0:30 | 57 / 60 |
| 5 | Background | VO₂ turns from an insulator into a metal near 67 °C | 0:55 | 108 / 110 |
| 6 | Background | In a 30 nm gap the current heats the VO₂ to its transition | 0:55 | 106 / 110 |
| 7 | Task 1 | Task 1 · DC set-up: two voltage readings give bias and current | 1:10 | 136 / 140 |
| 8 | Task 2 | Task 2 · The device switches on at 2.8 V and off at 0.3 V | 1:20 | 158 / 160 |
| 9 | Task 2 | Task 2 · Only the lowest-resistance device switched below 4 V | 0:40 | 79 / 80 |
| 10 | Task 3 | Task 3 · The resistance falls about a thousandfold at 61 °C | 1:30 | 161 / 180 |
| 11 | Task 3 | Task 3 · The transition in context, and the activation energy | 0:40 | 80 / 80 |
| 12 | Task 3 | Tasks 2 + 3 · A thermal set would need a hot spot | 1:40 | 192 / 200 |
| 13 | Task 3 | Tasks 2 + 3 · Below 0.8 Pset the non-linearity follows the power | 0:40 | 80 / 80 |
| 14 | Task 4 | Task 4 · Pulsed set-up: the transmitted pulse gives R(t) | 1:00 | 113 / 120 |
| 15 | Task 4 | Task 4 · On a resistor, pulsed and DC agree to 2.5 % | 1:05 | 130 / 130 |
| 16 | Task 4 | Task 4 · Short pulses need more power: no set at 1.6 mW (R5C5), set at 4 to 5 mW (device 2p2) | 1:35 | 189 / 190 |
| 17 | Task 4 | Task 4 · Device 2p2 recovers in 0.1–1 µs; a readout slows it | 1:35 | 186 / 190 |
| 18 | Task 4 | Tasks 2–4 · R5C5 next to the group's published nanogap devices | 0:40 | 80 / 80 |
| 19 | Task 5 | Task 5 · Our loop predicts an oscillator near 55 kHz (model) | 1:40 | 198 / 200 |
| 20 | Task 5 | Task 5 · The oscillator design in numbers | 0:40 | 80 / 80 |
| 21 | Outlook | Coupled oscillators settle into phases that encode the answer | 0:40 | 75 / 80 |
| 22 | Outlook | From our switch to a neuron and to Ising machines | 0:50 | 97 / 100 |
| 23 | Outlook | Simulation: our oscillators could cut a graph, if they matched | 0:45 | 90 / 90 |
| 24 | Outlook | Simulated: our switch spikes, rate‑codes and classifies | 0:45 | 86 / 90 |
| 25 | Outlook | Our oscillators and quantum annealers share one Ising energy | 0:45 | 88 / 90 |
| 26 | Outlook | Four measurements on this chip would test our open points | 0:45 | 89 / 90 |
| 27 | Summary | Summary: a volatile VO₂ threshold switch that heats itself | 1:00 | 117 / 120 |
| 28 | Summary | Thank you | 0:25 | 37 / 50 |

Total of the budgets: 26:30. Total words / 120: about 25:40. make_script.py: "every note fits its budget".
Backup slides: 29 filament (was 21), 30 pulse powers (was 22), 31 recovery at higher readout (was 23),
32 error budget (was 25), 33 V_set fell with use (was 26), 34 what each ± means (was 30). Their notes stay
"[backup]" prose (questions, short answer, material): they were not part of this task.

## What I changed
- `apply_notes.py` (notes_A, notes_B into slides 1 to 24), then `insert_expansion.py` (E1 to E4 before the summary).
  A copy of the spec before both: `deck_spec.before_integration.js`.
- Cross-references to the new numbers: slide 8 source "backup 26" -> 33; slide 14 source "slide 14 / slide 15" -> 16 / 17;
  slide 16 left caption "backup 22" -> 30; slide 32 note "±40 % of slide 13" -> 15; slide 34 source "backup 22" -> 30;
  the "// N (was M)" comments from slide 23 on.
- Next chain: slide 15 and 16 had their "Next" inside another point; now on its own line. Slide 21 now starts with
  "[pause]" (opens the Outlook part). E3 (25) "Next: the summary" -> "Next: what to measure next."; E4 (26) gets
  "Next: to sum up." (two words trimmed elsewhere in it).
- Figure labels checked against the assets: E1 note now says "grey dashed = uncut, green dashed = the cut"; E3 and E4
  say "pink" for the line and stripe that are pink in the figures (the E4 source line too: "pink: Pósa 2023").
  Slide 11 note now explains the orange/blue points and the green fits.
- Settled row 16: slide 22 said 3.9 nJ; now 3.85 nJ. E2 (24) said "≥ 3.85 nJ"; the "≥" is gone, so both slides name
  the capacitor energy only, as _settled.md asks.
- E2 (24): the figure caption now says "left: current-source input", so 207 kHz does not clash with ~55 kHz on slide 19.
- Lightened for the main talk: slide 20 note paragraph cut to two lines (the full text appended to
  PROMOTED_BACKUP_NOTES.md); slide 11 left caption shortened to one message.
- Contents (4): item 7 text "Coupled oscillators, simulations, quantum link, next steps" (was two lines).
- Summary (27): a takeaway line for the outlook ("Not measured: an oscillator near 55 kHz (model); networks need matched
  devices (simulation)") fills the empty band; note rewritten (Meaning point for the outlook; "would need a hot spot").
- `make_script.py`: a "[pause] Label: text" line now gets its bold label too; the intro text says the notes are points.
- Slide 20's table note is 14 pt (new optional `noteSize` in build_deck.js, documented in DECK_API.md).
- Header comment of deck_spec.js, notes paragraph of DECK_API.md (and "slide 18" -> 27 for the summary tiles), top note of ../STORYLINE.md, README.md slide count.
- Rebuilt: ../Neuromorphic_VO2_talk.pptx (34 slides, validation passed), render/, ../Speaker_script.pdf,
  ../Neuromorphic_VO2_talk.pdf (copied from render/).

## Looked at
All four contact sheets and slides 4, 11, 13, 18, 20, 22 to 27 one by one. No overflow, no overlap, titles at most two
lines (slides 16 and 18 use two).

## Not resolved
1. Total time 26:30 against 20 minutes (above).
2. Slides 1, 3, 11, 13, 15, 18, 20, 23 are exactly at their word limit; any added word puts them over.
3. E2 (24): 207 kHz (current source) against ~55 kHz on slide 19 (10 kΩ drive) is only on the slide caption; the
   note has no words left to say it. Be ready to explain it.
4. E1 (23): the solved 8-node graph is a new random instance (seed 11), not one of the 8 graphs behind "799 of 800".
   The 8 % fall is the drift of one device, used as if it were a fixed mismatch between two devices.
5. E3 (25): 5374 spins is King 2023; 88.8 % is a 100-image MNIST test, no speed-up claimed. No settled row covers them.
6. E4 (26): the measured point at 25.9 °C is a fit intercept; the 10 V limit is from the manual; R5C5 would probably
   not set at that limit.
7. The Google Slides copy named in README.md is older than this deck; it was not re-uploaded (no upload allowed).
8. Figure captions and table notes are 12 pt in build_deck.js on every slide, including the main slides 11, 15 to 17
   and 19 to 24 (a design choice from the earlier rounds, below the 14 pt the brief asks for). Only slide 20's note was
   raised to 14 pt (new optional field `noteSize`); changing all captions would need a full re-layout.
9. NUMBERS.md has no entries for the numbers of E1 to E4 (slides 23 to 26); their sources are in
   fragments/E1_sources.md to E4_sources.md.
10. Not explained in the notes (they are at their word limit): slide 13, the green "best line through 0" on the right;
   slide 9, the orange dashed line up to the set point.
