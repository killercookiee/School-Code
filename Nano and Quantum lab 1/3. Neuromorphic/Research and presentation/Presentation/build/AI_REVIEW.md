# Outside review by a chat model: what holds, and what was done with it

25 November 2026, finishing pass. Raw replies: `AI_REVIEW_raw.md`. The reviewer saw only the anonymised text of the 19
main slides: no figures, no backup slides, none of our data. Judged as physics first, then against the course rules.
Letters and numbers are the reviewer's; slide numbers are those of the built deck.

## 1. Valid and not yet handled: applied

| Point | What changed |
|---|---|
| B: "free electrons" | Slide 5: "delocalised electrons" in the text, the sketch and the notes |
| A, weak point 1: structural and electronic together | Slide 5, third point: "lattice and electrons change together" |
| C: slide 6 states a mechanism as our fact | Attributed in the point, the notes and the source line: "mainly self-heating (lab manual)" |
| D: 10 ns sampling is not 10 ns resolution | Slide 8: title "gives *R*(*t*) in 10 ns steps"; notes "Anything faster we cannot resolve" |
| E, weak point 4: a static resistor does not validate a fast device | Slide 9, caption and notes: "a static check at 5 kΩ: in the HRS (50 kΩ) the pulsed error is about 10 %" |
| F: "we have a thermometer" | Slide 12 notes: "the resistance of the device tells us its temperature"; slide 13 card: "a resistance-weighted mean" |
| G, M, weak point 2: hot spot stated as shown | Conditional everywhere: title of 13 and summary tile "a thermal set would need a hot spot"; notes "If the set is thermal ..."; figure "16–23 K below" (was "16 ± 1 K") |
| H: "the reset fits too" | "The reset is consistent with it"; backup 21 notes say that the 0.24 mW is not fitted to the reset |
| J, question 7: delay and set time are two times | Slide 14 notes: "The set itself is a different time"; caption "30 ns on the flat top (15 shots: 37 ± 5 ns, s.d.)"; summary "set ≤ 30 ns" |
| Question 8: the readout is not harmless | Slide 15, caption and notes: "the readout heats, so these are upper bounds"; backup 23: about 2 mW at 2.0 V entered |
| L: a capacitor does not always lock in anti-phase | Slide 17 notes: "joined by a suitable capacitor" |
| Weak point 3: whose device | Slide 14 title: "no set at 1.6 mW (R5C5), set at 4 to 5 mW (device 2p2)"; "(one shot)"; backup 22: "What we know of device 2p2" |
| Weak point 5, question 9: the oscillator is a prediction | Slide 16 notes: "a model, not a measurement", with its weak point (thermal memory); backup 27: mean power ≈ 0.3 mW |
| Missing: measured, inferred, uncertain | New backup 30: "what each ± means, and what it leaves out" |

## 2. Already covered before this pass

- Question 2 (thermal or field): slide 13 ends on "a field contribution not excluded"; backup 20 has the test.
- Question 4 (load line): slide 10. Question 5 (61 °C against bulk): slide 12 and backup 24 (sensor beside the chip,
  absolute scale ± 2 K more). Question 6 (short pulses): slide 14 and backup 22.
- I (twice the entered amplitude): the condition is in the figure of slide 14, the formula in backup 22.
- K (picosecond comparison): "20 ps pulses" and "weak probe" are in the picture of slide 15 and in backup 28.
- Question 10 (memristor, neuron): slide 3 and backup 29. The sketch of slide 3 now says "nothing stored" at zero
  voltage, not "no memory".

## 3. Wrong, or not applied, and why

- **Question 7, "the set is averaged over 50 ns":** wrong for slide 14, which shows raw 10 ns samples; the average is
  used only for the recovery (slide 15). The reviewer could not see the figures; slide 8 now says which is which.
- **J, "37 ± 5 ns is not a 30 ns bound":** the slide never equated them (delay 37 ± 5 ns; halving in 1–3 samples gives
  the bound). Only the wording was sharpened.
- **G, "44 °C is no evidence for a hot spot":** half right. The resistance is a weighted mean, and the card says so
  now. But the slide states a condition, not evidence, and the spatial model the reviewer asks for cannot be fixed by
  one device at one stage temperature (notes of backup 30).
- **C, M, "our results are consistent with ..." on slides 6 and 18:** slide 6 is background, so it was attributed
  instead; the summary tile is the conditional sentence.
- **A, "coupled lattice distortion and electronic correlation":** the same physics in harder words; "V–V pairs and
  electron repulsion" stays, with the added point. That the 0.6 eV gap is not a thermal trigger energy is true, and
  no slide says it is.
- **E, retitle slide 9; I, voltage divider on slide 14:** the title already begins "On a resistor"; the divider is in
  backup 22.
- **Cut slide 17, shorten the oscillator part:** no. The course asks for an outlook, Task 5 is part of the exercise,
  course reference [5] is used on slide 17, and the supervisor wrote the group's oscillator paper. Slide 17 has
  40 s, of which 18 s are the first passage to drop.
- **A "measured, inferred, uncertain" slide in the main part:** in the backup, for lack of time; the main slides
  carry "model", "inferred", "one shot", "one run" and "supervisor's data" where they apply.
