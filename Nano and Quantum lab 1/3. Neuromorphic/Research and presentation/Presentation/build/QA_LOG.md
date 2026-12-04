# QA log of the deck

## Round 1 (25 Nov 2026)

Editor's pass on the findings of four critics (examiner with the evaluation form, physicist of the examining group,
visual designer, speaking coach). Order of precedence where they disagree: physics, course rules, clarity, looks.
Result: 19 main slides and 10 backup slides; time budgets sum to 20:00; the speaker notes of the main slides hold
2543 spoken words (numbers written as they are said), which is 19:34 at 130 words per minute. The build validates;
every slide was looked at after the last build (`render/slide-NN.png`, `render/sheet-N.png`).

Two things to know before reading the list:
- The findings list in the editor's brief was cut off inside the coach's finding on slide 12. Findings after
  that point (the rest of the coach's list, the visual designer's overall remark) were not received.
- While this round ran, `OPERATOR_FACTS.md` and `STACK_CORRECTION.md` appeared in this folder, and
  `Research/notes/G2b_check.md` (the checker's report on the pulsed re-analysis) exists now. All three were used:
  the supervisor is named, the stack is "as in the lab manual", and the 12 % fall of R5C5 is no longer "unchecked".

### Applied

Examiner (course evaluation form)
- E1 must, time: notes cut from 2732 to 2543 words (19:34 at 130 wpm); budgets re-set as the coach proposed.
- E2 must, slide 19: "Zsigmond Pollner, supervisor of the measurement" with his role and the 2p2 data set (name from
  `OPERATOR_FACTS.md`); the name is said in the notes; Pollner et al. 2026 added as reference [8].
- E3 must, slide 14: main slide agrees with backup 22: caption "No switch; R fell by about 12 %", the inset with the
  report's before / during / after values is removed from `pulse_r5c5_no_switch.png`, notes say "fell by about a tenth".
- E5 should, slide 13: title is an inference: "The device as thermometer: a thermal set needs a hot spot".
- E6 should, slide 13: figure label "1.9 × the mean rise at the set (35 K instead of 18 K; inferred)" (the 135 K/mW
  is gone from the figure); 44 ± 1 °C on the card and in the figure; reset card 0.201 ± 0.001 mW.
- E7 should, slide 9: title "On a resistor the pulsed method reproduces DC to 2.5 %"; "three pulses per shot" in the
  left head; right head "nominal 4.7 kΩ"; caption "2.5 % apart (2σ). Both read 10 % above the nominal value (open)";
  notes say "about twice our estimated error".
- E8 should, slide 15: caption "One point per 10 ns, R(t) averaged over 50 ns: the recovery is just resolved, the set
  only bounded"; legend heading "readout (entered)"; caption "about 2× on the device"; one-line title.
- E9 should, slide 14: 1.58 ± 0.04 mW in the head, 4.7 ± 0.1 and 2.7 ± 0.2 mW in the caption; R2C5 (≈ 4 V, 667 ns)
  named.
- E10 should, slides 16, 18, 27: one frequency statement everywhere (numbers of the physicist's finding, see P2).
- E11 should, slides 5 and 12: one bulk value, 340 K ≈ 67 °C (Pouget 2021): titles, the sketch `vo2_transition.png`,
  the dashed line of `rt_r5c5.png`, the notes ("six kelvin lower"), the source lines.
- E12 should, slide 12: hysteresis in kelvin; 60 Ω on the card and in the figure; 54.3 ± 0.3 kΩ.
- E13 could: "[pause]" and a spoken announcement of the part at slides 5, 7, 10 and 16; order of outlook and summary
  kept, as the critic recommends.
- E15 could, abbreviations: vanadium dioxide (slide 1 subtitle); CMOS (slide 4); AO0, AI0, AI1, PT-1000 platinum
  sensor, "R5C5 (row 5, column 5)" (slide 7); SMD (surface-mount) (slide 9); device 2p2 explained in the source lines;
  C_c and Max-Cut (slide 17); the three σ of the error formula (backup 25).
- E16 could, slide 11: label "R5C5 (52.3 ± 0.4 kΩ): sets at 2.9 V in loop 1"; "visibly the cleanest, our supervisor's
  choice".
- E17 could, slides 7 and 10: the circuit labels the drive voltage "V_AI0 = V_drive".
- E18 could, slide 6: scale bar removed from the schematic; point "mainly Joule heating; in the group's published
  devices field-assisted conduction contributes".
- E19 could, slide 8 and backup 25: schematic says "time step 33 ns"; backup 25 (note and notes) says that the 2p2 data
  were evaluated with η = 0.96, as in the report.
- E20 could: every main title is one line (9, 14, 15, 18); backup 20 too.
- E21 could, slide 19: reference [8] added, reference type 15 pt.
- E22 could, backup 24: activation energy quoted as a range (wording of the physicist, P21).
- E23 could, backup 25: the note says that ±1.1 kΩ is the error estimate and ±40 % the scatter of single points.
- E25 could, backup 20: the orange label is right of the axis; a note in the left panel names the points above the
  line ("beyond: faster than linear (hot spot, or field?)").

Physicist
- P1 must, slide 16: the slide shows the manual's Task 5: left `circuit_task5_manual.png` (redrawn with larger type),
  right `task5_predicted_trace.png` with the head "Predicted CH1 trace (model, not measured)"; "E = 2 × entered",
  "enter 2.0 V"; source "circuit: lab manual, Fig. III.5.1"; notes "I would type two volts ...".
- P2 must, slide 16: title "near 55 kHz (model)"; caption "≈ 54 kHz with 0.1 nF of cable, 59 kHz without; 40–64 kHz
  over the drift of V_set"; the three assumptions in the source line; same numbers on slides 18 and 27.
- P3 must, slide 16: the condition is no longer stated as sufficient: "R_S > 4.3 ± 0.2 kΩ and, for 10 kΩ, an EMF of
  3.7–7.0 V"; both conditions written out in the takeaway of backup 27.
- P4 must, backup 27: columns "Window of the EMF E = 2 × entered" and "At E = 4 V (2.0 V entered)"; note with f(E),
  f(C), the 1/f against C line with intercept −C_P, "entering 4 V would hold the device in the LRS", the burst length;
  the notes answer "what would you type".
- P5 must, slide 14: why the device sees twice the entered amplitude is written in the figure (50 Ω load setting,
  R ≫ 100 Ω, checked on unclipped shots) and said in the notes; backup 22 notes give the formula and the check.
- P6 should, slides 14 and 22: the contradiction is gone; backup 22 marks the 12 %, the factor 20 and the 10–16 V as
  estimates of the re-analysis; its notes add the checker's 12–20 % from the raw data.
- P7 should, backup 22 notes: "though at lower power, 1.6 against 2.4 to 2.7 mW"; "above about 5 to 12 µs";
  "5 volts entered into 50 ohms gives about 10 volts on a high-resistance device".
- P8 must, backup 28 notes: field term "at least about 1.6 to 2 times weaker"; "a weak term around 20 V is not
  excluded".
- P9 must, backup 20 notes: the group's conclusion on the 80 °C extrapolation quoted with both alternatives.
- P10 should, backup 20: "about another 7 percent"; title "below 0.8 P_set the non-linearity follows the power";
  takeaway "our model: about −60 mV/K"; notes say it is a model estimate.
- P11 should, slide 13: see E5, E6; card "38–44 °C with other calibrations"; notes "would reach ... We infer it; we
  have not imaged it"; summary tile "A thermal set needs a hot spot (inferred)".
- P12 must, slide 12: reference 340 K; hysteresis "2.7 K (by slope: 3.4 K)" without the home-made ±0.4; takeaway
  "5.5 K below the group's nanogap device on heating, 0.9 K on cooling; above its oxidised films"; notes.
- P13 should, slide 5: "near 67 °C".
- P14 should, slide 18: title "Summary: a VO₂ threshold switch; 2p2 recovers in 0.1–1 µs" (the recovery is not given
  to R5C5, and not called sub-microsecond); takeaway "Next: Task 5 (10 kΩ, 1 nF, 2.0 V entered), predicted ≈ 55 kHz
  (40–64 kHz)"; notes.
- P15 should, slide 15: "entered", "about 2× on the device", "Our reading: readout heating", "just resolved".
- P16 should, backup 23: the 1/t50 law is in the notes only, as an assumption; a law without a holding level "fits
  almost as well"; the comparison with the DC reset current of R5C5 is removed (the G2b checker dropped it).
- P17 should, backup 27 notes: about 5 times (not 10) for 0.1 nF; 40–64 kHz and "may not oscillate at 4 volts at all"
  at the 2.90 V end; 167 MHz: arXiv version, epitaxial films on sapphire.
- P18 should, slide 11: title no longer circular; point "R5C5 also warmed most per milliwatt; the others four to eight
  times less (backup 28)".
- P19 should, slide 6: see E18; source "layer stack as in the lab manual, Fig. I.3.1b"; notes "as the lab manual
  gives them".
- P20 should, backup 28: row "Set time, HRS recovery (our set-up: device 2p2)", "under a 0.6–2 V readout", "weak
  probe"; our stack named in the source line and the notes.
- P21 should, backup 24: "E_a ≈ 0.24–0.26 eV near room temperature (rising towards the transition)"; notes: 2.7 K
  against 7.2 K, grain size of our chip unknown.
- P22 could, slide 17 and backup 29: "injection-locked; device characterised at 220 K"; "needs no cryostat".
- P23 could, backup 21 notes: heat-loss argument and the 0.1 V of the leads.
- P24 could, backups 25 and 26: "0.4–0.8 mV" (covers the report's 0.4 mV and the critic's 0.5–0.8 mV).
- P25 could, slide 9: see E7 (the figure itself says "sketch" and "values of our shot on R5C5").
- P26 could, slides 15 and 23, backup 27: "arXiv version" in the source lines and the notes.

Visual designer
- V1 must, slide 18: one-line title, no break at a hyphen.
- V2 must, slide 3: figCaption deleted; "Sketches, not data" in the one-line source; V_set and V_reset named in the
  takeaway.
- V3 should, slide 2: card column 3.2 in with two-line labels.
- V5 must, slide 15: one-line title and source; `time_scales_ladder.png`: the dashed 10 ns line stops under the
  heading, its label sits under it; `relax_2p2_recovery.png`: darker middle colours (1.2 V readable).
- V6 must, slide 16 / backup 27: in `loadline_design.png` the set jump is Hot and the reset jump Cold, green only for
  the 10 kΩ line; one frequency everywhere.
- V7 should, backup 20: one-line title, figCaption removed, label moved.
- V8 should, backup 21: figCaption deleted (the slope is in the notes).
- V9 should, backup 23: one-line figCaption.
- V10 should, backup 29: takeaway says what the picture shows; formula in the notes; one-line source.
- V11 should, slide 9: one-line title, right head "nominal 4.7 kΩ".
- V12 should, slide 12: one value for the metallic resistance (60 Ω, see "decided differently").
- V14 should, slide 5: three points of one short line each.
- V16 should, slide 18: four simplified thumbnails on one canvas (`figures/thumbs.py`: `thumb_loop`, `thumb_rt`,
  `thumb_thermometer`, `thumb_recovery`), so the tiles line up and one feature each can be read.
- V19 could, slide 11: "sets at 2.9 V in loop 1".
- V20 could, slide 13: one-line source.
- V21 could, slides 10–13: figure on the left on slides 11 and 13.
- V22 could, backup 27: frequency aligned with slide 16.
- V24 could, slide 1: only the set-up photo, larger; the chip is new on slide 7.

Speaking coach
- C1 must, timing: budgets 0:20, 1:20, 0:50, 0:30, 1:00, 1:00, 1:10, 1:00, 1:10, 1:30, 0:40, 1:25, 1:40, 1:40, 1:25,
  1:15, 0:45, 0:55, 0:25 (1200 s); cut-if-late list in STORYLINE.md and AUTHOR_NOTES.md; the "137 wpm = slack" line
  is corrected.
- C6 must, slide 10: the replacement note, as given.
- C8 should, slide 14: the inset is removed.
- C9 should, slide 12 (finding cut off in the brief): note shortened to 176 words; the "third higher" caveat is one
  short sentence.

Own findings while looking
- `circuit_task5_manual.png` had type a third smaller than the other schematics: redrawn in `assets/` with labels of
  38 to 52 px (the study-file version in `Research/simulations/W1/` is untouched).
- Slide 16 and backup 27 cite Pollner et al. 2026 for the burst drive and the 50 Ω read-out (`OPERATOR_FACTS.md`,
  point 3); backup 27 notes say that the group's devices need more than 4.5 kΩ.

### Decided differently, or rejected (with the reason)

- E4 must, slide 6 ("label the stack as not documented"): rejected as stated. The lab manual documents it (Fig. I.3.1b,
  p. 4: Pt 60 nm on Ti 5 nm, gap about 30 nm, VO₂ 50 nm, on SiO₂); the physicist says so, and the coordinator
  corrected the consistency notes (`STACK_CORRECTION.md`). The true part is applied: the layer under the SiO₂, which
  the manual does not show, is labelled "substrate (not shown in the manual)".
- E2, funding line and "Department of Physics, BME": not added. The lab manual has no funding statement and names no
  department; whether the grants of the 2023 and 2024 papers cover this chip cannot be verified. Open question for
  the student.
- E9 / P18 / P14 titles: where two critics proposed titles, the one-line version was taken or written, because a
  title that wraps costs figure height: slide 14 "Short pulses need more power: 1.6 mW failed, 4–5 mW switched"
  (designer's; the examiner's dropped device 2p2), slide 11 "Only the lowest-resistance device switched below 4 V",
  slide 18 as in P14 above.
- E10, "about 58 kHz (55–61; 45–70 kHz)": superseded by the checked numbers of chapter W1 that the physicist asks for
  (54 kHz with the assumed 0.1 nF of cable, 59 kHz without, 40–64 kHz over the drift).
- E12 / V12, "61 Ω": 60 Ω is used on the card and in the figure (label rounded to 5 Ω in `figs.py`), because the
  report and LAB_CONTEXT quote 60 Ω and backup 25 argues with it.
- E12, "hysteresis 2.7 ± 0.4 K": the ± was the first editor's own estimate; the physicist's "2.7 K (3.4 K by the
  steepest slope)" is used.
- E14 could, slide 2: "45 nm CMOS, Sze 2017" not added: chapter A1 attributes the 45 nm statement to another paper
  (Sebastian 2020), not to Sze's Fig. 22, so it is unverified for this number. No range added either. The card says
  "one multiply-add" and the notes "the multiply-and-add step".
- E21 / V17 could, slide 19: no photo. The closing pattern has no picture slot, and with reference [8] and 15 pt type
  the column is filled to two thirds.
- E24 / V23 could, backup 28: no bar chart and no figure beside the table; both critics call the table acceptable in
  the backup. The set current is "0.092 mA" without an uncertainty: none is verified in the report or a chapter.
- P2, "start at 2.25–2.5 V entered (72–95 kHz)" and the burst length: on backup 27 (takeaway, note, notes), not on
  the main slide, whose captions are already two lines each.
- P15, "make the 0.9 / 0.95 labels agree": both are true (the curves drawn are 0.6, 0.9, ... V; the eight shots of the
  mean are those from 0.6 to 0.95 V). The caption now says "at 0.6–0.95 V entered readout (8 shots)".
- V4 must, slide 14 ("one-line captions, the rest into the notes"): done only in part. The physics lens and the
  course rules need the 12 % fall, R2C5, the uncertainties and the reason for the factor of two on the slide. So:
  one-line title, one-line source, two-line captions (about 75 words outside the figures, before about 110), and the
  factor-of-two explanation sits inside the left figure where the inset was.
- V5 / V6, slides 15 and 16: captions are two lines, not one, for the same reason (entered against on-device
  voltage, the assumptions of the model).
- V13 should, backup 25: figure width stays 4.6 in. With 5.2 in the table cells wrapped ("5.04 ± 0.06" broke). The
  empty gap is filled by the longer note; the delay label is Ink; empty cells carry a dash.
- V15 could, backup 22: the four-line method note inside `pulse_power_ladder.png` stays: it states how every voltage
  on the slide was obtained.
- V18 could, slide 4: `three_families.png` not enlarged (needs a new layout of the SVG; the pattern box is fixed).
- C2, C3, C4, C5, C7 must (replacement notes for slides 18, 13, 14, 15, 16): the coach's structure, sentence length
  and budgets are kept, the wording was changed where the physics lens contradicts it: slide 13 "a thermal set needs
  a hot spot ... We infer it; we have not imaged it" (not "the set starts in a hot spot"); slide 14 the reason for
  the 9 V (50 Ω load setting, not "the reference channel clipped") and the clause "the resistance fell by about a
  tenth" (examiner's must E3; the coach wanted it left to the backup); slide 15 "Our reading: ..." and "a fifty
  nanosecond average"; slide 16 rewritten for the manual's circuit; slide 18 no "recovery below a microsecond" for
  one switch, and no repetition of the temperature run as a next step.
- C4, incubation time by the group's definition (78 ± 3 ns from 10 % of the edge): in the notes of backup 22, not on
  slide 14.

## Round 2 (25 Nov 2026)

Editor's pass on the round-2 findings of three critics (examiner with the evaluation form, physicist of the examining
group, visual designer): 20 + 20 + 20 = 60 findings (numbered here X1–X20, P1–P20, V1–V20 in the order of the brief). Order of precedence where they disagree: physics, course rules,
clarity, looks. Result: still 19 main slides and 10 backup slides, same slide list and order; time budgets sum to
20:00; the speaker notes of the main slides hold 2570 spoken words (19:46 at 130 words per minute), of which 112
words (52 s) are marked "[cut N: ...]" as passages to drop if the talk runs late. The build validates and reports no
missing picture; every changed slide and the four contact sheets were looked at after the last build
(`render/slide-NN.png`, `render/sheet-N.png`). Checked in the LibreOffice render only: nothing here was looked at in
Google Slides.

Numbers were changed only to values verified in chapter X2 and its checker's report (uncertainty budgets), W1 and its
checker (Task 5), S1's checker, `_settled.md`, G2b / B4 (pulse powers) or the source PDF (Schmid 2024, p. 8).
`NUMBERS.md` marks every such row **R2**.

Layout file: `build_deck.js` now writes subscripts 25 % below the baseline (pptxgenjs' default is 40 %), and the
closing pattern takes `leftSize`, `leftGap`, `refGap`. New figure script `figures/figs_task5_trace.py` (slide version
of the predicted trace; the model data are read from `Research/simulations/W1/`, nothing is recomputed).

### Applied

Examiner (course evaluation form)
- X1 must, slides 9 and 25, "both / every method reads 10 % above nominal": slide 9 caption "Above the nominal value:
  pulsed +7 %, DC +10 % (open)"; backup 25 takeaway "the resistor reads 7 % (pulsed) to 10 % (DC) above nominal: open";
  both notes rewritten (pulsed 7 %, DC 10 %, multimeter 11 %).
- X2 should, slide 9, two kinds of ±: `pulse_smd_resistance.png` now says "points scatter by ±40 %" / "±2 %", "mean R =
  5.04 ± 0.09 kΩ (error estimate)" and "scatter: half the 16–84 % spread of single points"; the caption and backup 25
  say where the ±0.09 comes from.
- X3 should, slide 12 takeaway: "About 5 K (± 2 K) below the group's nanogap device on heating, equal within error on
  cooling"; notes "six and a half kelvin below it, plus or minus two" (X2).
- X4 should, slide 12 card and backup 24: "hysteresis 2.7 ± 0.4 K (between the steepest slopes: 3.4 K)". The round-1
  rejection was wrong: the ±0.4 K is X2's (section 5) and S3's. Backup 24 notes give the reason (offsets cancel).
- X5 should, slide 14, device R2C5: removed from the slide (first option of the finding); one sentence about it is in
  the notes of backup 22.
- X6 should, slide 15: notes say "Pollner and co-workers saw the same in their oscillator devices: a readout offset
  slows the reset from nanoseconds to beyond a hundred"; the right caption ends "In the group's devices, too, a
  readout offset slows the reset [8]"; left caption "≈ 1.0 ± 0.2 µs at 2.0 V (one shot: 1.05 µs)" (X2 section 8).
- X7 should, slides 16 and 18 against backup 27 (what to type): slide 16 "enter V_e = 2.0 V (design point; with margin
  2.25–2.5 V)"; summary takeaway "Next: Task 5, 2.0–2.5 V entered (model: ≈ 55 kHz at 2.0 V, 40–64 kHz)"; notes of 16
  "I would start higher, at about two point three volts entered"; backup 27 takeaway "enter 2.25–2.5 V".
- X8 should, slide 13 card 3: "at the reset, 3 of 4 loops (a hot spot at 58 °C needs 0.24 ± 0.02 mW)"; the notes say
  "in three of the four loops".
- X9 should, source-voltage names: the oscillator panel of `oscillator_to_computer.png` (slide 17) is labelled E, as
  on slide 16 (was V_0, defined nowhere); slide 16 writes "an electromotive force (EMF) E" once; the abbreviation AWG
  is gone (the circuit says "Generator" and "Scope CH1"; OSC is gone too); backup 27 defines E in its note. Now:
  V_drive for the DC source (slides 7, 10), E = 2 V_e for the generator (slides 16, 17, 27).
- X10 should, time plan: the cut-if-late passages are marked in the speaker notes themselves as "[cut 1: ...]" to
  "[cut 5: ...]" (slides 17, 2, 11, 15, 12; 15 + 8 + 9 + 11 + 10 = 52 s); `make_script.py` and the word counts leave
  the markers out; AUTHOR_NOTES and STORYLINE give the rule "over 19:30 in the first rehearsal: make cuts 1 and 2
  permanent".
- X11 could, slide 11: "52.3 ± 0.4 kΩ (5 Nov)", slide 12 "54.3 ± 0.3 kΩ (24 °C, 12 Nov)"; "(backup 28)" became
  "(our estimate)".
- X12 could, slide 18: title "Summary: a volatile VO₂ threshold switch that heats itself" (one message, ours; the
  self-heating is measured, the thermal set is not claimed); tile 1 "(mean of four loops)"; tile 4 "set within 30 ns
  at ≈ 4 mW".
- X13 could, slide 8: the left formula of `circuit_pulsed.png` carries η; source line "on the result slides R(t) is
  averaged over 50 ns".
- X14 could, slide 10: the plot says "loop 1 of 4: set at 2.90 V"; source line "plot: loop 1 of 4 · cards: mean ±
  standard deviation of the four loops"; the notes say "in this loop at two point nine volts".
- X15 could, slide 12 card 3: "60 ± 5 Ω as a metal (with the leads)" (X2 section 6).
- X16 could, slide 13: figure label "dashed: ≈ 1.9 × the mean rise (35 K instead of 18 K; inferred)".
- X17 could, slide 3: "Aguirre 2024 [1], Liu 2023 [2], Huang 2024 [3]".
- X18 could, backup 22: bar label "(0.15 s per point)"; the first point is longer, which fills a part of the column.
- X19 could, backup 24: axis "Inverse temperature, 1/T (10⁻³ K⁻¹)".
- X20 could, slides 6 and 26: slide 6 see V15; backup 26 has longer points (see P13, P5).

Physicist
- P1 must, backup 24 notes, sign of the sensor lag: "a lag between sensor and chip hardly moves the centre of the
  loop ... a sensor that trails the chip makes the loop look narrower, by about 0.17 kelvin per second of lag"; "a
  narrow loop can mean a fine-grained film ... or a sensor that trails the chip by about 25 seconds; one run cannot
  separate them, so I do not call the 2.7 kelvin explained".
- P2 must, slide 12 and backup 24, absolute temperature scale: slide 12 source line "±1 °C: reproducibility; absolute
  scale ±2 K more (thermometer)", notes "the absolute scale has about two kelvin more, mostly the multimeter's
  tolerance"; backup 24 caption and notes (multimeter tolerance up to about 3 K, worst case 65.7 °C, "significant
  against 340 kelvin, but we cannot separate a film property from a calibration offset ... the film is the more
  plausible cause"); "can be excluded" is gone.
- P3 must, slide 9 and backup 25: 5.04 ± 0.09 kΩ (caption, figure, table row); "2.5 % apart, within the uncertainty";
  backup 25 takeaway "Pulsed and DC agree (1.4σ)"; the note under the table says what the ±0.09 adds; the notes say
  that DC and the needle reading share the handheld meter and that a common scale error of about 3 % would reconcile
  the three values (a hypothesis).
- P4 must, backup 20: the takeaway no longer calls V_set(T) "the deciding test" (it is now only the bound on V_c,
  one line); the notes say "the discriminating experiment", that the set voltage alone does not decide, and what the
  group's device showed (set voltage as either mechanism predicts; set power to 80 instead of 66 °C, two
  explanations left open).
- P5 must, backup 26: "62 kΩ in long readouts before the pulse (51 kΩ in the short pre-pulse, on an edge spike),
  67 ± 1 kΩ after: about half of the +32 % still there (likely, not proven)"; "70–80 min later"; notes to match.
- P6 should, slide 16, the slow heat path: caption "slower or no oscillation if the slow heat path matters"; notes
  "our pulse data put the slow heat path of this device above about ten microseconds, close to this period ..."; the
  same in the notes of backup 27 (with the 27 kHz variant).
- P7 should, slides 16 and 27, the latch-up is conditional: "4 V entered would probably latch the LRS (0.76 mA; reset
  current 0.67 mA)"; backup 27 note and notes add "not with loop 2's 0.96 mA" and the 190 kHz.
- P8 should, one answer to "what would you type": see X7.
- P9 should, source lines of 16 and 27: "circuit, burst and 50 Ω shunt: lab manual, Fig. III.5.1 (pp. 24–25) · short
  bursts (and R_S > 4.5 kΩ): Pollner 2026 [8]"; the notes of backup 27 say how Pollner's in-line arrangement differs.
- P10 should, slides 14 and 22, pulse powers: title "1.6 mW failed, ≈ 4 mW switched"; caption "5 V entered,
  3.8–4.7 mW ... 4 V, 2.3–2.7 mW: no switch"; source "2p2: range of our three evaluations"; backup 22 "(upper
  estimates: 2.4 and 3.8 mW with the edge spikes removed)"; ASSETS.json no longer says "chapter check pending".
- P11 should, backup 24 notes: "the lab manual quotes about 68, the older value of 341 kelvin; crystals span 65 to
  68 degrees".
- P12 should, slide 13 notes: "a hot spot whose temperature rise is about twice the average rise, thirty-five kelvin
  instead of eighteen".
- P13 should, backup 26: head and text "2.90 → 2.67 V over four loops: monotonic, but p = 0.08 with four values;
  stage warming explains a tenth to at most a third of the fall"; notes "It looks like a drift, but four values
  cannot prove it"; the figure label says "falls: 2.90 → 2.67 V (p = 0.08)" instead of "drifts down", and the title
  of the slide is "the set voltage fell and the resistance rose with use" (was "drift of ...").
- P14 could, slide 17 and backup 29: takeaway "coloured maps (3–6 nodes) and solved Max-Cut (4–9 nodes) [5]";
  injection locking and 220 K in the source line; backup 29 notes "For Max-Cut, a signal at twice the oscillation
  frequency makes the phases binary" and "without a cryostat, although the devices of Maher and co-workers ran at
  220 kelvin, because the voltage window ... shrinks at room temperature".
- P15 could (in part), slide 15 and backup 28: notes "set within fifteen to thirty and are back within six hundred
  picoseconds"; backup 28 "under a readout of 0.6 to 2 V (entered)". The change of "15–30 ps": see rejected.
- P16 could, slide 14 right caption: "here R halves within one 10 ns sample after 30 ns (15 shots: delay 37 ± 5 ns,
  halving in 1–3 samples)".
- P17 could, slide 16 trace: label "spikes 0.4–0.9 V (LRS at mA not measured)"; "the frequency would be read
  accurately, the spike heights would not" is in the notes of backup 27 (not of slide 16: time).
- P18 could, slide 13 reset card: see X8.
- P19 could, slide 12: the 0.9 K is gone from the slide; the notes of backup 24 say "our loop centre is about 3 kelvin
  below theirs, and the two transition definitions differ".
- P20 could, slide 2: "energy: one off-chip (DRAM) memory access against one multiply-add"; notes "from the main
  memory, off the chip" and "can cost more energy".

Visual designer
- V1 must, slide 18 tiles: non-breaking spaces inside every value ("60 ± 6 K/mW", "44 ± 1 °C", "2.79 ± 0.09 V");
  ", in all four loops" replaced by "(mean of four loops)"; tile 4 head on two lines like the others.
- V2 must, slide 15, `time_scales_ladder.png`: redrawn. No dashed line: the region faster than one scope point is a
  light band, named once at the bottom; the citations left the rows (they are in the source line); every label ends
  inside the frame; canvas in the shape of its slot, so the 13 pt type is shown at about 94 %.
- V3 should, slide 16: `task5_predicted_trace.png` redrawn by `figs_task5_trace.py` (labels in a band above the spike
  tops, period arrow between two spikes, white panels, italic T, f, t); `circuit_task5_manual.png` without the
  footnote line and without the empty strip above the circuit, small labels 46 px (13 pt on the slide).
- V4 should, slide 13: the lead-in is gone from the figure; takeaway "Only 44 °C on average at the set: the hot spot
  is inferred, a field contribution not excluded" (does not repeat the title).
- V5 should, slide 2: second option of the finding. `von_neumann_vs_neuromorphic.png` is redrawn on a canvas of
  2064 × 1200 px (the box beside the card column), so its labels are shown at 13 pt and the box is filled; the card
  column stays (cardH 1.5 for the three-line label).
- V6 should, slide 17: one-line takeaway (84 characters), one-line source.
- V7 should, backup 20: the published-device model is Green dashed, the best line Green solid; one-line takeaway.
- V8 should, slide 12: the bulk line and its label are Green, the label horizontal at the top.
- V9 could, backup 24: both literature lines Green (two dash patterns), labels horizontal above the plot area.
- V10 should, backup 26: non-breaking spaces between numbers, ± and units.
- V11 could, backup 22: "re‑analysis" with a non-breaking hyphen.
- V12 could (in part), backup 27: headers "EMF window (V)" and "At 2.0 V entered"; one-line takeaway; the inequality
  moved into the note; f(C), the 1/f line and the burst length moved into the spoken notes. The note is five lines
  instead of seven but keeps f(E): see "decided differently".
- V13 could, backup 28: takeaway "4× the set power, a weaker field term: a current path longer than 30 nm?
  (hypothesis)" on one line; the cell no longer breaks inside the range.
- V14 could, subscripts: `build_deck.js` writes baseline −25 % for every subscript (LibreOffice render: "V_set",
  "T_eff", "V_c" sit at their letters now). Not checked in Google Slides: see open points in AUTHOR_NOTES.
- V15 could, slide 6: `device_nanogap.png` cut to the drawing (1488 × 900 px), figW 6.8, so the dimension labels are
  shown at 13 pt; "substrate †" with "† not shown there" in the source line; the legend sentence is the third point
  ("the orange volume is metallic only while the current heats it"); points at 20 pt fill the column.
- V16 could, slide 5: points at 20 pt with a larger gap (the column ends where the sketch ends).
- V17 could, slide 10: the value box is gone from `iv_loop_r5c5.png`; "high resistance state" on one line above its
  branch.
- V18 could, backups 21 and 23: `lrs_filament.png`, `mechanism_power_vs_voltage.png` and
  `relax_2p2_recovery_wide.png` are drawn on a flatter canvas (11.8 × 4.0 in), which fills the slot above a takeaway
  card to 88 % of the width (was 81 %); on 23 the figCaption moved into the source line.
- V20 could, slide 19: heading "Nanosensors Laboratory, HUN-REN Centre for Energy Research"; left column 17 pt,
  references 16 pt, so both columns end near y = 6.4 in.

Own findings while looking
- Slide 10, `iv_loop_r5c5.png`: the reset label had a leader into the corner where the HRS label now sits; it stands
  beside its dot.
- `pulse_smd_resistance.png`: the grid lines ran through the two label lines; the labels have a white ground.
- `mechanism_power_vs_voltage.png`: on the flatter canvas the note "beyond: faster than linear" touched the axis; moved up.
- `time_scales_ladder.png`: the outer tick labels were cut at the canvas edge; the axis runs a little further.
- Caption height: the four two-figure slides of the main part and backup 24 use `capH: 0.78` (three caption lines).
- `make_script.py`: the "words fit" rate is 130 words per minute, as in the budgets (was 125).

### Decided differently, or rejected (with the reason)

- P15 could, "incubation down to 15 ps" instead of "15–30 ps" (figure, backup 28, notes): rejected. The critic relies
  on the G2b checker's remark that the paper's text says only "down to 15 ps". The paper's text, p. 8 of the local
  PDF, re-read in this round: "in good agreement with the experimentally observed values of 15 ps < t_inc < 30 ps".
  So "15–30 ps" is the paper's own statement. Only the unit missing in the notes and "(entered)" were applied.
- P7, "0.77 mA": the slide says 0.76 mA. The critic's (8 − 0.23) V / 10.05 kΩ leaves out the model's r_on = 90 Ω and
  the shunt; chapter W1 and its checker give 0.76 mA (CH1 = 38 mV).
- P3, "DC 5.17 ± 0.01 kΩ": kept on the slides as the critic wrote it (the report's value). X2 gives ± 0.03 kΩ with
  the gain-mismatch bound of the two inputs; that is said in the notes of backup 25 and does not change the 1.4σ.
- P18 could (second half), slide 10 "0.30 V (three loops; one at 0.25 V)": not applied. The cards keep the four-loop
  mean 0.29 ± 0.03 V, the number of the report and of the summary; the outlier is shown and named on backup 26.
- P17, "under-sampled" in the notes of slide 16: put into the notes of backup 27 instead. Slide 16 already gained the
  slow-heat-path sentences (P6) and has 1:40.
- X9, "E plays the role of V_drive" in the caption of slide 16: not added; the caption is three lines and E is defined
  there as the electromotive force of the generator.
- X5, R2C5: removed, not kept with a sentence in the main notes: slide 14 lost 5 s to pay for slides 12, 13, 15 and 16.
- X18 / V11, backup 22 "widen the figure" or "move the method note": not done; the round-1 decision stands (the note
  states how every voltage on the slide was obtained) and the left column now holds one more line.
- X20, backup 26 "enlarge the figure or add a note": the three points are longer (P5, P13) and end 0.9 in above the
  takeaway; the figure stays at the size that keeps its type at 13 pt.
- V5, slide 2 as kind "stats": not taken. Three cards in a row above the picture would leave it a strip 2.3 in high,
  smaller than now. The finding's second option (redraw the picture taller) was taken.
- V8, slide 12 "figW 7.0": not applied. The two-line card labels need the column width; the plot is limited by its
  height, not by figW.
- V12, backup 27 "note of about 40 words": the note was cut from seven lines to five (12 pt), not to 40 words. The
  f(E) list stays on the slide, because it is the answer to "how does the frequency depend on the drive", the
  question the supervisor is most likely to ask; f(C) is in the spoken notes.
- V16, slide 5 "figW 7.0": no effect (the sketch is limited by the height of its box); only the type size changed.
- V19 could, slide 1: (a) the exercise name "Neuromorphic electronics: VO₂ memristors" as title: not taken. At 40 pt
  in the 6.6 in title column it still breaks into three lines ("Neuromorphic / electronics: VO₂ / memristors"), so it
  gains nothing and loses "nanogap". (b) enlarging the photo: not done. The photo is landscape and fills the width of
  the white panel; a portrait crop would cut off the labelled generator or the power supply.
- X10, "make the first cut permanent now": left to the rehearsal, as the finding says. Cut 1 is the only walk through
  the four panels of slide 17; dropping it in advance would leave a picture that is never explained.
- Round-1 decisions that the critics did not raise again stay as they are.

## Finishing pass (25 Nov 2026)

Editor's last pass before the talk, on seven inputs, in this order: the round-1 findings that never reached the editor
of round 1, the 18 settled statements (`Research/notes/_settled.md`), `OPERATOR_FACTS.md` and `STACK_CORRECTION.md`, the
outside review by a chat model (`AI_REVIEW_raw.md`; judged in `AI_REVIEW.md`), the mock examination (chapter S6 of the
study file), the speaking time, and a formal sweep over every rendered slide. Order of precedence: physics, course
rules, clarity, looks.

Result: 19 main slides (same list and order) and 11 backup slides (one new: slide 30). Time budgets sum to 20:00. The
notes of the main slides hold 2340 spoken words: 19:30 at 120 words per minute, the rate now used everywhere (it was
130). Every note fits its own budget (at most two words per second). Two passages stay marked "[cut N: ...]" (54 words,
27 s). The build validates and reports no missing picture; every one of the 30 slides and the four contact sheets were
looked at after the last change of each slide. Checked in the LibreOffice render only, not in Google Slides.

Files changed: `deck_spec.js`; `build_deck.js` (`figX` for the contents pattern); `make_script.py` (120 words per
minute, a per-slide budget check, the length of the cut passages computed); figure scripts `figures/figs.py`,
`figs_requested_g2a.py`, `figs_requested_dynamics.py`, `figs_requested_timt.py`, `figs_task5_trace.py`; schematics
`schematics/concepts/c5_vo2_transition.py`, `c2_synapse_neuron_iv.py`, `build_all.py`, `schematics/register_assets.py`;
`../assets/ASSETS.json`; `DECK_API.md`, `NUMBERS.md`, `AUTHOR_NOTES.md`, `../STORYLINE.md`; new `AI_REVIEW.md`.

### 1. Round-1 findings that had not been received (speaking coach C10–C28, the designer's overall remark)

All four critics' lists in `QA_round1_findings.json` were compared with the round-1 log: the examiner's 25, the
physicist's 26 and the designer's 24 findings had all been handled; of the coach's 28, numbers 10 to 28 had not. Each
was checked against the deck as it is now. The coach wrote for 130 words per minute; the budgets of this pass are
tighter (120), so his texts were used for what to remove, not copied.

Applied
- C10, slide 2: 128 words in 1:05. Removed "Every number that a neural network multiplies has to travel over this bus"
  and "with eighty-six billion neurons" (the picture and the card show them). The long IEA sentence he objected to was
  already gone; the year is written as it is said.
- C11, slide 7: budget stays 1:10 (his proposal). Removed "row five, column five", "of two point one seven kilo-ohms"
  and "The resistor also limits the current once the device switches": all three are printed on the slide.
- C12, slide 9: his cut "drop the DC value and point at the green line" is made; the walk through the three pulses is
  "read, switch, read again" (the head of the figure); the two scatter percentages are left to the figure. 1:05.
- C13, slide 3: "Both sketches show current against voltage" removed, as he offered.
- C14, slide 11: the walk through the plot is normal text again (it was a cut passage), without the two resistance
  ranges that the plot prints.
- C16, slide 5: "The top of the sketch shows why" and the size of the gap removed (on the slide).
- C17, slide 6: shortened to 107 words; "as the lab manual gives them" removed (the source line says it).
- C18, slide 8: "measured with both needles on one pad: 0.98" removed, as proposed (the schematic prints η; backup 25
  has the test).
- C19, slide 4: the list of the four results is "Then the results."
- C20, slide 17: Max-Cut is said in words ("the splitting of a graph in two"); "within twenty-five cycles" removed
  (not on the slide); the walk through the four panels is three short sentences and stays the first cut.
- C21, slide 19: three short sentences instead of one of 44 words.
- C22, slide 1: kept, with "Good evening" (the talk is in the evening; chapter S6).
- C23, backup notes as answers: every backup note has a line "Short answer: ..." after the question line (about 40 to
  60 words); the long text stays as material. His texts were corrected where the physics has moved since: a lagging
  sensor narrows the loop (B5); pulsed and DC agree at 1.4σ and the resistor reads 7 to 10 % high (B6); four values
  cannot prove a drift (B7); "about 55 kHz, between 40 and 70", no "few megahertz" (B8); the 9 V follow from the
  generator's load setting and were not measured in that shot (B3).
- C24, incubation time by two definitions: no slide of its own. Slide 14 says "on the flat top"; backup 22 gives both
  (37 ± 5 ns from the start of the flat top, 78 ± 3 ns from 10 % of the edge); backup 30 has the row.
- C25, energy per set: in the notes of backup 22 (about 220 pJ to the set against about 5 fJ in the group's picosecond
  experiment; the 8 V pulse delivered about 300 pJ without a set, so the power decides). Numbers of chapter G2b.
- C26, noise: backup 26 has a fourth point, "Noise before the set: not measured" (each DC point is a mean of 20
  samples; scatter of the set voltage around its trend 0.9 %, the group's devices about 1 %), a paragraph in the notes
  and Schmid et al. 2026 in the source line.
- C27, "what would you measure next": the last paragraph of the notes of backup 30.
- C28, numbers that differ between the question bank and the deck: the deck now quotes the settled ranges (below), so
  an answer learnt from chapters S2 or S6 matches the slide.
- Designer's overall remark. (1) Squeezed figures: slides 2, 20, 21 and 23 were redrawn in round 2 (now 98 to 105 %).
  In this pass `rt_r5c5.png` and `thermometer_teff_power.png` are drawn for their slot (6.85 × 4.25 in; slides 12 and
  13 show them at 102 % and 96 %, were 96 % and 93 % with white margins), and the picture of the contents slide is
  larger (93 %, was 83 %). (2) Captions and sources: every source line is one line. (3) Summary: done in rounds 1 and
  2. (4) One frequency: see section 2.

Decided differently, or rejected
- C15 (numbers as words) for the backup notes: not done. They are material for free answers, not a text to read; the
  short answers are meant to be said in one's own words.
- C20, 0:45 for slide 17: it has 0:40; the 5 s went to the summary.
- C24, C25, C27 as slides of their own: no. Each belongs to an existing answer, and one new backup slide (30) covers
  the hardest questions that had none.
- C13, "of the same sign" and "It cannot store, but": not added (words; the picture shows both).
- Designer's remark for slides 3, 8, 17 and 29 (wide schematics at 84 %): not redrawn. Their labels are 44 px, which
  is 11 pt on the slide and readable; a new layout of four hand-written drawings on the evening before the talk risks
  new faults. Listed in AUTHOR_NOTES.

### 2. The 18 settled statements: what differed, and the correction

- Rows 1 and 2, oscillator frequency. The summary (takeaway and notes) says "≈ 55 kHz, between 40 and 70 kHz" (was
  "≈ 55 kHz at 2.0 V, 40–64 kHz"). Slide 16 keeps the numbers of the manual's bench circuit, "≈ 54 kHz with 0.1 nF of
  cable, 59 kHz without", and gives the range as "between 40 and 70 kHz over the drift of *V*_set"; said as "about
  fifty-five kilohertz, somewhere between forty and seventy". The notes of backup 27 say which range is which (40 to
  64 with the cable, up to about 70 without). ASSETS.json: "of the order of 100 kHz" removed from `loadline_design`
  and from the unused `circuit_oscillator`.
- Row 3, pulse powers. R5C5: "1.5–1.6 mW (one shot)" on slide 14, backup 22 and in the bars (was 1.58 ± 0.04 mW: the
  ± of one evaluation). Device 2p2: no set at "2.3–2.9 mW" (slide 14 had 2.3–2.7, backup 22 had 2.7 ± 0.2), set at
  "3.8–4.7 mW" (backup 22 had 4.7 ± 0.1); title and summary "4 to 5 mW" (was "≈ 4 mW"). `pulse_power_ladder.png` is
  redrawn: each pulse is a bar to the low end with a lighter piece to the high end, and the note under it says what
  the two ends are. "Six times the DC set power" is no longer said on slide 14.
- Row 4, the response of R5C5: "12 to 20 % below the 62 kΩ of longer low-voltage readings" on slide 14 and backup 22
  (was "about 12 %", "12 ± 3 %", said as "about a tenth").
- Rows 5, 6 and 18, whose device: "a neighbouring device" is "another device of the same chip" (nothing says where 2p2
  sits). Slide 15 says that the recovery times are upper bounds (the readout heats). Backup 23: "The data do not show
  a level above which the device would stay on."
- Row 8, temperature before the set: the figure of slide 13 says "16–23 K below" (was "16 ± 1 K"); the notes say "at
  least sixteen kelvin"; the card says "other calibrations give 38 to 44 °C".
- Row 12, differences in kelvin: ASSETS.json said "hysteresis 2.7 C" and "heating 5.5 C below the device"; now kelvin,
  with the ± 0.4 K and the loop centre (about 3 K below the group's device, 5.6 to 8.5 K below crystals).
- Row 14, after the thermal cycle: the takeaway of backup 26 is "The film path changes with use (cause not
  identified)" (was "The device or its needle contact changes with use"); the notes give the reason of the settled
  list (the rise scaled with the film resistance).
- Row 15, set voltage over the loops: the question line of backup 26 says "fall", not "drift"; the group's
  cycle-to-cycle spread of about 1 % is on the slide with its source. ASSETS.json lists the four values with three
  decimals (the third is 2.775 V: 2.77 in the figure script, 2.78 in the settled list).
- Row 16, energies: backup 29 says "3.9 nJ stored per spike"; its notes and those of backup 27 name the three energies
  (3.85 nJ in the capacitor, 5 to 6 nJ in the device, about 15 nJ from the supply).
- Rows 7, 9, 10, 11, 13 and 17: the deck agreed (checked slide texts, figure annotations, source lines and notes).

### 3. OPERATOR_FACTS.md and STACK_CORRECTION.md

Both were applied in rounds 1 and 2 (supervisor named with his role and the 2p2 data set, not named twice; "substrate †";
"as the lab manual gives them"). Added: the caption of slide 16 sets our design value beside the paper's measurement
("*R*_S > 4.3 ± 0.2 kΩ (the group's devices: > 4.5 kΩ [8])"), and the makers of the samples are named as the manual
names them (Nanosensors Laboratory, Institute of Technical Physics and Materials Science, HUN-REN Centre for Energy
Research; "Contributions", p. 26 of the manual, re-read).

### 4. Outside review by a chat model

See `AI_REVIEW.md`: 14 points applied (its table); the others were either covered before this pass or are wrong or
not applied, each with the reason.

### 5. Mock examination (chapter S6)

The five hardest questions and the backup slide that now answers each:
1. No thermal memory, mean power at 55 kHz: backup 27 (in the note on the slide and in the notes: 5 to 6 nJ per period,
   about 0.3 mW, as much as the DC set power; the slow heat path is not short against the period; the test).
2. 4 V on 2p2 at a 2.0 V readout, is *t*_50 a property of the device: backup 23 (about 2 mW, a second weaker
   programming pulse; even 0.12 µs is an upper bound); slide 15 says "upper bounds".
3. The real uncertainty of 44 °C, and whether a hot spot is needed at all: new backup 30; backup 20 notes; the figure.
4. Linear in *P* is almost quadratic in *V*: backup 20 notes (rms 0.9 % against 2.1 % for *V*², from the table of
   chapter G2a; flat below 0.4 V, where the group found its term).
5. What is known about device 2p2: backup 22, a fourth point (file headers and a pulsed HRS of about 33 kΩ; no DC loop;
   scaling to R5C5 is an extrapolation).

From "what the examiners missed", applied: the title of slide 14 names both devices; "one shot" on slide 14; "on the
flat top" and "s.d." for the delay; the summary says "readout 0.6 to 2 V" and "would need"; "in the HRS the pulsed
error is about 10 %" on slide 9; drive steps on slide 10 and the ramp rate (≈ 5 K/min; 5.4 and 4.8 K/min in the data)
on slide 12; the summary's source line says "one of five devices, one thermal cycle"; the reason for "spikes after the
edges: not used" (a parasitic current of the chip) and the spike current of Task 5 (8 to 18 mA, about ten times the
largest current the device carried) are in the notes of backups 22 and 27; backup 28 says "one hypothesis among
several", gives the 1.7 to 3.5 V of the 2023 paper and names the group's 2026 devices with Pt/Ti contacts; slide 3
says "nothing stored"; slide 6 says "the electric field also lowers the resistance"; 5.6 fJ is "per synaptic event".

Not applied: the energy per spike on main slide 16 (its captions are full; it is on backups 27 and 29); "44 °C ± 1
(stat.) − 6 (syst.)" as a notation on the card (the card and the figure give the range in words); a definition of
"injection-locked" on slide 17 (it stands in the source line; the notes of backup 29 explain it).

### 6. Speaking time

Budgets (old → new where changed): slide 1 0:20 → 0:25, slide 9 1:10 → 1:05, slide 10 1:25 → 1:20, slide 13 1:45 →
1:40, slide 17 0:35 → 0:40, slide 18 0:55 → 1:00; sum 20:00. Words 2570 → 2340. The cuts are whole sentences that the
slide shows (listed under C10 to C21 above) and, further: slide 10 "while the current changes by a factor of two and a
half" and the two mean values (the cards); slide 12 "mostly the multimeter's tolerance" and the comparison with the
group's device (the takeaway); slide 13 "Before the set, the resistance falls", "plus or minus six" and the two reset
powers (the blue card); slide 14 the pulse length, the reason for the factor of two ("the figure says why") and "six
times the DC set power"; slide 15 the picosecond sentence; slide 16 "Channel one reads ..." and "Our report said
about ninety ..." (the caption). New sentences where the physics asked for them: slide 9 (static check, 10 % at
50 kΩ), slide 14 (the set is a different time), slide 15 (upper bounds), slide 16 (the model forgets its heat).
Cut passages left: 1, slide 17 (18 s); 2, slide 2 (9 s).

### 7. Formal sweep

- Titles: one line in the same position on every slide; slide 14 has two lines (it names both devices).
- No text touches or overflows. Found and repaired on the way: the summary tile of device 2p2 ran into its text; three
  source lines (12, 18, 28) and the title of slide 8 had wrapped; the takeaway of backup 22 and the left caption of slide 16 had one line too
  many; the points of backup 26 reached the takeaway.
- Symbols: the trace of slide 16 says "period 18.6 µs: 54 kHz" (*T* is the temperature on the result slides, *f* was
  named nowhere); *V*_c is named in the takeaway of backup 20; "frequency" is written out on backup 27; "rank test"
  beside *p* on backup 26.
- Colours: hot = set, metallic, heating; cold = reset, insulating, cooling; green = reference, model or fit: checked
  on every data figure (the bars of backup 22: set in Hot, no switch in Slate).
- Title slide (name, lab partner, course, affiliation, date), contents, summary with what comes next,
  acknowledgements (supervisor, lab partner, makers of the samples), references, slide numbers: present.

Kept as it was, on purpose: "2.79 ± 0.09 V" as mean ± standard deviation of four loops (the report's number; the
source line now names the fall, backup 30 says what the ± is); "DC 5.17 ± 0.01 kΩ" on slide 9 (the ± 0.03 of chapter
X2 is in the notes of backup 25); "about 5 K (± 2 K) below the group's nanogap device on heating" on slide 12.
