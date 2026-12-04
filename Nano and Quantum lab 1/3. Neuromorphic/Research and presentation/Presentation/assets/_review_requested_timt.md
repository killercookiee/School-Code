# Review: timt_in_context.png (critic)

Script: Presentation/build/figures/figs_requested_timt.py (rebuilt; PNG + PDF; ASSETS.json entry merged).
Verdict: **fixed** (two content faults, one layout fault; two rounds).

## Numbers re-derived
- Our 1 kOhm crossings, own code on task_3_r5c5_RT.txt (column R_sample_Ohm, 0.5 C bins, split at the
  temperature maximum): 60.75 / 58.07 C. data.rt() gives 60.74 / 58.06 C. Drawn as 61 +- 1 / 58 +- 1 C. Agree.
- Same data with Posa 2021's definition (minimum of d log R/dT): 61.7 / 58.3 C. This is the examiner's obvious
  question ("different definitions?"). The comparison does not change.
- Branch split: the file's own `phase` column switches to "cool" at row 253, but T keeps rising to 63.6 C
  (row 272). With the file's labels the heating branch never crosses 1 kOhm. data.rt() splits at the
  T maximum, which is physically right. Noted in the script docstring so nobody "fixes" it back.
- Literature values, re-read in the PDFs:
  - Pouget 2021 abstract: "MIT at 340 K".
  - Park 2013 p.1: "65.0 +- 0.1 C".
  - Posa 2023 p.3: "Tc = 66.22 C"; on cooling "7.2 C lower temperature".
  - Posa 2021 p.3: one film 56 C heating, 43 C cooling (min of d log R/dT).
  - Posa 2021 p.4: four films "55-57 C and 43-45 C for heating and cooling branch".
  - Posa 2021 abstract: "49 +- 7 C".

  All match the B2 checker's report, which corrected none of these values.

## Faults found and fixed
1. **The Posa 2021 band contradicted the maker's own correction.**
   - The figure showed a shaded 42-56 C band labelled "49 +- 7 C". That reads as a spread of films.
   - It is in fact the centre and half-width of one film's hysteresis loop: (56+43)/2 = 49.5, half-width 6.5.
   - **Now:** a Green double arrow 44 <-> 56 C in a lane above the data, with light boxes for the four-film
     ranges 43-45 and 55-57 C. The label reads "the group's oxidised V films (Posa 2021): heating 55-57 C,
     cooling 43-45 C". This is the same encoding as the nanogap arrow, so the two group references compare
     branch by branch. "49 +- 7 C" is no longer drawn.
2. **"Between" holds, but only marginally on cooling.**
   - Our cooling crossing is 58.1 C. The nanogap device cools at 59.0 C. The difference is 0.9 C, inside
     our +-1 C. The two Tc definitions also differ (their sudden drop, our 1 kOhm crossing), and the sensor
     sits beside the chip.
   - Chapter B2 says the same, and its checker left it standing:
     - line 15: "Our 60.7 / 58.1 C lies between the two";
     - lines 215-219: films switch at about 43-57 C, the device at 66.2 / 59.0 C, and ours "lies inside this
       spread". Heating is 5.5 C lower than the device, cooling only 0.9 C lower.
   - So the request's message is the chapter's message, if "spread" means the group's films plus its device.
     It is not a withdrawn claim. It is wrong only for the 42-56 C band alone, which is how the maker read it.
   - **Now:** the ASSETS "shows" field reads: between the films and the device on both branches; heating
     5.5 C below the device; cooling 0.9 C below it, i.e. within error; below bulk and stress-free VO2.
   - "numbers" carries "ours minus nanogap device: heating -5.5 C, cooling -0.9 C".
3. **Layout faults.**
   - The orange heating leader ran through the blue cooling squares. It now runs horizontally through the gap
     in the cooling branch (no points between 137 and 556 Ohm), then up to the dot.
   - The film label no longer collides with the vertical reference labels: the y-range is now up to 4.5 MOhm.
   - The nanogap label is shortened ("the group's nanogap (Posa 2023)") so it stays inside the axes.
   - Lower limit is now 9 Ohm, so the label no longer crosses the x axis.
   - Heating and cooling are named in both reference labels, so "66.2 / 59.0" is no longer ambiguous.
   - Bulk label now reads "340 K = 66.9 C", because the axis is in C.

## Checked and kept
- Colours: Hot = heating, Cold = cooling, Green = published references, Ink = bulk and stress-free lines.
- All text is 13 pt or larger.
- The y label "Resistance of R5C5, R" with the units in the tick labels is kept on purpose, to match rt_r5c5.
- The nanogap arrow stays in its own lane (about 26 Ohm), not on the 1 kOhm line, because its Tc is a sudden
  drop (B2).

## Deck text: a precision fix (required), not a reversal
- The message stays the chapter's message, but say what the "spread" is and give the cooling caveat.
- **Suggested text:** "Our transition (61 / 58 C) lies inside the range of the group's films and devices
  made this way. It is above the oxidised V films (55-57 / 43-45 C) and below bulk (340 K = 66.9 C) and
  stress-free VO2 (65.0 C). Against the nanogap device (66.2 / 59.0 C), heating is 5.5 C lower and cooling
  agrees within error."
- **Not:** "inside the spread of films" when it means the 49 +- 7 C band. Our two crossings lie above it.
- If the slide quotes Posa 2021, quote 55-57 / 43-45 C (heating / cooling). If it quotes "49 +- 7 C", call it
  the loop centre, not a spread between films.
