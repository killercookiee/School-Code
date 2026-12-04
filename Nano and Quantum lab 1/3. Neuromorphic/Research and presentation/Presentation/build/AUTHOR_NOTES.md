# Author's notes on the deck (storyline version 2, after the finishing pass)

Deck: `deck_spec.js` -> `../Neuromorphic_VO2_talk.pptx` (19 main slides, 11 backup slides), rendered in
`render/slide-NN.png`. Speaker script with the slides beside the text: `../Speaker_script.pdf`. Storyline:
`../STORYLINE.md`. Outside numbers: `NUMBERS.md`. What the critics asked and what was done with each finding:
`QA_LOG.md` (rounds 1 and 2, finishing pass). The outside review by a chat model and what was done with it:
`AI_REVIEW.md`. Planned time 20:00. The speaker notes of the main slides hold 2340 words with the numbers written
as they are spoken: 19:30 at 120 words per minute, the rate of a non-native speaker who points at the figures.
Every note fits its own budget at that rate. Two passages are marked "[cut N: ...]" as a safety net (27 s).

## What is finished

- All 19 main slides and 11 backup slides have a title that states the message (one line; slide 14 has two,
  because it names both devices), a picture or a table, a one-line source and speaker notes with the time
  budget in the first line. Every backup note starts with the question it answers and a "Short answer:" of
  about 50 words to say first; the rest is material for the follow-up.
- Every rendered slide was looked at after the last build. No text overflows a card or collides with a
  picture; no number is split from its unit. The build validates and reports no missing picture. Checked in
  the LibreOffice render only (see the open questions).
- Every number and statement on a slide, in a figure and in a note was compared with the 18 settled
  statements of the study file (`Research/notes/_settled.md`); what differed is listed in `QA_LOG.md`.
- References on the last slide: the five course references, the two device papers and Pollner et al. 2026 on
  VO₂ oscillators [8]. All five course references are used: [1], [2], [3] on slide 3, [4] on backup slide 29,
  [5] on slide 17.
- Notes are written to be spoken: short sentences, numbers as words, "[pause]" where a part of the talk
  begins (slides 5, 7, 10, 16) followed by the announcement of the part.

## What changed in the finishing pass (the short version)

- **Time.** The notes are cut from 2570 to 2340 words by removing sentences that the slide already shows, so
  that the talk fits 20:00 at 120 words per minute. You now say less than the slide shows: point at the cards
  and the captions instead of reading numbers.
- **Slide 5:** "delocalised electrons" (not "free"); "lattice and electrons change together".
- **Slide 8:** title "gives *R*(*t*) in 10 ns steps"; you say "Anything faster we cannot resolve".
- **Slide 9:** the caption and the notes say that the check is static and at 5 kΩ, and that the pulsed error is
  about 10 % at 50 kΩ.
- **Slides 12 and 13:** both plots are redrawn larger. Slide 13: title "a thermal set would need a hot spot";
  the figure says "16–23 K below" (not "16 ± 1 K"); the hot spot is said as a condition ("If the set is
  thermal ...").
- **Slide 14:** the title names both devices; all pulse powers are ranges (R5C5 1.5–1.6 mW, one shot; device
  2p2 no set at 2.3–2.9 mW, set at 3.8–4.7 mW); R5C5's resistance was "12 to 20 % below the 62 kΩ of longer
  low-voltage readings"; the delay and the set time are said as two different times.
- **Slide 15:** "the readout heats, so these are upper bounds".
- **Slide 16:** the caption sets your 4.3 ± 0.2 kΩ beside the > 4.5 kΩ of your supervisor's paper; the range is
  "between 40 and 70 kHz"; you say what the weak point of the model is ("it assumes that the device forgets
  its heat between two spikes").
- **Slide 18:** "A thermal set would need a hot spot"; "set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs
  (readout 0.6 to 2 V)"; "≈ 55 kHz, between 40 and 70 kHz".
- **Backup:** every note has a short answer. Backup 22: ranges, and a point "What we know of device 2p2".
  Backup 26: a point on noise. Backup 27: the mean power of the oscillating device (≈ 0.3 mW, as much as the
  DC set power). Backup 28: "one hypothesis among several". New backup 30: what each ± means.
- Pictures changed: `vo2_transition`, `synapse_vs_neuron_iv` ("nothing stored"), `rt_r5c5`,
  `thermometer_teff_power`, `pulse_power_ladder`, `task5_predicted_trace` ("period 18.6 µs: 54 kHz").

## What changed in round 2 (the short version)

(History. Where the finishing pass above says something else, the finishing pass holds: the pulse powers, the
frequency range, the titles of slides 13 and 14, the time plan.)

- **Slide 9 and backup 25:** the pulsed resistance is 5.04 ± 0.09 kΩ (your report: ± 0.06). The 0.09 includes
  the gain of the oscilloscope on two vertical ranges, which the report names but leaves out of the number.
  With it, pulsed and DC agree within 1.4σ. The resistor reads 7 % (pulsed) to 10 % (DC) above its nominal
  value; "both read 10 % above" was wrong.
- **Slide 12 and backup 24:** the ±1 °C is the reproducibility; the absolute scale has about 2 K more (the
  multimeter that read the PT-1000). Hysteresis 2.7 ± 0.4 K. "About 5 K (± 2 K) below the group's nanogap
  device on heating, equal within error on cooling". Backup 24: a sensor that trails the chip makes the loop
  NARROWER (round 1 had the sign the wrong way round), so the narrow loop is not called explained.
- **Slide 13:** the reset card says "3 of 4 loops"; "a hot spot whose temperature rise is about twice the
  average rise" (not "twice as hot").
- **Slide 14:** title "1.6 mW failed, ≈ 4 mW switched"; the powers of device 2p2 are ranges over our
  evaluations (3.8–4.7 mW set, 2.3–2.7 mW no switch). Device R2C5 is no longer on the slide (it is in the
  notes of backup 22).
- **Slide 15:** you now point at the group's own result (a readout offset slows the reset), which supports
  your reading. The time-scale picture is redrawn (no line through the text).
- **Slide 16 and backup 27:** one answer to "what would you type": the design point is 2.0 V entered, and you
  would start at 2.25–2.5 V. The notes say the weak point of the model yourself (see the weakest slides).
  The circuit, the burst and the 50 Ω shunt are credited to the lab manual, not to the supervisor's paper.
- **Slide 18:** title "Summary: a volatile VO₂ threshold switch that heats itself".
- **Backup 20:** V_set against the stage temperature is no longer "the deciding test" (the group's paper says
  that trend fits both mechanisms). **Backup 26:** 62 kΩ before the pulse, not the report's 51 kΩ.
- Pictures changed: `pulse_smd_resistance`, `iv_loop_r5c5`, `rt_r5c5`, `rt_arrhenius`, `vset_vreset_loops`,
  `thermometer_teff_power`, `mechanism_power_vs_voltage`, `lrs_filament`, `relax_2p2_recovery_wide`,
  `timt_in_context`, `time_scales_ladder`, `pulse_power_ladder`, `task5_predicted_trace` (new script
  `figures/figs_task5_trace.py`), `circuit_task5_manual`, `circuit_pulsed`, `device_nanogap`,
  `von_neumann_vs_neuromorphic`, `oscillator_to_computer`.

## What changed in round 1 (the short version)

- **Slide 16 and backup 27 (oscillator)** now show Task 5 as the lab manual prescribes it (burst from the
  generator, CH1 = 50 Ω × device current) and the predicted CH1 trace of chapter W1. The amplitude to type is
  2.0 V (the program refers amplitudes to a 50 Ω load; the circuit sees twice that). Prediction: about 54 kHz
  with an assumed 0.1 nF of cable, 59 kHz without, 40 to 64 kHz over the drift of the set voltage.
- **Slide 14** no longer says that the resistance of R5C5 stayed constant: it fell by about 12 % and did not
  switch (the report's inset is gone from the figure; the reason for "twice the entered amplitude" is in the
  figure).
- **Slides 5 and 12**: one bulk value, 340 K ≈ 67 °C; the comparison with the group's nanogap device is in
  kelvin (round 2: "about 5 K (± 2 K) on heating, equal within error on cooling").
- **Slide 13**: the hot spot is an inference in the title, the figure, the card and the notes.
- **Slide 18**: four simplified thumbnails; the recovery belongs to device 2p2 in the title and the notes.
- **Slide 19**: Zsigmond Pollner is named as supervisor of the measurement (from `OPERATOR_FACTS.md`).
- Pictures changed: `pulse_r5c5_no_switch`, `rt_r5c5`, `iv_five_devices`, `relax_2p2_recovery`,
  `loadline_design`, `pulse_probe_test`, `thermometer_teff_power`, `mechanism_power_vs_voltage`,
  `time_scales_ladder`, `vo2_transition`, `device_nanogap`, `circuit_dc`, `circuit_pulsed`,
  `circuit_task5_manual` (slide version with larger type); new: `thumb_loop`, `thumb_rt`, `thumb_thermometer`,
  `thumb_recovery` (`figures/thumbs.py`). No longer used in the deck: `oscillator_waveform_sim`,
  `circuit_oscillator`.

## The three weakest slides

1. **Slide 16 (oscillator prediction).** A model, not a measurement, shown to the person who built the
   set-up and wrote the group's oscillator paper. Its weakest assumption is "no thermal memory": the model
   puts 5 to 6 nJ per period into the device, a mean power of about 0.3 mW at 54 kHz, as much as the DC set
   power, and our own estimate of the slow heat path (above 5 to 12 µs, an inference) is not short against
   the period of 18.6 µs. So the frequency may change from spike to spike, be lower (27 kHz in one variant),
   or the device may stay in the LRS. Nothing of this was measured. Also unknown: the LRS at 8 to 18 mA (ten
   times the largest current the device carried) and the cable capacitance (0.1 nF assumed). You say the weak
   point yourself and end on "I would start at about 2.3 volts entered". Know backup 27 by heart: design point
   2.0 V entered (4 V at the circuit), start at 2.25 to 2.5 V, entering 4 V would probably latch the LRS
   (0.76 mA against a reset current of 0.67 mA), and the test (first against last period of a burst).
2. **Slide 14 (short pulses).** It compares two devices, and of device 2p2 you know only the file headers and
   a pulsed resistance of about 33 kΩ: no DC loop. The pulse on R5C5 is one shot, its 9 V follow from the
   generator's load setting and were not measured in that shot (the reference channel clipped; the data
   alone bound the voltage to 5.1 to 10.1 V), and the slide corrects your report ("12 to 20 % lower" instead
   of "did not change"). The powers are ranges because they depend on the evaluation. Backup 22 has all of it.
3. **Slide 13 (thermometer).** Your strongest own result, and the one with the most assumptions: the R(T)
   curve of 12 November reads loops of 5 November, the device changed after the thermal cycle, and the room
   temperature of the first session was not recorded. The ±1 °C is only the scatter of four loops; with other
   calibrations the value is 38 to 44 °C, so the mean is 16 to 23 K below the transition. The hot spot is a
   condition, not an observation: if the set is thermal, the hottest point needs about 1.9 times the mean
   rise. The examiners published a field contribution for their own devices: the slide ends on "not
   excluded". Backups 20 and 30 answer the follow-up questions. Rehearse this slide most.

Also thin: slide 12 (one run, sensor beside the chip; film or calibration cannot be separated: backup 24);
slide 15 (supervisor's data, each readout level above 0.95 V measured once, and the readout itself heats the
device, so the times are upper bounds); slide 9 (the resistor reads 7 to 10 % above its nominal value and
nobody measured it out of the holder; the check is at 5 kΩ, the devices are at 50 kΩ); slide 2 (the "≈ 200 ×"
is one number from one tutorial, for off-chip memory). Looks: the wide schematics of slides 3, 8, 17 and 29
are shown at 84 % (labels of 11 pt); they were not redrawn.

## Where the deck deviates from the lab report or from LAB_CONTEXT.md (and why)

All are listed with their source in `NUMBERS.md`, part 3.

| Quantity | Report / LAB_CONTEXT | Deck | Reason | Slides |
|---|---|---|---|---|
| Set power | 0.27 mW | 0.26 ± 0.02 mW | 0.27 is the first loop; the four loops give 258 ± 18 µW | 11, 22, 28 |
| Oscillator frequency | of the order of 100 kHz (LAB_CONTEXT addendum: 55–60 kHz, 45–70 over the drift) | "about 55 kHz, between 40 and 70 kHz" (summary, notes); slide 16: 54 kHz with 0.1 nF of cable, 59 kHz without (40–64 kHz over the drift with the cable: notes of backup 27) | `_settled.md` row 1; chapter W1 (checked): the manual's circuit with the generator's 50 Ω and the shunt; the report left out the HRS leak | 16, 18, 27 |
| Drive of the oscillator | "V0 = 4 V" | EMF 4 V = 2.0 V entered (design point); start at 2.25–2.5 V entered | the program refers amplitudes to a 50 Ω load (W1, G2b check); 4 V is only 0.1–0.3 V above the onset | 16, 18, 27 |
| Delay and set time of device 2p2 | 30 ns, set ≤ 10 ns (one shot) | that shot, and over 15 shots: delay 37 ± 5 ns from the start of the flat top (78 ± 3 ns from 10 % of the edge, the group's definition: backup 22), halving within 1–3 samples (set time ≤ 30 ns) | statistics of all shots; "≤ 10 ns" overstates it | 14, 15, 18, 22, 30 |
| Temperature at the set | 45–50 °C (first LAB_CONTEXT), about 44 °C | 44 ± 1 °C (38–44 °C with other calibrations); "16–23 K below" the transition in the figure | G2a, recomputed on the measured heating branch; `_settled.md` row 8 | 13, 18, 30 |
| Hysteresis | 2.7 °C | 2.7 ± 0.4 K (3.4 K between the steepest slopes) | a temperature difference; uncertainty from chapter X2 (offsets cancel); the second definition is G1's | 12, 24 |
| Pulsed resistance of the reference resistor | 5.04 ± 0.06 kΩ, "2.5 % below DC" | 5.04 ± 0.09 kΩ, "2.5 % apart, within the uncertainty (1.4σ)" | chapter X2 (checked): the report's formula leaves out the gain of scope channel 1 on two ranges (1.5 % each) and the terminators | 9, 25 |
| Reference resistor against its nominal value | "10 % above nominal" | pulsed +7 %, DC +10 %, multimeter +11 %; DC and the meter are not independent | arithmetic; X2 (the series resistor was read with the same handheld meter) | 9, 25 |
| Uncertainty of T_IMT | ±1 °C | ±1 °C as reproducibility, "absolute scale ±2 K more" | X2 (checked): the multimeter that read the PT-1000 is specified to ±(0.8 % + 3 Ω) = ±3.3 K as a bound | 12, 24 |
| Our transition against the bulk value | about 9 °C below 68 °C | 6.5 ± 2 K below 340 K (said); about 5 K (± 2 K) below the group's nanogap device on heating | X2, `_settled.md` row 12: like with like, in kelvin | 12, 24 |
| Metallic resistance | 60 Ω | 60 ± 5 Ω, "with the leads" | X2 section 6 (two-wire value; input offset 2–5 Ω) | 12 |
| t50 at the 2.0 V readout | 1.05 µs | ≈ 1.0 ± 0.2 µs (one shot: 1.05 µs) | X2 section 8 | 15 |
| Pulse powers | R5C5 about 1.6 mW; device 2p2 not in the report | ranges: R5C5 1.5–1.6 mW (one shot); device 2p2 no set at 2.3–2.9 mW, set at 3.8–4.7 mW ("4 to 5 mW") | `_settled.md` row 3: the value depends on which resistance during the pulse is used (G2b, B4, the figure script) | 14, 18, 22 |
| Resistance before the 333 ns pulse | 51 ± 2 kΩ | 62 kΩ in long readouts (51 kΩ is the short pre-pulse on an edge spike) | G2b (checked), `_settled.md` rows 4 and 14 | 22, 26 |
| Drift of V_set | "V_set fell from 2.90 to 2.67 V" | the same, with "monotonic, but p = 0.08 with four values" | X2, `_settled.md` row 15 | 26 |
| Minimum series resistor | 4.3 kΩ | 4.3 ± 0.2 kΩ | uncertainty added (scatter of the loops) | 16, 27 |
| R5C5 during the pulse | no change ("stayed at 51 kΩ") | no switch, R 12 to 20 % lower than in longer low-voltage readings (62 kΩ) | `_settled.md` row 4: re-analysis G2b (12 ± 3 %), its checker in the raw data (12–20 %) | 14, 22 |
| Signal in the HRS | 0.4 mV | 0.4–0.8 mV | after-pulse and pre-pulse differ (0.25 V and 0.4 V entered) | 25, 26 |
| Self-heating in the R(T) run | small | about 1 K (notes only) | chapters B2 and G2a | backup 24 |
| Comparison value for T_IMT | 68 °C | 340 K ≈ 67 °C everywhere; "the lab manual quotes about 68, the older value of 341 K" in the notes of backup 24 | the reviews give 340 K (Pouget 2021); 340 K is 66.85 °C and does not round to 68 | 5, 12, 24 |

## Open questions for the student

1. **Read the new notes once before you rehearse.** They are shorter than the last version and a few
   sentences are new (slides 9, 13, 14, 15, 16). If a sentence does not sound like you, change the words, not
   the physics: "would need a hot spot", "upper bounds", "a model, not a measurement", "between forty and
   seventy" are the settled statements.
2. **Slide 14 corrects your own report twice** ("12 to 20 % lower" where the report says the resistance did
   not change; powers as ranges where the report has single values), and slides 9 and 12 go beyond it
   (5.04 ± 0.09 kΩ; "the absolute scale has about two kelvin more"). Are you comfortable defending these? The
   short answers are in the notes of backups 22, 25 and 24.
3. **Device 2p2.** Do you know anything about it beyond the file headers: where it sits on the chip, its DC
   loop, why your supervisor chose it? If yes, say it when asked; the deck assumes you know only "chip 4,
   device 2p2, 22 October 2026, about 33 kΩ".
4. **Slide 16, the amplitude.** The slide says the design point is 2.0 V entered and that you would start at
   2.25 to 2.5 V. Do you remember the load setting of the generator in the program (50 Ω in every saved file
   header)? If the examiners say the program works differently, believe them and say what the file headers
   show.
5. **Google Slides.** The final home of the deck is Google Slides, and every round was checked only in the
   LibreOffice render. After the upload, look at: the two-line title of slide 14 (it must end above the
   figure heads), the subscripts (slides 3, 10, 13, 20, 27, 30), the summary tiles of slide 18, the three-line
   captions of slides 9, 14, 15 and 16 (they must end above the source line), the one-line takeaways, and the
   two tables of backups 28 and 30.
6. **Thanks (slide 19).** Check the spelling of the names and whether a second instructor was present in
   your sessions and should be thanked. The samples are credited as the manual does it (Nanosensors
   Laboratory, Institute of Technical Physics and Materials Science, HUN-REN Centre for Energy Research).
7. **Funding and department.** Neither is in the lab manual, so neither is on the slide. If the course or the
   group expects a funding line or "Department of Physics", ask your supervisor for the wording.
8. **Lab partner:** is it right to present the work as "we" and to name Mariana Uribe Unigarro on the title
   slide and first in the acknowledgements?
9. **The film.** The stack is in the manual (Fig. I.3.1b). Not in it: how the VO₂ film of chip
   VO2_Sp_150804_chip4 was made, what lies under the SiO₂, how old the chip is, and whether the gap of R5C5
   was ever imaged. If asked, say so; these are good questions to ask back.
10. **Was the room temperature of 5 November noted anywhere?** It would fix the thermometer of slide 13.
11. **The 4.7 kΩ resistor:** did anyone measure it out of the holder, or read the series resistor with a
    second meter? That would settle the open point of slide 9 and backup 25.
12. **Questions with no good answer.** Chapter S6 of the study file ends with twelve of them and an honest
    reply to each (the device over the 29 periods of a burst, whether 18 mA is safe, why your LRS holds 0.23 V
    and the group's oscillator devices more, the shield wire at the needles). Read that page tonight; do not
    improvise on them.

## Rehearsal

Speak the talk at least twice with a stopwatch (`../Speaker_script.pdf` has every slide with its text, its
budget and its start time). Check points: contents on the screen at 2:20, the material starts at 2:50, the
methods at 4:40, the results at 7:55, the hot-spot slide at 11:25, the outlook at 16:15, the summary at
18:35. Stop for a breath at each "[pause]" and say which part comes. At 120 words per minute the words take
19:30; the half minute left is for the pauses and the changes of slide.

The notes mark two passages as "[cut 1: ...]" and "[cut 2: ...]". Leave them out in this order if you are
late (together 27 s):
1. slide 17: the walk through the four panels (18 s; then only point along the picture);
2. slide 2: the sentence about the data centres (9 s; the card still shows it).

Rule: if your first rehearsal runs over 20:00, make both cuts permanent and rehearse again. If it is still
over, do not speak faster: on slides 12 and 14 point at the cards and captions instead of saying their
numbers.

In the discussion: put the backup slide on the screen, say its short answer in your own words, then wait.
The long note is for the follow-up question, not for reading aloud.

## Likely questions and the slide that answers them

| Question | Slide |
|---|---|
| The device is only at 44 °C at the set: is the set thermal? Linear in the power is almost quadratic in the voltage: does that exclude a field term? | 13, then backup 20 |
| What is the real uncertainty of the 44 °C? What does each ± mean? What would you measure next? | 13, then backup 30 |
| Why is the LRS voltage constant, and what sets the reset? | 10, then backup 21 |
| Why did 9 V for 333 ns not switch a device that sets at 2.8 V in DC? Did 9 V reach the device? What do you know about device 2p2? Which delay: 37 or 78 ns? | 14, then backup 22 |
| Why is the relaxation not exponential and slower at a higher readout? Is *t*_50 a property of the device at all? | 15, then backup 23 |
| Why 61 °C and not 67 °C? Could it be the sensor? | 12, then backup 24 |
| Why does the 4.7 kΩ resistor read 5.17 kΩ, and why do DC and pulsed differ by 2.5 %? Where does the ± 0.09 come from? | 9, then backup 25 |
| How accurate is your temperature? Could the thermometer explain the low transition? | 12, then backup 24 |
| Why did V_set fall, and why was the resistance higher after the thermal cycle? Did you see noise before the set? | backup 26 |
| What would you type into the program? 100 kHz or 55? No thermal memory: what is the mean power in the device? How does the frequency depend on the drive and on C? | 16, then backup 27 |
| Is R5C5 a clean 30 nm gap? Why did only one of five devices switch? | 11, then backup 28 |
| How does this become a neuron? How much energy per spike? What is the link to quantum hardware? | 17, then backup 29 |
