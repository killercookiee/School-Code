# Critic review: requested G2a figures (DC thermal analysis), 25 Nov 2026

Script: `Presentation/build/figures/figs_requested_g2a.py` (critic changes are marked `[critic]`; the maker's
version was backed up before editing). I rebuilt it with `/Users/killercookie/neuro_venv/bin/python figs_requested_g2a.py`.
All 19 build asserts against `Research/analysis/G2a/results/*.json` still pass. ASSETS.json has 39 entries, and the 3 entries for these figures were re-merged.

## Independent number check (my own script, not the maker's functions)
I wrote a separate script that loads the raw files directly. Each cycle is split where V_set returns to 0, the set is
taken at the largest current jump and the reset at the largest drop, and the heating R(T) branch is converted to
temperature by interpolation in 0.5 K bins.

| Quantity | Figure | Own | Checker (G2a_check.md) |
|---|---|---|---|
| R_th (mean of 4 loops) | 60 ± 6 K/mW | 59.4, loops 55.9/59.8/61.0/60.8, s.d. 2.4 | 59.4 ± 2.2, chapter 59.6 ± 2.5 ± 0.4 ± 3.9 |
| T_amb | 25.9 °C | 25.97 °C | 25.96 °C |
| T_eff at set | 44.3 ± 0.8 °C | 44.27 ± 0.80 °C | 44.3 °C |
| P_set | 0.26 ± 0.02 mW | 258 ± 18 µW | 258 ± 18 µW |
| T_IMT heating (R crossing 1 kΩ) | 61 ± 1 °C | between 60.5 and 60.8 °C | 60.7 °C |
| rms of −ln(R/R0) vs P / vs V (P < 0.8 P_set) | 0.9 % / 5.2 % | 0.92 % / 5.22 %, n = 377 | 0.92 / 5.22 % |
| LRS plateau (I > 1.2 mA) | 231 mV, s.d. 1.2 mV | 230.6 mV, s.d. 1.22 mV, n = 223 | 230.6 mV, s.d. 1.2 |
| reset power (first loop, cycles 1 and 3) | 0.201 ± 0.001 mW | 201.4 / 202.1 / 200.5 µW (cycle 2: 239.2) | same |
| reset point | 0.671 ± 0.003 mA, 300 ± 2 mV | 0.668/0.673/0.674 mA, 0.302/0.300/0.297 V | 0.67 mA, 0.30 V |
| holding powers | 0.24 ± 0.02 / 0.54 ± 0.05 mW | 239 / 541 µW | 239 / 540 µW |

Every drawn number agrees. No claim that the checker withdrew appears: the figures do not show Vc > 79 V, alpha = 2.2,
the model-B 2.69 V "prediction" or the 205 µW model-B holding power.

## thermometer_teff_power.png (half): fixed
- The hot-spot label read "about twice the mean rise". The checker fixes only the factor (about 1.9), not the hot spot's
  size or temperature, so the label now reads "needed hot spot: 1.9 × the mean rise (135 ± 9 K/mW, inferred)", with the
  factor computed in the script.
- The dashed hot-spot line used to run past T_IMT to the top of the axes. It now stops at (P_set, T_IMT), so it shows
  that the hot spot reaches T_IMT exactly at the set.
- The green R_th label sat on top of the grey set band. I moved it into the empty space below the green line, to the
  left of the band.
- Colours, axes and the 13–15 pt type meet the style. The message reads in three seconds.

## mechanism_power_vs_voltage.png (wide): fixed
- "linear in the power: Joule heating" became "linear in the power: mostly Joule heating". The checker's second pass changed
  "it is Joule heating" to "it is mostly Joule heating" because a weak field term (Vc around 20 V) is not excluded.
  I changed the ASSETS "shows" text the same way.
- The "fit range" label did not say which side or which limit. It now reads "← fit range, P < 0.8 P_set".
- The grey line in the right panel had no label of its own. I added the direct label "best line through 0".
- The hot dashed curve "heating + a field term with Vc = 9 V (published device)" is kept as the author asked. It agrees with
  the checker: 9 V is inside Posa's corrected 7.9–9.6 V, and the curve lies clearly above the data, which is consistent with
  the checker's fit-free bound Vc > 15 V. One caveat for questions: Vc is geometry dependent (E_c = Vc/99.5 nm in Posa), so
  this curve assumes Posa's geometry.
- Remaining weakness (minor): the colour of that curve is Hot, which the style reserves for heating/set. It can be defended
  because the curve contains the heating term.

## lrs_filament.png (wide): fixed
- The reset label "0.67 mA, 0.30 V" had no uncertainty and its unit (V) differed from the axis (mV). It now reads
  "reset: 0.671 ± 0.003 mA, 300 ± 2 mV" (mean ± s.d. of the 3 regular loops) and stays inside the axes.
- The whole-zone holding-power label had no uncertainty and ran left out of the axes over the y-axis label. It is now
  two lines, "would hold the whole heated zone: 0.54 ± 0.05 mW", inside the panel.
- The plateau is labelled as "s.d. of points 1.2 mV", as the checker asked. The green hot-spot line is 0.24 mW: the
  checker re-anchored it on θ_max = 135 K/mW, 16 % above the measured 201 µW.
- Remaining weakness (minor): the green hot-spot line at 239 µW runs along the lower edge of the set band (240–276 µW).
  That is in the data, and the labels keep the two apart.

## Deck text to keep consistent
- **The hot-spot factor is 1.9.** LAB_CONTEXT says the hot spot must be "2 to 3 times hotter than the average". The checker
  supports only a factor of about 1.9 (135 vs 60 K/mW), so the slides should say "about twice (1.9×)", not "2 to 3".
- Say "mostly Joule heating; a field term is not needed (Vc > 15 V)", not "it is Joule heating" and not "Vc > 79 V".
- Slide 13 numbers stand unchanged: R_th = 60 ± 6 K/mW, T_eff = 44.3 ± 0.8 °C, 16 ± 1 K below T_IMT = 61 ± 1 °C, P_set = 0.26 ± 0.02 mW.
- For the LRS: plateau 231 mV (point s.d. 1.2 mV, not a ±1 mV error); reset 0.201 mW, about 16 % (within about 20 %) below the
  hot-spot holding power of 0.24 ± 0.02 mW. The 205 µW of model B is model dependent and should not be quoted as a measured agreement.
