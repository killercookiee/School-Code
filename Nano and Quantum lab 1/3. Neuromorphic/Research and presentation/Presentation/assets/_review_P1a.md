# Review of batch P1a: data figures and photos (17 images)

Reviewer pass of 25 Nov 2026. Every image was looked at at full size, faults were fixed in the source
(`Presentation/build/figures/figs.py`, `photos.py`), the PNG and PDF were rebuilt and looked at again
(one to three rounds per image). `data.py` was not changed: its 43 asserts against the lab report still pass.
Rebuild: `/Users/killercookie/neuro_venv/bin/python make_all.py [name ...]` in `Presentation/build/figures/`.
No file name changed. `ASSETS.json` entries of the batch are rewritten by the build (17 entries, merged by `file`).

Values compared with the raw files, independently of `data.py`:
- `task_2_switch_sweep_r5c5.txt`: set at V_bias = 2.896 V, I = 0.094 mA, jump to 0.231 V, 1.345 mA; reset at
  0.302 V, 0.668 mA; largest current 1.737 mA. The loop figure shows exactly these points.
- `task_3_r5c5_RT.txt`: R crosses 1 kOhm between 60.50 and 60.76 C on heating and between 57.91 and 57.65 C
  on cooling; R(33 C) = 41.8 kOhm, R(55 C) = 19.9 kOhm on heating. As plotted (61 +- 1 and 58 +- 1 C).
- `task4_vo2_r5c5_pulse.txt`: overshoot 14.2 mV, undershoot -3.9 mV, plateau about 8.6 mV.
- supervisor's 5 V shot (`..._11_52_29.txt`): 20.5, 21.7, 22.2, 21.8, then 10.7, 9.0, 7.7, 7.0, 6.3, 5.95 kOhm
  in 10 ns steps. As plotted (22 -> 11 kOhm within one sample after 30 ns).

Changes that apply to several figures:
- All text is now at least 13 pt (source notes, DC-check labels, colour key, inset and rotated labels were 11-12 pt).
- Current axes of the I(V) figures have ticks every 0.5 mA with one decimal (were 0.25 steps with two decimals).
- Colour meaning made uniform: HRS branch Cold and LRS Hot in every I(V) figure, fits and reference curves Green,
  a series with no hot/cold meaning in Ink or grey.
- Upright digits in subscripts and exponents (10^3, V_0, VO_2).

| Image | Verdict |
|---|---|
| iv_loop_r5c5 | fixed |
| iv_loop_r5c5_wide | fixed |
| iv_five_devices | fixed |
| vset_vreset_loops | fixed (small) |
| rt_r5c5 | fixed |
| rt_r5c5_wide | fixed |
| rt_arrhenius | fixed (small) |
| pulse_probe_test | fixed (small) |
| pulse_smd_resistance | fixed (small) |
| pulse_r5c5_no_switch | fixed |
| relax_2p2_set | fixed (small) |
| relax_2p2_recovery | fixed |
| relax_2p2_recovery_wide | fixed |
| loadline_design | fixed (reworked) |
| photo_setup_labeled | fixed |
| photo_chip_labeled | good |
| photo_smd | fixed (labels added) |

## Per image

### iv_loop_r5c5 (half): fixed
- Fault: "high resistance state" ran across the dashed set line. Now two centred lines that sit between the
  two dashed jump lines without touching either.
- Fault: the down arrow of the LRS started on the dashed line; both LRS arrows moved clear of it.
- "load line, R_S = 2.17 kOhm" raised from 11.5 to 13 pt; reset label moved up a little; ticks every 0.5 mA.
- With more time: a second version without the load-line label for a slide that builds the loop step by step.

### iv_loop_r5c5_wide (wide): fixed
- Fault: the formula V_bias = V_drive - I R_S lay on two dashed lines. It is now the third line of the Hot
  label ("against the bias on the device, V_bias = V_drive - I R_S").
- Fault: the drive-voltage label ran out of the axes into the gap between the panels. It now sits in the empty
  corner under the grey curve, with an arrow up to that curve (x axis extended to 4.6 V).
- Fault (right panel): "reset points, V_reset" touched the legend. Both point labels and their leaders are gone;
  the circle (set) and the square (reset) are explained in the legend.
- With more time: one colour per loop is hard to follow where the loops coincide; small multiples would be clearer.

### iv_five_devices (half): fixed
- Fault: the HRS branch of R5C5 was Hot (in the loop figure it is Cold). Now Cold up to the set point, dashed Hot
  jump, Hot dots; labels "high resistance state" (Cold) and "low resistance state" (Hot) as in the loop figure.
- Fault: four stacked 12 pt labels, one in light grey and one in Sky, for four curves that coincide. Now one
  13 pt Slate label with a leader: "R1C1, R1C2, R1C3, R3C2 (83-91 kOhm): no switching up to 4 V"; all four curves
  in greys. The label of R5C5 carries its resistance: "R5C5 (52 kOhm): sets at 2.9 V".
- With more time: nothing.

### vset_vreset_loops (half): fixed (small)
- Fault: the y labels were the bare symbols. Now "Set voltage, V_set (V)" and "Reset voltage, V_reset (V)".
- With more time: nothing.

### rt_r5c5 (half): fixed
- Fault: the leader of "heating: 61 +- 1 C" ran through the cooling points. The label was lowered and its leader
  now passes through the gap of the cooling data (between 0.14 and 0.56 kOhm).
- Fault: "DC check before", "after" (11 pt) and the bulk label (12 pt) below the minimum size. Now 13 pt; the
  "before" label moved to the empty space at the left edge.
- Fault: the 10^3 arrow ended at 43 kOhm while its label says 54 kOhm. It now runs from 54 kOhm (dotted guide
  from the first data point) to 61 Ohm (dotted guide from the metallic plateau).
- With more time: the single-run and "sensor beside the chip" caveats belong in the slide text, not in the figure.

### rt_r5c5_wide (wide): fixed
- Same fixes in the left panel.
- Fault (right panel): the heating line ran through the text "hysteresis 2.7 C". The two dashed lines now stop
  under the double arrow and the text stands free above it; dots mark the two 1 kOhm crossings.
- Fault (right panel): no axis name. Now "R, zoom on the transition" (units are in the tick labels).
- With more time: a faint band on the left panel showing which range the zoom covers.

### rt_arrhenius (half): fixed (small)
- Fault: the fit lines were black and their note was Cold. Fits are model curves, so they are Green now (solid for
  heating, dashed for cooling) and the note "green lines: fits of R ~ exp(E_a / k_B T)" is Green; the cooling
  result stays Cold, the heating result Hot.
- Top axis tick labels 12 -> 13 pt.
- Checked: slope between R(33 C) = 41.8 kOhm and R(50 C) = 25.3 kOhm gives 0.25 eV, as the fit.
- Note for the speaker: E_a is a new number, not in the lab report. With R ~ exp(E_g / 2 k_B T) it means a gap
  of about 0.5 eV.
- With more time: nothing.

### pulse_probe_test (half): fixed (small)
- Fault: eta was not defined. Now "throughput of the two needles, eta = V_CH1 / V_CH2 = 0.98 +- 0.01".
- With more time: y ticks every 0.5 V would match the I(V) figures; left as it is because the grid at 0.25 V
  helps to read the two readout levels (0.40 and 0.25 V).

### pulse_smd_resistance (half): fixed (small)
- Fault: footnote 11 pt. Now 13 pt and shorter: "+-: half the 16-84 % spread; 6 grey points off scale".
- Fault: a grid line ran through the second line of the 80 mV label; the label was moved up between two grid lines.
- The 80 mV series is Ink now (it was Cold, which is reserved for cooling / insulating / reset).
- With more time: a marginal histogram of the two point clouds at the right edge.

### pulse_r5c5_no_switch (half): fixed
- Fault: the overshoot after the rising edge (14.2 mV) and the undershoot after the falling edge (-3.9 mV) were
  cut off by the frame. The y range is now -4.7 to 15.6 mV, both spikes are whole, and a label says
  "spikes after the edges: not used for R" (as in the report, which leaves them out of the evaluation).
- Fault: inset type 11-12 pt. The inset is larger, all its type is 13 pt, and the three values no longer crowd
  each other (51 +- 2 above, 51.0 +- 0.4 below, 67 +- 1 beside its point).
- With more time: the spikes are most likely the stray capacitance across the device; the figure does not say
  so because it was not measured. A question on them is likely.

### relax_2p2_set (half): fixed (small)
- Source note 11 -> 13 pt; the "5 V entered ... set" label moved so that the grid line at 10 kOhm falls between
  two of its lines and none of them sits on a grid line.
- With more time: nothing.

### relax_2p2_recovery (half): fixed
- Fault: the leader of "t50 = 0.12 us" crossed four curves. The label now stands in the empty upper left and its
  leader reaches the dot from the left.
- Fault: t50 was not defined. The line "half-way back (in log R) after" stands above the first t50 label.
- Colour key 12 -> 13 pt with its heading "readout level:" on top (it was an 11 pt caption underneath, next to
  the source note); "pulse" and the source note 13 pt.
- With more time: the 1.2 V and 1.5 V key entries have the lowest contrast of the ramp; a direct label at the end
  of each curve is impossible because the six curves end on top of each other.

### relax_2p2_recovery_wide (wide): fixed
- Same fixes in the left panel.
- Fault (right panel): the label "t50" lay on the black line; it now stands under the line beside the 1.85 V point.
- Fault (right panel): definition 11 pt and mean-value note 12 pt. Both 13 pt, each on two lines; the mean value
  ("8 shots <= 0.95 V: t50 = 0.12 +- 0.03 us") sits between two grid lines to the right of its band.
- With more time: nothing.

### loadline_design (half): fixed (reworked, content changed)
- Faults: four rotated labels of which one was crossed by the set arrow and one was squeezed between two lines;
  the cycle arrow on the HRS branch hid under a dot; notes at 11 and 12.5 pt; italic 0 in V_0.
- Now three load lines instead of four: 2.17 kOhm (the resistor of our own measurement: stable LRS point, which is
  what the measured loop shows), 10 kOhm (no stable point, oscillates) and 22 kOhm (stable HRS point). **The
  4.7 kOhm line was removed**; its window (3.22-3.45 V, so 4 V gives a stable LRS point) stays in `numbers`.
- Short labels on the lines ("2.17 kOhm", "10 kOhm", "22 kOhm") where the lines are far apart, and a five-line key
  at the top right: "oscillation needs R_S > 4.3 kOhm; at V_0 = 4 V:" and what each line does, each in its colour.
- The branches are named "LRS" (Hot) and "HRS" (Cold); the cycle arrows no longer cross a label.
- The script asserts that 2.17 kOhm has an LRS point, 22 kOhm an HRS point and 10 kOhm none.
- New in `numbers` (not drawn, not in the report): at V_0 = 4 V there is no stable point for
  5.5 kOhm < R_S < 13 kOhm.
- With more time: the set arrow is a schematic diagonal. With the capacitor parallel to the device the voltage
  cannot jump, so the real path goes straight up (off this scale) and comes back down the LRS branch; a
  simulated limit cycle would replace the schematic arrows. The abbreviations LRS and HRS must be said or
  written out on the slide.

### photo_setup_labeled (half): fixed
- Fault: the box "waveform generator" hung out over the right edge of the photo. It is inside now.
- Fault: the chip and the needles, the centre of the experiment, had no label. New label "needle probes on the
  chip" with a leader to the sample holder; "microscope and probe station" became "microscope".
- With more time: the image is 4.1 in wide at 300 dpi; at half size it is enlarged about 1.5 times, which the
  photo stands. A tighter crop would lose the generator.

### photo_chip_labeled (half): good
- Nothing changed. Four labels at 13 pt with leaders, R5C5 in Hot, the array outlined in Amber.
- With more time: the crop leaves a straight edge on the left and a round one on the right; the photo itself is
  dusty and soft, which cannot be repaired.

### photo_smd (half): fixed (labels added)
- Fault: no label at all. Two labels in the style of the other photos: "both needle probes on one end cap"
  (leaders to both tips) and "SMD resistor, marking 4701 (4.70 kOhm nominal)". Still 1488 px wide, PNG only.
- With more time: nothing.
