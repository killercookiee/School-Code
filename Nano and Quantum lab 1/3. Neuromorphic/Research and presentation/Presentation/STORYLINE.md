> **26 Nov 2026, full version (operator's request; FINAL_CHECK_26NOV.md, "Full version"): 28 main slides (24:05 of budgets), 6 backup slides.** Main: 1-10 as below, 11 the transition in context, 12 thermal set needs a hot spot, 13 non-linearity follows the power, 14-17 Task 4 (pulsed set-up, its test, set, recovery), 18 R5C5 next to the group's devices, 19 Task 5 oscillator, 20 oscillator design in numbers, 21 coupled oscillators, 22 from our switch to a spiking neuron, 23 Max-Cut simulation, 24 neuron simulation, 25 oscillators and annealers share one Ising energy, 26 four measurements, 27 summary, 28 thank you. Backup 29 filament, 30 pulse powers, 31 recovery at higher readout, 32 error budget, 33 V_set fell, 34 what each ± means. The 20-minute version (next note) is kept as build/deck_spec.20min.js and ../Neuromorphic_VO2_talk_20min.pptx.

> **26 Nov 2026, final edit (FINAL_CHECK_26NOV.md): 22 main slides (20:00), 12 backup slides.** Main: 1-10 as below, 11 thermal set needs a hot spot, 12-15 Task 4, 16 Task 5, 17 coupled oscillators, 18 Max-Cut simulation, 19 neuron simulation, 20 four measurements, 21 summary, 22 thank you. Backup 23-28 as before (filament, pulse powers, recovery, error budget, V_set fell, what each ± means), 29 transition in context, 30 non-linearity follows the power, 31 R5C5 vs the group, 32 oscillator design, 33 switch to a spiking neuron, 34 Ising energy. Slide numbers further down this file refer to older versions.

> **26 Nov 2026, later: 28 main slides, 6 backup slides; speaker notes are now labelled points** ("Label: text" per
> line, see `build/DECK_API.md`). Main part: 1-4 motivation and contents, 5-6 background, 7 Task 1, 8-9 Task 2,
> 10-13 Task 3 (R(T), the transition in context, thermometer, power against voltage), 14-18 Task 4 (pulsed set-up,
> its test, set, recovery, comparison table), 19-20 Task 5 (oscillator, design in numbers), 21-26 Outlook (coupled
> oscillators, neuron and Ising machines, then four new slides: Max-Cut simulation, spiking-neuron simulation, the
> shared Ising energy with quantum annealers, four measurements to do next), 27 summary, 28 thank you; backup 29-34.
> Time budgets of the main part add up to 26:30 (see `build/INTEGRATION_REPORT.md`). The table below is older.

> **26 Nov 2026: the deck now follows the five tasks of the lab** instead of Methods / Results. Order of the main part:
> 1-6 motivation and background, 7 Task 1 (DC set-up and its test), 8-9 Task 2 (loops), 10 Task 3 (R(T)), 11 Tasks 2 + 3
> (thermometer), 12-15 Task 4 (pulsed set-up, its test, set, recovery), 16-17 Task 5 (oscillator), 18-19 summary.
> Slide numbers 8 to 13 in the text below are the OLD ones: old 8, 9 -> new 12, 13; old 10, 11, 12, 13 -> new 8, 9, 10, 11.
> The previous spec is kept as `build/deck_spec.before_task_order.js`.

# Storyline of the talk (version 2, after review round 2 and the finishing pass)

**Talk:** 20 minutes + 10 minutes of discussion, graded on: structure, introduction, methodology, own
results, conclusion, visual quality and formal aspects (`_workstation/TALK_GUIDELINES.md`).
**Audience:** the group that built the exercise (VO2 and oxide memristors, fast pulsed switching, noise).
**One-sentence message:** *A VO2 nanogap switch has what the firing element of a neuron needs: a threshold
and a reset of its own. We measured the threshold loop and the transition on our own device, evaluated the
dynamics (set time below 30 ns, recovery in 0.1 to 1 µs under the readout) on our supervisor's data of another
device of the same chip, and used the numbers to predict the oscillator that comes next.*

The list and the order of the 19 main slides did not change in round 2 or in the finishing pass; titles, numbers,
notes and time budgets did (see "Changes in the finishing pass" and "Changes in review round 2" below). The
finishing pass added one backup slide (30).

**Arc:** the problem (computing moves data; brains do not) -> the building block (a volatile switch) -> the
material that provides it (VO2) -> how we measured it (slow and exact; fast and time-resolved, with a check)
-> what we found (threshold loop, transition temperature, the role of heat, switching times) -> what our
numbers predict (an oscillator) -> where it leads (networks that compute) -> summary and next steps.

Rule for the two things that did not work: each appears once, inside a positive statement, never as its own
slide. (a) Four of five devices did not switch below 4 V: the one that switched has the lowest resistance
and warmed most per milliwatt (slide 11), which leads to the heat analysis. (b) Our device did not switch under a 333 ns pulse: it is one
half of the comparison "short pulses need more power" (slide 14), beside the supervisor's device that did.
Every result of device 2p2 is labelled "supervisor's data, own evaluation" on the slide.

The deck is `build/deck_spec.js` (19 main slides, 11 backup slides); the footer shows the six parts.

| # | Time | Section | Title = message | Picture | On the slide | Needs from research |
|---|---|---|---|---|---|---|
| 1 | 0:25 | Motivation | Neuromorphic electronics: VO2 nanogap memristors | `photo_setup_labeled` | subtitle writes out "vanadium dioxide (VO2)"; name, lab partner and pair, course, affiliation, date | |
| 2 | 1:05 | Motivation | Computers move data; brains compute where they store | `von_neumann_vs_neuromorphic` | three cards: 415 TWh (1.5 %, 2024), ≈ 200 × for an off-chip (DRAM) memory access against one multiply-add, ≈ 20 W for 86 billion neurons | A1 (checked): IEA 2025, Sze 2017, Mehonic 2022, Azevedo 2009 |
| 3 | 0:50 | Motivation | A neural network needs two devices: one stores, one fires | `synapse_vs_neuron_iv` ("nothing stored" at zero voltage) | "our VO2 device is the second kind, volatile: it has a set voltage V_set and a reset voltage V_reset"; HRS, LRS in the sketch | course references [1], [2], [3] on the source line |
| 4 | 0:30 | Motivation | Contents | `three_families` (larger: 93 %) | the six parts, one line each; CMOS written out | |
| 5 | 0:55 | Background | VO2 turns from an insulator into a metal near 67 °C | `vo2_transition` ("electrons delocalised") | insulator: V–V pairs and electron repulsion, gap about 0.6 eV; metal: delocalised electrons; first order: lattice and electrons change together, jump about 10³ in films, hysteresis; "IMT" written out; bulk 340 K ≈ 67 °C | B1 (checked): Pouget 2021 |
| 6 | 0:55 | Background | In a 30 nm gap the current heats the VO2 to its transition | `device_nanogap` | Pt on Ti, gap ≈ 30 nm, film 50 nm (stack as in the lab manual, Fig. I.3.1b; "substrate †": not shown there); mainly self-heating (lab manual), in the group's published devices the electric field also lowers the resistance; volatile; HRS and LRS written out | B3 (checked): lab manual p. 4, Pósa 2023 |
| 7 | 1:10 | Methods | DC set-up: two voltage readings give the bias and the current | `circuit_dc` + `photo_chip_labeled` | V_bias = V_AI0 − V_AI1, I = V_AI1 / R_S; R_S = 2.170 ± 0.005 kΩ; R5C5 = row 5, column 5; Peltier stage and PT-1000 platinum sensor; AO0, AI0, AI1 written out | G1 |
| 8 | 1:00 | Methods | Pulsed set-up: the transmitted pulse gives R(t) in 10 ns steps | `circuit_pulsed` (wide) | V_trans / V_in = η 2Z0 / (2Z0 + R), so R(t) = 2 Z0 (η V_in / V_trans − 1); Z0, η = 0.98 ± 0.01, V_in, V_trans defined; "raw samples on slide 14, 50 ns average on slide 15"; said: anything faster we cannot resolve | G1 |
| 9 | 1:05 | Methods | On a resistor the pulsed method reproduces DC to 2.5 % | `pulse_sequence` + `pulse_smd_resistance` | three pulses per shot; delay, set time, t50 defined; pulsed 5.04 ± 0.09 kΩ against DC 5.17 ± 0.01 kΩ: 2.5 % apart, within the uncertainty; +7 % and +10 % above the nominal value (open); a static check at 5 kΩ: in the HRS (50 kΩ) the pulsed error is about 10 % | X2 (checked) |
| 10 | 1:20 | Results | The device switches on at 2.8 V and off at 0.3 V | `iv_loop_r5c5` (loop 1 of 4: set at 2.90 V) | cards: V_set = 2.79 ± 0.09 V, V_reset = 0.29 ± 0.03 V (mean ± s.d. of four loops; V_set fell from 2.90 to 2.67 V; drive steps 0.05 and 0.02 V); load line; LRS bias stays at 0.23–0.30 V; volatile | B3 |
| 11 | 0:40 | Results | Only the lowest-resistance device switched below 4 V | `iv_five_devices` | 0.26 ± 0.02 mW in R5C5 before the set; ≤ 0.20 mW in the other four; 52.3 ± 0.4 kΩ (5 Nov) against 83–91 kΩ; R5C5 also warmed most per milliwatt (our estimate) | G2a (own analysis) |
| 12 | 1:30 | Results | The resistance falls about a thousandfold at 61 °C | `rt_r5c5` (redrawn for its slot) | 61 ± 1 °C heating, 58 ± 1 °C cooling, hysteresis 2.7 ± 0.4 K (between the steepest slopes 3.4 K); 54.3 ± 0.3 kΩ → 60 ± 5 Ω with the leads; about 5 K (± 2 K) below the group's nanogap device on heating, equal within error on cooling; one run, ≈ 5 K/min; ±1 °C is the reproducibility, the absolute scale has ±2 K more; 6.5 ± 2 K below the bulk 340 K (said) | X2 (checked), B2, B6 |
| 13 | 1:40 | Results | Device as thermometer: a thermal set would need a hot spot | `thermometer_teff_power` (redrawn for its slot; "16–23 K below") | R_th = 60 ± 6 K/mW; T_eff = 44 ± 1 °C at the set, a resistance-weighted mean (other calibrations give 38 to 44 °C); reset at 0.201 ± 0.001 mW in 3 of 4 loops (a hot spot at 58 °C needs 0.24 ± 0.02 mW); dashed: ≈ 1.9 × the mean rise (inferred); takeaway "only 44 °C on average at the set: the hot spot is inferred, a field contribution not excluded" | G2a (own analysis, checked), B3 |
| 14 | 1:35 | Results | Short pulses need more power: no set at 1.6 mW (R5C5), set at 4 to 5 mW (device 2p2) | `pulse_r5c5_no_switch` + `relax_2p2_set` | R5C5: 1.5–1.6 mW for 333 ns (one shot), ≈ 9 V = 2 × the entered 4.5 V (reason in the figure), no switch, R 12 to 20 % below the 62 kΩ of longer low-voltage readings; 2p2 (supervisor's data): set at 3.8–4.7 mW after 30 ns on the flat top (15 shots: 37 ± 5 ns, s.d.; halving in 1–3 samples), no switch at 2.3–2.9 mW (ranges over our evaluations) | `_settled.md` rows 3, 4; B4, G2b (checked) |
| 15 | 1:35 | Results | Device 2p2 recovers in 0.1–1 µs, slower at a higher readout | `relax_2p2_recovery` + `time_scales_ladder` | t50 = 0.12 ± 0.03 µs (8 shots, 0.6–0.95 V entered, about 2× on the device), ≈ 1.0 ± 0.2 µs at 2.0 V (one shot); "our reading: the readout heats, so these are upper bounds"; the group's own result that a readout offset slows the reset [8]; recovery just resolved, set only bounded; published 30 nm gaps: 15–30 ps, 600 ps (in the picture) | X2, B4, B6 (checked): Schmid 2024, Pollner 2026 (arXiv version) |
| 16 | 1:40 | Outlook | Our measured loop predicts an oscillator near 55 kHz (model) | `circuit_task5_manual` + `task5_predicted_trace` ("period 18.6 µs: 54 kHz") | Task 5 as the lab manual prescribes it; R_S > 4.3 ± 0.2 kΩ (the group's devices: > 4.5 kΩ [8]) and an EMF E of 3.7 to 7.0 V; enter V_e = 2.0 V (with margin: up to 2.5 V); 4 V would probably latch the LRS; ≈ 54 kHz with 0.1 nF of cable, 59 kHz without; between 40 and 70 kHz over the drift of V_set; slower or none if the slow heat path matters (said as the weak point: the model assumes that the device forgets its heat between two spikes) | `_settled.md` rows 1, 2; W1 (checked); lab manual pp. 24–25; Pollner 2026 |
| 17 | 0:40 | Outlook | Coupled oscillators settle into phases that encode the answer | `oscillator_to_computer` (wide) | coupled VO2 oscillators coloured maps (3–6 nodes) and solved Max-Cut (4–9 nodes) [5]; Max-Cut written out; "device at 220 K" in the source line | C4, C5, E1 (checked) |
| 18 | 1:00 | Summary | Summary: a volatile VO2 threshold switch that heats itself | four tiles: `thumb_loop`, `thumb_rt`, `thumb_thermometer`, `thumb_recovery` | the four results (loop: mean of four loops; "a thermal set would need a hot spot"; device 2p2, supervisor's data: set ≤ 30 ns at 4 to 5 mW, recovery 0.1 to 1 µs at a readout of 0.6 to 2 V); next: Task 5 at 2.0–2.5 V entered (model: ≈ 55 kHz, between 40 and 70 kHz), then couple two; source: one of five devices, one thermal cycle | |
| 19 | 0:25 | Summary | Thank you (acknowledgements and references) | dark slide | lab partner; Zsigmond Pollner, supervisor of the measurement (guidance, set-up, the 2p2 data set); András Halbritter and Tímea Török; Nanosensors Laboratory, HUN-REN Centre for Energy Research (made the samples; Institute of Technical Physics and Materials Science); the five course references, the two device papers and Pollner 2026 [8] | bib files; lab manual p. 26 |

Total 20:00 (1200 s). Motivation 2:50, background 1:50, methods 3:15, results 8:20, outlook 2:20, summary and
thanks 1:25. Check points while speaking: contents on the screen at 2:20, the material at 2:50, the methods at
4:40, the results at 7:55, the hot-spot slide at 11:25, the outlook at 16:15, the summary at 18:35. The speaker
notes hold 2340 words with the numbers written as they are spoken: 19:30 at 120 words per minute, the rate of a
non-native speaker who points at the figures; every note fits its own budget at that rate (at most two words per
second). The half minute left is for the pauses and the changes of slide. Two passages are marked in the notes as
a safety net and are left out in this order if the talk runs late (together 27 s):
1. slide 17, the walk through the four panels (18 s);
2. slide 2, the sentence about the data centres (9 s; the card still shows it).
Rule: if the first rehearsal with a stopwatch runs over 20:00, make both cuts permanent. Each part of the talk
begins with a pause and its announcement (slides 5, 7, 10, 16).

**Backup slides (for the discussion), slides 20 to 30.** Every note begins with the question(s) it answers and a
"Short answer:" to say first.
20 thermal or field (below 0.8 P_set the non-linearity follows the power; power against V²; the experiment that
discriminates) · 21 the filament in the LRS (231 mV plateau, holding power) · 22 pulse powers as ranges, why R5C5 did
not switch, both definitions of the delay, and what we know of device 2p2 · 23 why the recovery slows down at a higher
readout (the readout is a second, weaker programming pulse) · 24 the transition in context (with the thermometer
budget in the notes) and the Arrhenius plot · 25 error budget of the pulsed resistance (5.04 ± 0.09 kΩ, 1.4σ from DC)
and the reference resistor · 26 the fall of the set voltage, the rise of the resistance, and noise (not measured) ·
27 the oscillator design in numbers (load lines, EMF window, what to type, f against drive and capacitor, the mean
power and the thermal-memory assumption) · 28 R5C5 next to the group's published devices · 29 from our switch to a
neuron and to Ising machines (energies per spike; the link to quantum hardware) · 30 (new) what each ± means and what
it leaves out, and what to measure next.

## Changes in the finishing pass (25 Nov 2026)

Every item and what was done with it: `build/QA_LOG.md`, section "Finishing pass"; the outside review by a chat
model: `build/AI_REVIEW.md`. The list of main slides is unchanged. What changed in the story:
- **Speaking rate.** The talk is planned at 120 words per minute (it was 130): 2340 words instead of 2570. Sentences
  that only repeated what a card or a caption shows were removed; the speaker points instead.
- **One wording for what is inferred.** "A thermal set would need a hot spot" (title of 13, summary), said as a
  condition; "the readout heats, so these are upper bounds" (15); "a model, not a measurement" with its weak point
  (16); "mainly self-heating (lab manual)" on the background slide 6.
- **Ranges instead of a ± where the evaluation decides** (`_settled.md` rows 1, 3, 4, 8): pulse powers 1.5–1.6 mW,
  2.3–2.9 mW, 3.8–4.7 mW; R5C5 12 to 20 % lower during its pulse; the mean temperature 16 to 23 K below the
  transition; the oscillator "about 55 kHz, between 40 and 70 kHz".
- **Whose device.** The title of slide 14 names R5C5 and device 2p2; "another device of the same chip", not "a
  neighbouring device"; backup 22 says what we know of 2p2.
- **What the sampling can show** (8, 14, 15): R(t) "in 10 ns steps", raw on slide 14 and averaged over 50 ns on
  slide 15; the delay and the set time are said as two different times.
- **Time budgets:** slides 1, 17 and 18 gained 5 s each (0:25, 0:40, 1:00); slides 9, 10 and 13 gave 5 s each
  (1:05, 1:20, 1:40).
- **Backup:** short answers; one new slide (30) for the question the mock examiners asked most, "what does your ±
  mean"; the mean power of the oscillating device on 27; noise on 26.

## Changes in review round 2 (25 Nov 2026)

Every finding and what was done with it: `build/QA_LOG.md`, section "Round 2". The slide list is unchanged. What
changed in the story:
- **Pulsed against DC (slide 9, backup 25):** no longer "2σ apart, open". With the full budget of chapter X2 the
  pulsed value is 5.04 ± 0.09 kΩ and agrees with DC within 1.4σ. What stays open is the resistor itself: 7 %
  (pulsed) to 10 % (DC) above its nominal value.
- **How well we know the temperature (slide 12, backup 24):** ±1 °C is the reproducibility; the absolute scale has
  about 2 K more, from the multimeter that read the PT-1000. The talk says so, gives the hysteresis as 2.7 ± 0.4 K,
  and compares with the group's device as "about 5 K (± 2 K) below on heating, equal within error on cooling".
  Backup 24 has the sensor lag with the right sign (a trailing sensor narrows the loop).
- **Pulse powers (slides 14, 18, 22):** the powers of device 2p2 are ranges over our evaluations (set at 3.8–4.7 mW,
  no switch at 2.3–2.7 mW); the title says "≈ 4 mW switched". Device R2C5 left the main slide.
- **The oscillator (slides 16, 18, 27):** one answer to "what would you type": the design point is 2.0 V entered,
  and I would start at 2.25–2.5 V. The model's weak point is said aloud (the slow heat path of R5C5 is comparable to
  the period), "4 V entered latches the LRS" is conditional, and the circuit is credited to the lab manual.
- **Summary title:** "a volatile VO2 threshold switch that heats itself" (one message, our own device).
- **Whose experiment decides thermal or field (backup 20):** V_set against the stage temperature is not "the
  deciding test"; the group's paper says that trend fits both mechanisms.
- **Time:** slides 12, 13, 15 and 16 got more time for these statements (1:30, 1:45, 1:35, 1:40); slides 2, 5, 6, 10,
  14 and 17 gave it (1:05, 0:55, 0:55, 1:25, 1:35, 0:35). The cut-if-late passages are marked in the notes.

## Changes in review round 1 (25 Nov 2026)

Every finding and what was done with it: `build/QA_LOG.md`. What changed in the story:
- **Oscillator (slide 16, backup 27):** the slide showed a DC source and a sawtooth on the device node. It now
  shows Task 5 as the lab manual prescribes it (one burst from the generator, CH1 reads the device current on
  50 Ω) and the trace that our loop predicts, with the amplitude one would type (2.0 V) and the assumptions of
  the model. The load-line picture moved to backup 27.
- **One frequency:** "near 55 kHz (model)": 54 kHz with 0.1 nF of cable, 59 kHz without, 40–64 kHz over the
  drift of the set voltage, on slides 16, 18 and 27.
- **Whose recovery:** the summary no longer gives the recovery of device 2p2 to "one switch"; its title is
  "a VO2 threshold switch; 2p2 recovers in 0.1–1 µs".
- **The pulse on R5C5 (slide 14):** "no switch, R fell by about 12 %" replaces "the resistance stayed
  constant"; the main slide and backup 22 now say the same.
- **Hot spot (slides 13, 18):** stated as an inference everywhere.
- **Reference temperature:** 340 K ≈ 67 °C on slides 5, 12 and 24; differences in kelvin.
- **Supervisor:** named on the last slide and in the notes.
- **Time:** the notes were cut from 2732 to 2543 spoken words; the budgets were re-set (slide 10 gets 1:30,
  the summary 0:55).

## Changes from version 1

Taken from the critics:
- **Whose data** (examiner, coach): the message no longer says "we measured all three". Slides 14, 15 and 18
  label device 2p2 as the supervisor's data with our evaluation, in the figure head and in the source line.
- **Set mechanism** (all three): "Joule heating accounts for the set" became "the device is its own
  thermometer: the set starts in a hot spot", with the statement that a field contribution is not excluded
  (the group's own result). Slide 6 now says "Joule heating together with field-assisted conduction".
- **The pulse that did not switch** (all three): no slide of its own and no "bounds the thermal time
  constant". It is the left half of slide 14, told as a power comparison; "≈ 9 V" is marked as twice the
  entered amplitude.
- **"Limited by the instruments"** (all three): v1 slide 16 is gone. One picture on slide 15 says what is
  true: our 10 ns resolve the recovery and only bound the set.
- **Oscillator frequency** (all three): "100 kHz" became "55 to 60 kHz (42–70 kHz over the drift of V_set)", the value
  of the checked simulations with the measured leak; the report's 11 µs is explained in one clause. (Round 1:
  now "near 55 kHz (model)", 40–64 kHz over the drift, from the manual's own circuit; see above.)
- **Digits and uncertainties** (examiner, physicist): 61 ± 1 °C and 58 ± 1 °C; P_set = 0.26 ± 0.02 mW (four
  loops) everywhere; R_S > 4.3 ± 0.2 kΩ; delay 37 ± 5 ns over 15 shots; no percentage of a Celsius temperature.
- **"Sets within 10 ns" overstates it** (physicist): the slide now says that the resistance halves within one
  to three 10 ns samples, an upper bound of 30 ns, and the summary says "set within 30 ns".
- **T_IMT framing** (all three): "below the bulk 68 °C" became "in the range of this film type", with the
  group's own nanogap device and oxidised films as the comparison.
- **Motivation numbers** (examiner, coach): the three sourced cards of chapter A1; the manual's 20 % and
  30 W are not used.
- **Methods get more room** (examiner): 3:15 instead of 2:10; the reference-resistor check is part of the
  methods and its title says "agrees within 2.5 %", not "both methods agree".
- **Ending** (examiner, coach): the summary ends on what comes next; the sample makers and the developers of
  the set-up are named.
- **Backup** (physicist): thermal or field, the LRS filament, pulse powers, T_IMT in context.

Decided differently, with the reason:
- **Total time** (coach: 16:45; examiner: 18:30): kept at 20:00, as the brief of this version requires.
  (Version 2 called its 136 words per minute "slack"; that was wrong, it was an overrun of about a minute.
  Round 1 cut the notes to 2543 spoken words, 19:34 at 130 words per minute; see above.)
- **A slide of its own for the LRS filament** (physicist: must): not in the main deck. The flat LRS branch
  is pointed at on slide 10 and the holding power is a card on slide 13; the figure is backup slide 21. A
  twentieth slide would have cost the time of the methods.
- **Merging the reference-resistor check into the pulsed set-up slide** (physicist, coach): not done as
  proposed, because `circuit_pulsed` is drawn for the full width and becomes unreadable at half width. The
  circuit has slide 8 alone; the pulse sequence and the check share slide 9.
- **Slide 11 as "they would need 8–12 V"** (physicist): only the measured statement is on the slide (who got
  how much power); the 8–12 V estimate rests on an assumption and is in the notes of backup slide 28.
- **Frequency "50–90 kHz" or "50–100 kHz"** (physicist, examiner): the 89 kHz upper end is the formula
  without leak, which we know to be incomplete; the slide gives the simulated value and its range.
- **"Speed is set by the heated volume, not by the material"** as a title (physicist): not used; the checker
  of chapter B4 softened this claim. The slide states only what our data and the two papers show.
- **Divider slides between the parts** (examiner: could): no; the footer tracker and a spoken sentence mark
  each transition (coach).
- **Mott–Peierls detail and the group's V_set numbers on slides 5 and 6** (physicist: could): one clause on
  slide 5 ("pairing and electron repulsion together"); the group's numbers are in backup slide 28.
- **Three pictures on the methods slides** (examiner): the probe test figure moved to backup slide 25; its
  result (η = 0.98 ± 0.01) is printed in the schematic of slide 8.
