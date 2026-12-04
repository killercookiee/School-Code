Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# B2 repair (25 Nov 2026)

## What was added
- **A second source for the strain-free reference.** I added Wei et al. 2009, Nat. Nanotechnol. (`wei2009new`, doi 10.1038/nnano.2009.141, arXiv 0904.0596 read). In that work the buckling temperatures of suspended single-crystal nanobeams are plotted against 1/L^2, and the intercept gives T_c = 65.7 +- 0.2 C (p.3, Eq. 3). This value does not depend on the hysteresis. The method differs from Park 2013, but the group is the same (Cobden). Park's and Wei's values differ by 0.7 C, which is about 3 times their combined error.
- **A review value.** I also added Pouget 2021, C. R. Physique (`pouget2021basic`, open access). It gives T_MI = 340 K and adopts Park's triple point at 338 K for unstrained VO2. Both bib entries were made with doi2bib.py.
- **The reference is now stated as an open disagreement.** The stress-free nanobeam values (65.0 and 65.7 C) stand against the conventional 340-341 K. Cao 2009's 341 K is now described as their introduction's accepted value, not as their own measurement. This appears in takeaway 1, Synthesis (1), Open debates, the table (two new rows) and Q1.
- **An "Ask the supervisor first" item in the ourlab box.** It asks for the deposition route ("Sp" may mean sputtered; that is a guess from the chip name), the date ("150804" may mean 4 Aug 2015; also a guess) and the electrode metals. The briefing says Pt/Ti, Posa 2023 used Ti/Au, and the manual and the report state no stack. The "our value is normal" conclusion is now conditional in takeaway 2, Synthesis (1), ranked cause 1, the talk sentence and Q1. A new question was added: "Is your chip made like the devices in the group's papers?"
- **The sensor-offset caveat now sits next to the numbers.** It is placed under "What the numbers say" and in Estimate 1, with the arithmetic. The midpoint rose 59.4 - 24.9 = 34.5 K by the sensor. If the true transition is 65.0 C, the true rise was 40.1 K, so a sensor showing 86 % of the rise explains the whole gap; for 68 C the figure is 80 %. Takeaway 6, ranked cause 6 and the "Could your thermometer be wrong?" answer were softened to match, because they had implied that the thermometer is excluded.
- **A new figure, Fig. B2:fig:iv (`figures/B2/own_task2_iv_overlay.png`), with its script `figures/B2/iv_overlay.py`.** It overlays the Task 2 I(V) of all five devices from the raw data, on a linear and a log scale. A new Synthesis paragraph (4) and a new takeaway 7 go with it.
- **Notes updated.** In `notes/B2.json` I rewrote the summary and added 6 key_numbers, 2 sources, 1 figure, 3 doubts and 1 exam question.

## Key result
The two strain-free single-crystal values agree with each other at the 1 C level (65.0 +- 0.1 C and 65.7 +- 0.2 C), but both come from one group, while reviews keep 340-341 K. Our 59.4 C midpoint is therefore 5.6-8.5 C low depending on the reference, and it is "normal" only if the chip carries the group's oxidised film, which the supervisor has to confirm. In Task 2 the four devices that did not switch (82.8-91.2 kOhm) dissipated only 0.173-0.198 mW at 4 V drive, which is 67-76 % of R5C5's 0.26 mW set power. That fits a power threshold they never reached, but it does not prove one.

## What I could not do
- I found no third, independent-lab measurement of the zero-stress temperature. Cao et al. 2010 (Nano Lett.) is closed access according to OpenAlex. Two OpenAlex searches did not find Guo et al. 2011 (Nano Lett.), so it was not opened. Shao 2018, which was already cited, quotes about 340 K (p.11) and is now cited next to Pouget for the conventional value.
- The chip's deposition route, date and electrode stack are not in any document available to me; they stay a question for the supervisor.
- A static sensor offset can only be bounded, not excluded, from our data.
- The cross-chapter pointers to G2a and B5 are plain text, not `\ref`, because `check_chapter.sh` counts undefined references as a failure.
- Estimate 2 in the ourlab box (gap at about 44 C, 71 K/mW) was changed on disk by someone else while I worked. I kept it.
