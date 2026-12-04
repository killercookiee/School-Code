# S4 update (25 Nov 2026): reading plan after the new chapters

Build: `check_chapter.sh S4` prints CHAPTER OK (16 pages, no overfull boxes). Pages 1-5, 7-9 and 11-14 were viewed as images after the final build: the plans, the caution box, the longtable, the group-paper block, the figures list and the bibliography. The longtable breaks cleanly and the boxes are intact.

## What changed in `sections/S4_reading_plan.tex`

### Takeaways
All rewritten:
- 54 chapters, about 270,000 words, and about 19,000 words of takeaways. These are rough regex counts, not page counts.
- The new priority order and the reason for it: the examiner-in-chief is the first author of pollner2026vo.
- The 1-hour arithmetic.
- Pollner first in the reading list. The list has 27 sources and all of them are local.
- G2b is now checked. S1 and S5 are not checked.

### Why this matters
- The new priority order is explained.
- Rule 2 now lists every own-analysis chapter: G2a, G2b, G3a-c, W1-W3 and X2. It says that G2b's checker confirmed the resistance fall in the raw data, and that S1 has no check, so S1 is used only as a map.

### 1-hour plan
The plan is rebuilt in this order:
- S0, S1, X1b, W1, X1, X2, G2a, G2b, W2, W3. Their takeaways total about 3,800 words, about 32 min.
- Then the S2 "fifteen questions most likely" section as a self-test. It is 2,126 words, about 18 min.

Each item says what the reader can say afterwards. The numbers come only from checked chapters (X1b, W1, X1, X2, G2a, G2b, W2, W3). No number is taken from S1.

### 3-hour plan
The plan is rebuilt at about 12,200 words, about 102 min:
- the orange boxes and questions of the priority chapters;
- then B6 and R5;
- B2, B3, B4 and B8;
- C1 and G3a;
- the five course references;
- W4, the group's noise line.

The "afterwards" list was updated: the Task-5 trace, the Pollner Fig. 5 relaxation, the consolidated 58 (45-70) kHz, and Maher at 220 K (from the C5 repair, which has been checked).

### 5-hour plan
The plan is rebuilt:
- the group's papers themselves: Pollner Figs. 1, 4, 5 and 6; Posa 2023 Figs. 1, 2 and 6; Schmid 2024 Figs. 3 and 5;
- the C1 and B8 reconciliation subsections;
- the B3 and B4 questions;
- the wider picture: G1, B1, B5, C4, F1, F3 and two S2 sections.

### Ourlab box
- Now six sentences.
- Sentence 1 now uses X1's spread of the group's Vset.
- Sentence 4 no longer says "not yet independently checked".
- New sentence 6, on the Task-5 trace (W1 and X1b).

### Caution box
New items:
- the thermal time constant: B8/LAB_CONTEXT about 0.1 us against G2b's > 5 us, a conflict the G2b checker flagged;
- the Vset drift: X1 calls it "systematic", X2 gives p = 0.08;
- T_IMT: 60.7 C as read against 60.4(21) C in X2.

Updated items:
- the 9 V pulse: G2b is checked, with 12-20 % in the raw traces, 9.0 V against 9.05 V (G1), preferring G2b;
- the 2p2 delay: adds X2's reference points;
- the Task-5 frequency: adds X1b at about 50 kHz and W1 at 54/59 kHz, and prefers C1's consolidated 58 (45-70) kHz;
- the electrodes: adds the Pollner stack.
- the 9 V pulse and the 2p2 delay no longer attribute "no change" and "30 ns" to B4: the repaired B4 now follows G2b (78(3) ns, the report's "no change" explained by the parasitic overshoot).

### One-line table
- All 54 chapters, in the PARTS order of assemble.py, including S0-S5, W1-W4, X1, X1b and X2.
- The repaired chapters' lines now mention their additions: A3, B2, B3, B4, B8, C1, C5, D2 and G1.
- A note says that W5-W8 are reserved in PARTS but not written.

### Annotated reading list
The list now has 27 entries in three subsections.
- Every entry has a full citation: journal, volume, page or article number, and year.
- **The group's own papers.** pollner2026vo, schmid2024picosecond, posa2023interplay, schmid2026voltage, posa2021rational, molnar2026neural, molnar2026high, torok2026memristor, csontos2023picosecond.
  - I included Török 2026: it is a group paper, Pollner is a co-author, and it is an application of the Task-5 oscillator.
  - I included Csontos 2023: Halbritter is a co-author, and it is the origin of our transmission method.
  - The figure numbers come from X1 and X1b. Each entry has a two-sentence "why".
  - Pollner note: the local PDF is the arXiv preprint, and X1b's page numbers follow the published version.
- **The five course references.** The Maher entry now gives the 220 K reason from the checked C5 repair.
- **The rest.** 13 entries, shortened to two sentences each. Their numbers are those the earlier S4 checker passed.
- Every PDF file was checked to exist: 27 of 27, plus the two supplements named.

### Figures worth knowing
- Now 19 entries. They include the reproduced group figures from X1 (Posa 2021 Fig. 1; Posa 2023 Figs. 1 and 2; Schmid 2024 Figs. 3 and 5; Schmid 2026 Fig. 1) and X1b (Pollner Figs. 1, 4 and 5; Molnár Figs. 2 and 5; Török Fig. 7), W1's predicted Task-5 trace and circuit, C1's consolidated estimate, W2's LRS figure and W3's loop overlay.
- Duplicate source figures are named once, with the other chapter.

### Likely questions
- New Q: "What would Task 5 have shown on the oscilloscope?"
- The "what next" answer now points to W1 and W3.

### Cross-chapter figure references
All `\ref` to other chapters' figure and section labels were replaced by "chapter plus source-figure number" text. Undefined non-`ch:` labels make `check_chapter.sh` fail; the earlier version also failed for this reason. Only `\ref{ch:..}` and S4's own labels remain. All 53 chapter references point to existing chapters.

## Bib and notes
- `bib/S4.bib`: added torok2026memristor and molnar2026high, copied unchanged from X1b.bib. Three old entries (koomey2025electricity, brown2020language, mehonic2022brain) are no longer cited. I kept them because they do no harm.
- `notes/S4.json`: summary, problems, sources, figures_worth_knowing, and a new reading_plan_priority field.

## Not done / open
- S5 is not used: `notes/S5_check.md` does not exist.
- S2's takeaway still says G2b is unchecked. That is in S2's file, not mine.
