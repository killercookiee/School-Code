# B8 repair (gaps review: thermal-resistance reconciliation)

## What was added
- New subsection "Which thermal resistance does R5C5 have? Reconciling the chapters" (label B8:rth). It sits in the Synthesis section, just before the ourlab box.
  - It defines three meanings of the thermal resistance: (i) the mean heating of the current path, (ii) the hot-spot value needed for a thermal set, (iii) the runaway onset.
  - It cites Kumar 2013 (kumar2013local, added through doi2bib.py; p.5 read) for "averaged temperatures underestimate the switching temperature".
- Table B8:tab:rth lists every R5C5 value in the file, each with its method, its meaning and the chapter it comes from:
  - G2a: 60 +- 6 K/mW, and the one-temperature runaway at 3.15 V
  - B3: about 53 K/mW
  - B5: about 56 K/mW
  - G3a: 83 (78-91) K/mW
  - 135 +- 9 K/mW, recomputed per loop
  - 129 / 143-144 K/mW (B3, B8 and G3a: the same definition with an assumed T0)
  - G2a: 157 K/mW (two-temperature fit)
  - G3a: 184 K/mW (LRS)
- Table B8:tab:rthsize gives the hot-region radius and tau for 60, 83, 135 and 144 K/mW, each at kappa = 3.5, 2 and 1 W/mK.
- New paragraphs:
  - "The gap is the evidence": the ratio is 1.9-2.6, and the reset holding power is a second check.
  - "Size and time for each value"
  - "What the talk should use"
- The script `Research/analysis/B8/b8_rth_reconcile.py` prints every new number. It reads G2a's raw-data results (`analysis/G2a/results/thermometer.json`), not the raw files directly.
- Updated:
  - Takeaway 5
  - The scaling-figure caption
  - ourlab points 1, 3, 4 and 6, and the talk sentence
  - One new Likely question ("60, 83, 135, 144: which is it?")
  - `notes/B8.json` (summary, 5 new key_numbers, source, exam question)
- Cross-chapter mentions are written as plain text ("DC re-analysis, G2a"), not as \ref{ch:..}. check_chapter.sh counts undefined references as errors, and the build now prints CHAPTER OK (15 pages). I looked at the pages with the new tables (pp. 1, 8, 9).

## Key result
- R5C5 has a measured mean thermal resistance of 60 +- 6 K/mW. A purely thermal set needs 135 +- 9 K/mW at the hottest point (the 144 used before is the same quantity with an assumed 22 C ambient; 83 is a uniform-model fit, not a property). The factor of about two between them is the evidence for a hot spot.
- The reset confirms it: it happens at 0.19-0.20 mW, which matches the hot-spot holding power of 0.24 mW and not the mean-value 0.54 mW.
- The heated region is micrometre-scale: hot-core radius 0.3-1.2 um and warm path 0.8-2.7 um. Its time constant is of the order of 0.1-1 us but is not determined; it spans 0.03-7 us over the plausible kappa. Agreement with t50 = 0.12 us (device 2p2) holds only for the hot-spot value at kappa 2-3.5.

## What I could not do
- The scaling figure (b8_scaling.png) was not redrawn, because there is no plotting script for it. Its caption now gives the 60 K/mW radius instead.
- The ourlab estimates still use 144 K/mW (T0 = 22 C). The text states that the measured ambient changes radii by +7 % and tau by +14 %.
- The value of B5 (about 56 K/mW) and the value of B3 (about 53 K/mW) were taken from those chapters as written and not recomputed from raw data. The G2a per-loop values were recomputed from G2a's results file.
- The hot spot remains an inference: nothing was imaged.
