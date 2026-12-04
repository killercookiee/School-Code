# Final check (independent checker, 25 Nov 2026, after the finishing pass)

I did not edit this deck before this check. I checked it against `_settled.md` (18 rows), LAB_CONTEXT.md, the lab
report (`main.tex`), NUMBERS.md, the source PDFs, references.bib, TALK_GUIDELINES.md, OPERATOR_FACTS.md and
STACK_CORRECTION.md.

## What was checked (counts)

- **Slides.** All 30 rendered slides (19 main, 11 backup) were looked at, and slides 15 and 24 again after the rebuild.
- **Numbers.** I read 1165 numeric tokens in full: 717 in the slide text (titles, cards, points, captions,
  takeaways, sources, tables) and 448 in the speaker notes. The count also includes device names, reference numbers,
  years and page numbers. Every physical quantity among them was compared with the settled list, the lab report,
  NUMBERS.md and the figure annotations on the same slide. The repeated quantities agree across main slides, summary and backups:
  - V_set and V_reset;
  - P_set;
  - T_IMT;
  - T_eff;
  - R_th;
  - the pulse powers;
  - 12–20 %;
  - t50;
  - the 37 ± 5 ns delay;
  - 55 kHz / 40–70 kHz;
  - R_S > 4.3 kΩ;
  - the energies (3.85 / about 6 / 14–15 nJ);
  - +32 %.
- **Lab report.** I compared 25 values in the report directly. Examples: R5C5 52.3 ± 0.4 kΩ, R_S 2.170 ± 0.005 kΩ,
  54.3 → 71.5 kΩ, 60.7 / 58.1 °C, the step and noise table of backup 25, and the 4.5 V / 333 ns pulse at 9.0 V.
- **Outside numbers, re-read in the PDFs.**
  - Pollner 2026: R_S > 4500 Ω; 28.8 ns and ≫ 100 ns reset with a readout offset; 167 MHz. The local PDF is the arXiv
    version, dated 12 Sept 2025.
  - Pósa 2023: Tc 66.22 °C with 7.2 K hysteresis; V_set 1.71 V; Fig. 6a set voltages of about 1.7–3.5 V for 20–40 nm
    gaps, read from the plot. This number was flagged as unverified by the finishing editor and is now confirmed.
  - Schmid 2026: V_set variation of 1 %, s.d. 0.7 %. Also flagged and now confirmed.
  - Schmid 2024: 600 ps; 15 ps incubation.
  - Maher 2024: graph colouring up to 6 nodes; Max-Cut with 4–9 oscillators; 220 K.
  - Yi 2018: 23 firing patterns.
  - Sze 2017: 200× for DRAM.
  - IEA: there is no local PDF, so I relied on NUMBERS.md (A1_check).
- **References.** All 8 on slide 19 agree with references.bib (authors, journal, volume, first page, year). The
  sources on slides 2, 5, 13, 24, 26 and 29 also agree.
- **TALK_GUIDELINES.md, item by item.** All are met:
  - the title slide has the name, the date (26 Nov 2026) and the affiliation;
  - motivation (slides 1–4, about 2:50), then contents before the background;
  - methods with the quantities defined;
  - section pauses ("[pause]");
  - a summary slide with the earlier pictures and the outlook;
  - acknowledgements (Pollner named once, as in OPERATOR_FACTS);
  - sources on every slide and slide numbers;
  - no screenshots, and no half-empty slides;
  - temperature differences in K, never as % of °C;
  - the failures are not collected on one slide.
- **Timing.** The budgets sum to 20:00. There are 2339 spoken words, about 19:30 at 120 wpm. `make_script.py`
  reports "every note fits its budget". Slides 5, 14, 15, 17, 18 and 19 are exactly at their limit (2 words per second).
- **Layout.** Nothing overflows, overlaps or runs into the footer. Slide 14 is the only two-line title. Slide 11 has
  one point head that wraps to two lines, which is acceptable.

## What I corrected (deck_spec.js only; rebuilt, validated, re-rendered; Speaker_script.pdf regenerated)

1. **Slide 14, notes.**
   - Problem: the notes said "twelve to twenty percent below the resistance before the pulse". That contradicts
     settled row 4: the short pre-pulse sits on an edge overshoot and shows no change.
   - Now: "below what longer low-voltage readings give". The word count is unchanged.
2. **Slide 15, caption.**
   - Problem: "≈ 1.0 ± 0.2 µs at 2.0 V (one shot)" did not match the 1.05 µs in both figures, in backup 23 and in
     settled row 6.
   - Now: "(one shot: 1.05 µs)", which is the wording agreed in round 2 (NUMBERS.md). It still fits on three lines.
3. **Slide 13, notes.**
   - Problem: "the thermal resistance" did not say which one (settled row 7).
   - Now: "Its slope, the mean thermal resistance, is sixty kelvin per milliwatt". The note has 197 of its 200 words.
4. **Slide 12 and backup 24, notes.**
   - Problem: "six and a half kelvin below" bulk 340 K came from the X2-corrected 60.4 °C, which is not on any slide.
     Settled row 12 gives 60.7 °C, and 66.85 − 60.7 = 6.2 K.
   - Now: "about six kelvin, plus or minus two" (slide 12) and "about 6 plus or minus 2 kelvin" (backup 24).
5. **Backup 27, notes.**
   - Problem: the reset current of 0.96 mA was assigned to "our second loop". Slide 26's figure shows it at loop 3.
   - Now: "our third loop (cycle 2 in the report)". Settled row 11 says "loop 2" in the report's cycle names; the value
     is the same.
6. **Backup 26, notes.**
   - Problem: "a change of the device, its contact or its temperature".
   - Now: "a change of the device or its temperature", as settled rows 14 and 15 put it.
7. **Backup 24, source line.**
   - Problem: "Pósa, Nanomaterials 11, 212 (2021)" left out "et al." (the paper has several authors).
   - Now: "Pósa et al., …". The line still fits.

## What remains for the student to decide or verify

- **Slide 16.** It gives 59 kHz without cable for the manual's bench circuit (chapter W1). Settled row 1 gives
  "consolidated 58 kHz" for the report's circuit. Both lie in 55–60 kHz and the spoken phrase is "about 55, between
  40 and 70". Know why they differ if asked.
- **Slide 16 figure.** The leak before the set reads 87 µA, while backup 27 gives I_set = 0.092 mA. The model value is
  not the measured last point; be ready to say so.
- **Slide 14 title.** It says "no set at 1.6 mW" while the panel head says 1.5–1.6 mW. I left it, because the title
  would wrap to a third line.
- **Slide 18 notes.** "The recovery takes a tenth of a microsecond at low readout" does not say "at most". The slide
  has no spare words; say "at most" when speaking if it comes naturally.
- **Backup 27, table note.** "72 kHz at E = 4.4 V" is quoted in the notes as the value for 2.25 V entered (E = 4.5 V).
  The difference is small, but know it.
- **Pollner 2026 [8].** The numbers were read from the arXiv version (Sept 2025). Slide 15 says so; the caption of
  slide 16 and backup 27 do not. Pollner will be in the room: check R_S > 4.5 kΩ and the reset times against the
  journal version if you have it.
- **The value 6.5 K in the prep files.** The notes of slides 12 and 24 now say "about 6 K below 340 K". Three
  files still give 6.5 K and were not edited:
  - NUMBERS.md, row 90;
  - AUTHOR_NOTES.md, line 155;
  - QA_LOG.md, line 227.

  Say "about six" in the talk. The "worst case 65.7 °C" in the notes of backup 24 starts from the X2 value of
  60.4 °C, not 60.7 °C. Starting from 60.7 °C it would be about 66.0 °C, which is still below 66.85 °C, so the
  conclusion holds.
- **IEA (415 TWh, 1.5 %).** It is not checked against a local PDF.
- **Rendering.** The deck was checked only in the LibreOffice render. Open the .pptx in the program you will present
  from, and check the fonts, the non-breaking spaces and the two-line title of slide 14.
- **Rehearsal.** Practise the talk aloud with a clock. Six slides sit exactly at 2 words per second, and the "[cut N]"
  passages (27 s) are the reserve.
