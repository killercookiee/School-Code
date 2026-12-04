Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# B3 repair (25 Nov 2026)

## What I added
- New subsection `\subsection{Our data against the combined model}` (label B3:ourdata) in the Synthesis section, after the comparison table. It covers:
  - the power-vs-voltage scaling test (rms of 0.9 / 2.1 / 5.2 / 7.4 % for P / V^2 / V / sqrt V);
  - the fit-free bound with the arithmetic shown: 1 - e^(-1/9) = 10.5 %, 1 - e^(-0.7/9) = 7.5 %, measured 3.2 +- 0.6 %, Vc > 0.7 V / 0.045 = 15.6 V;
  - the offset-free bounds (>11 / 29 / 42 V) and the 19 V hint at 2.4 sigma;
  - an explicit note that the old Vc > 79 V was withdrawn by the G2a check;
  - the three limits: one device at one stage temperature, a different bias window, and a field term in the last 0.1 V not excluded;
  - the hot-spot requirement (135 K/mW, 1.9x the mean, not imaged);
  - the points where our device and the paper agree: R_set/R0 about 0.6 in both, and Posa's FEM builds in a hot spot;
  - the stack difference (Au/Ti in the paper, Pt/Ti on our chip with an undocumented stack), with Posa's own remark that the non-linearity depends on preparation.
- New table B3:tab:field compares Posa 2023 and R5C5 side by side. The d_eff estimate is shown as 15 V / 90 MV/m = 170 nm and 29 V / 90 MV/m = 320 nm.
- A respectful talk formulation ("How to say it in front of the authors").
- Corrected the alpha remark in Posa's source block. The swap (alpha = 2 for Poole-Frenkel, alpha = 0.5 for phonon-assisted tunnelling) is in one sentence of Methods 4.2 (p. 8) only. The Fig. 6 caption names no mechanism besides Zener and Ohmic. Quote the main-text convention (p. 5): Poole-Frenkel 0.5, Zener 1, phonon 2. Also added from Methods 4.2: alpha is about 0 below 100 mV and becomes 1 at higher bias, plus the "sensitive to preparation" quote.
- Corrected Synthesis open point (i). The Fig. 3b reading gives Ec of 0.79-0.96 MV/cm at 30-50 C and 0.57 MV/cm at 62 C, reaching about 0.27 MV/cm only at 66 C (the text said 0.3 MV/cm at 62 C). I checked this on the rendered page.
- Other updates:
  - a new takeaway bullet (7th);
  - the "What is agreed" sentence now limits the field claim to the group's devices;
  - ourlab point 3 now gives the field bound and reconciles the 1.3e5 K/W of this chapter with G2a's 60 K/mW mean and 135 K/mW hot spot;
  - the one-sentence talk line is rewritten, because it said the field helps "as the group's own simulations show";
  - Q1 is softened;
  - a new Q&A: "Posa found a Zener-like term; do you see it, do you disagree?";
  - B3.json has a new summary, 8 new key numbers (the old Ec entry is replaced), a doubt and an exam question.
- No new bibliography entries: every new citation is posa2023interplay, which is already made by doi2bib. Our numbers are cited to chapter G2a and its check. Added from Methods 4.2: Posa's curves leave the alpha = 1 line above about 400 mV because of Joule heating, which is the window where our scaling test lives.

## Key result
On R5C5 the HRS non-linearity follows the dissipated power, and any Zener-like term is at least two to three times weaker than in the group's 2023 devices (Vc > 15 V fit-free against 7.9-9.6 V). This is one device at one stage temperature in a higher bias window, so it does not test, and does not contradict, Posa's main argument: the P_set(T0) line reaching zero near 80 C.

## What I could not do
- I could not test P_set(T0) myself: there is no stage-temperature sweep in our data. The hot spot was not imaged.
- P_set of about 65 uW (B3) and 67 uW (G2a check) are both plot readings. I kept 65.

## Build
check_chapter.sh B3 prints CHAPTER OK (15 pages). The cross-chapter references to G2a are written as the plain text "Chapter G2a", the repo's existing convention, so they do not break the single-chapter build. One pre-existing overfull box of 4.7 pt remains in the old comparison table. I looked at the rendered pages 1, 8, 9, 10 and 12.
