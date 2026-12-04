# Review of batch P1b: the seven measurement schematics

Reviewed 25 Nov 2026 against `_workstation/SLIDE_STYLE.md` and `_workstation/LAB_CONTEXT.md`. Every image
was read at full size, then at 40 % (a 13.33 in slide on a 1280 px projector), then again after each fix.

Result: 4 good as delivered, 3 fixed (`circuit_pulsed`, `pulse_sequence`, `circuit_dc`), none still weak.
The four untouched figures rebuild byte-identical from the script.

## What was checked against the sources
- **Lab manual** (`Neuromorphic_Speclab_updated.pdf`): Fig. I.3.1b (SEM image and layer stack), Fig. I.3.3c
  (oscillator), Fig. II.6.1 (pads and probes), Fig. III.1.2 (DC circuit), Fig. III.4.1 and Eqs. III.4.1-2
  (pulsed set-up), and the text of Task 4 on the 50 Ω shunts and the shield wire.
- **Report** (`Lab Report/main.tex`): Eq. 1 (V_bias, I), Eq. 4 (R(t) with η), R_S = 2.170 ± 0.005 kΩ,
  η = 0.98 ± 0.01, Appendix A (pulse settings), Appendix C (oscillator period).
- **Raw data**: header and waveform table of `task_4_measurement/task4_vo2_r5c5_pulse.txt` give
  0.4 V × 4 samples, 4.5 V × 10 samples, 0.25 V × 60 samples at 30 MSa/s, i.e. 133 ns, 333 ns and 2.0 µs.
  These are the values drawn in `pulse_sequence`.
- **Formulas**, derived again: a series R between two Z0 lines has reflection coefficient R/(2Z0 + R) and
  transmits 2Z0/(2Z0 + R); the device sees V_in · 2R/(R + 2Z0), about 2 V_in for R ≫ 100 Ω; charging from
  V_reset to V_set towards V_0 through R_S takes R_S C ln((V_0 − V_reset)/(V_0 − V_set)).

## Per image

### device_nanogap (half) — good, unchanged
- Electrode shapes, 500 nm scale bar and layer order (Pt 60 nm / Ti 5 nm / VO2 50 nm / SiO2) agree with
  manual Fig. I.3.1b. The cross-section is to scale for the three layers and the 30 nm gap.
- Colours follow the table: Hot for the heated, metallic volume; Sky for the insulating film.
- With more time: the gap in the top view is 16 px (about what the SEM image shows), so at the back of a room the
  tip seems to touch the flat electrode; the cross-section and the label carry the point. A small zoom
  circle on the gap would remove the doubt. The note says "heated by the current"; the manual adds that
  non-linear conduction may also play a role, which is worth one spoken sentence.

### device_array (third) — good, unchanged
- 5 × 5, rows R1-R5 downwards, columns C1-C5 to the right, R5C5 bottom right: the same orientation as
  `photo_chip_labeled.png`. Pad pairs are stacked vertically as in the photo and in manual Fig. II.6.1b.
- With more time: the white fill inside the R5C5 marker could be read as "no film there"; an outline
  alone on the Sky background would be more literal but weaker as a highlight.

### circuit_dc (half) — fixed (one label)
- Circuit is right: AO0 and AI0+ at the top of the device, AI1+ between device and R_S, R_S to ground,
  AI0−, AI1− and GND joined (manual Fig. III.1.2). Both formulas agree with report Eq. 1.
- **Changed:** "AO0 ≤ 2 mA" compared the name of a voltage output with a current. It now reads
  "I ≤ 2 mA", using the current that is drawn on the AO0 wire.
- With more time: "AI0−, AI1−" under GND sits 20 px above the edge of the myDAQ block; the block could
  be 20 px taller.

### circuit_pulsed (wide) — fixed
- Circuit is right: 50 Ω source resistance in both generator outputs, 50 Ω shunt to ground on a T-piece
  at each oscilloscope input, CH2 direct as the reference, shields of the two probe cables joined by a
  wire. Formulas, Z0 and η agree with the manual and the report.
- **Changed:**
  - The V_trans arrow ended 16 px before the "50 Ω" of the CH1 shunt, so it read as "V_trans → 50 Ω".
    The oscilloscope block is 32 px narrower, the shunts moved right and the pulse group was tightened;
    the gap is now 56 px.
  - The oscilloscope inputs now say what they read: "CH1: V_trans" and "CH2: V_in" (Green, as the
    reference).
  - The ground of the CH2 shunt stopped 20 px above the formula card. The CH2 row moved up by 30 px; the
    gap is now 50 px and the rows sit symmetrically in the blocks.
  - The V_in arrow ended 24 px before the shield wire; the group moved 30 px left (gap now 74 px).
  - "Waveform generator" had 21 px to the block edges; the block is 20 px wider.
- With more time: the generator shows no source symbol and no ground of its own (the return path is the
  shields). A small pulse source to ground inside the block would close the loop for a strict reader.

### pulse_sequence (half) — fixed
- Values agree with the raw file (see above). The resistance trace is labelled a sketch and follows
  what the supervisor's data show: a slow fall, an abrupt set, and a recovery that starts slowly and
  ends fast.
- **Changed:**
  - The drive amplitudes were not to scale (0.4 V drawn at a fifth of 4.5 V) and nothing said so. They
    are now linear, 80 px per volt, so the readout levels are visibly 1/11 and 1/18 of the programming
    pulse. Only the time axis is "not to scale", as its label says.
  - "0.4 V, 133 ns" ended 9 px before the rising edge of the programming pulse. The pre-pulse is wider;
    the gap is now 26 px on both sides.
  - "set time" ended 13 px before the dashed guide and ran into the t50 arrow. The set transition and the
    end of the programming pulse moved; the label now ends 23 px before the guide and sits above the
    level of the arrow.
- With more time: "t50" and "relaxation time" are linked only by standing next to each other; a single
  label "relaxation time t50" under the arrow would be tighter but needs a wider after-pulse.

### circuit_oscillator (half) — good, unchanged
- Circuit agrees with manual Fig. I.3.3c: V_0, R_S, node V_bias, C parallel to the device, ground on the
  lower rail. Charging in Cold, discharge in Hot, V_set and V_reset lines in the same colours.
- With more time: the waveform panel is 1.5 in wide on the slide; it could take 100 px from the gap
  beside the circuit. The device label is "VO2" here and "VO2 device" in the other two circuits, because
  the longer form would touch the V_reset label.

### transmission_idea (third) — good, unchanged
- Both amplitude formulas are right; the pulse heights are drawn for R = 3 Z0 (0.4 transmitted,
  0.6 reflected, same sign as the incoming pulse).
- With more time: "V_refl" stands under its arrow, while "V_in" and "V_trans" stand over their pulses;
  moving it under the reflected pulse would make the three labels alike.

## Consistency across the batch
- Type 44-48 px (13.2-14.4 pt at 240 px per inch), formulas 48-52 px; subscripts are 72 % of that.
- Wires and outlines 4 px, axes and leaders 3 px, curves 7 px, pulses 5-6 px.
- One device symbol everywhere (IEC box, half Cold, half Hot), the same as `concepts/kit.py`.
- One resistor symbol (IEC box); coaxial lines and Z0 lines as Mist capsules.
- Not unified: pulse strokes are 5 px in `circuit_pulsed` and 6 px in `transmission_idea`; resistor
  boxes vary between 130 × 66 and 176 × 76 px. Neither shows at slide size.

## Files touched
- `build/schematics/make_schematics.py`: `circuit_dc`, `circuit_pulsed`, `pulse_sequence`.
- `build/schematics/register_assets.py`: the three entries updated; our entries are now replaced in
  place, so the order of `ASSETS.json` is kept.
- `assets/circuit_dc.{svg,png}`, `assets/circuit_pulsed.{svg,png}`, `assets/pulse_sequence.{svg,png}`,
  `assets/_contact_schematics.png`, `assets/ASSETS.json` (32 entries, 7 of this batch, no file renamed).
