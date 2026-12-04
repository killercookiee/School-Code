# B4 repair (gaps review: our pulse outcomes on the delay law)

## What was added
- **New subsection "Our three pulse outcomes on the delay law"** (label B4:law, in the Synthesis section) with a new figure (B4:fig:law, `figures/B4/B4_delay_law.png`). The figure comes from our own script `Research/analysis/B4/b4_delay_law.py`, which writes `results_b4.json`.
  - The script recomputes the powers from the raw oscilloscope files using the G2b helpers and the G2b parasitic kernel: 2p2 at 1.19, 2.32 and 3.81 +- 0.10 mW (15 shots, t_inc 78 +- 3 ns). For R5C5, P = 9.05 V x 0.165 mA = 1.49 mW.
  - The error band on R5C5 comes from G1's delivered-voltage analysis (`analysis/G1/G1_pulse_voltage.json`): 5.11 to 10.45 V, i.e. 0.84 to 1.72 mW. The HiZ alternative (4.52 V, 0.75 mW) is plotted and marked as excluded: the headers say awg_load_ohm=50, and CH2/entered = 1.003-1.017 over 26 shots.
  - Panel (a) plots t_d against P/P_th with P_th = the DC set power of R5C5 (0.274 mW), the tau = 0.1-1 us band, our three outcomes (plus the 2p2 shot at 6 V) and the two literature points.
    - Sood 2021: Eq. S16 with the paper's numbers, tau = 36 us, P/P_th = 2.4, 20 us.
    - Schmid 2024: 550 mV and 30 kOhm, 2 V and 1 fJ, 15-30 ps, giving P/P_th about 3-26. This placement is crude and is labelled as our estimate.
  - Panel (b) shows which (P_th, tau) pairs fit all outcomes.
- **New paragraph "Which memory regime our data can test"** (after the open debates). It includes a new check: t_inc of the 15 set shots against the rest time between shots (11-103 s, taken from the file time stamps). The correlation is r = -0.01.
- **Updated:**
  - Takeaway 6 (rewritten).
  - The table row for 2p2 (78 ns, 10.1 V, 3.8 mW).
  - The caption of the old model figure.
  - The ourlab box: the 2p2 numbers now come from G2b (26.9 kOhm, 78/35 ns, 2.32/3.81 mW, tau 37-83 ns instead of 29 ns); the readout-power numbers; the R5C5 bullets; the talk sentence.
  - The R5C5 question, plus one new question on the delay law.
  - `notes/B4.json` (summary, 7 new key_numbers and 2 corrected ones, the new figure) and `figures/B4/CREDITS.json`.
- **Removed claims that G2b/G1 contradict:**
  - "R5C5 did not heat at all": G2b finds -12 +- 3 %.
  - "less than 9 V probably reached the gap": G1 gives 9.05 V.
  - The report's 22 kOhm / 2.9 / 4.5 mW for 2p2.
- check_chapter.sh B4: CHAPTER OK (14 pages). I looked at pages 8-10.

## Key result
With its own DC threshold (0.27 mW), the lumped law t_d = tau ln[P/(P-P_th)] cannot explain R5C5. For tau = 0.1-1 us it predicts a set 20-200 ns into the 1.49 mW, 333 ns pulse, and no set happened; the law would need tau > 1.65 us, while 2p2 fits only on the knife edge tau = 1.05 us. All pulse outcomes fit one fast heat path with a pulsed threshold of about 1.2-3.8 mW (tau <= 0.21 us, or <= 39 ns with the flat-top delay), and R5C5 sat below it. That pulsed threshold is 4-14 times the DC set power, so DC and pulses need two heat paths (G2b: slow path > 5 us).

## What I could not do
- 2p2 has no DC threshold of its own, so the DC-threshold analysis borrows R5C5's 0.274 mW. Different devices may have different tau and P_th.
- The Schmid point is an order-of-magnitude placement. Their t_inc is partly the 20 ps rise time, and their DC P_th uses R_HRS rather than the resistance at the set point.
- The Sood point is their analytic estimate, not a measured incubation time. Their measured t_inc is shown only in figures, which I did not digitise.
- The memory debate (del Valle/Samizadeh Nikoo against Gildor) cannot be decided from our data, because no shot had a second set pulse at a variable delay. The rest-time check covers only 11-103 s.
- The old figure B4_lumped_delay.png (report's 1.6 mW) was left in place with a corrected caption. It is not redrawn.
