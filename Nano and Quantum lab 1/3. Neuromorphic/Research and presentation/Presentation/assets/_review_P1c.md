# Review of batch P1c: the seven concept graphics

Reviewed on 25 November 2026 against `_workstation/SLIDE_STYLE.md` and `_workstation/LAB_CONTEXT.md`.
Every PNG was looked at whole and again in tiles at native resolution (240 px per inch of slide), before
and after the changes. Sources: `Presentation/build/schematics/concepts/` (`kit.py`, `c1_...py` to
`c7_...py`, `build_all.py`). Rebuild everything with

    /Users/killercookie/neuro_venv/bin/python build_all.py --no-json

File names and the ASSETS.json entries did not change (the seven entries were compared with
`build_all.ENTRIES` and are identical), so ASSETS.json was not rewritten. The contact sheet
`_contact_concepts.png` was rebuilt.

## Changes that touch more than one image (in `kit.py`)

- **Smallest type is now 13 pt.** `FS_S` was 40 px (12 pt on the slide); it is now 44 px. This raised
  "leak" (neuron_analogy), the V_set / V_reset labels of the sawtooth and "half a period"
  (oscillator_to_computer) and the "this lab" pills (three_families). After the change no text in the batch
  is below 44 px; only subscripts are smaller (31.7 px, 0.72 of the text, the same ratio as in the circuit
  schematics of the other batch).
- **One VO2 symbol in the whole deck.** `vo2_v()` drew the device as a Cold box with a Hot triangle
  (diagonal split), while `circuit_dc`, `circuit_oscillator` and `circuit_pulsed` (other batch,
  `build/schematics/svgkit.py`, `device()`) draw it as a box with a Cold upper half and a Hot lower half.
  Each kit's comment claimed to copy the other. `vo2_v()` now draws the half / half box of svgkit. If the
  other batch ever changes its symbol, change `vo2_v()` with it (one function, used once, in card 2 of
  oscillator_to_computer).

## Per image

| Image | Verdict | What changed | What I would still improve |
|---|---|---|---|
| `von_neumann_vs_neuromorphic.png` | good | nothing | The thinnest synapse lines (4 px Amber on white) are weak on purpose (small weight); on a washed-out projector raise the smallest width in `wts` from 4 to 6. |
| `synapse_vs_neuron_iv.png` | fixed | The "states in between" lines and their legend swatch were drawn in Line (CBD2DC), close to invisible on white from the back of a room; now a mid tint of Slate (9BA2AC) and a little longer. | In the right panel the labels "reset" and "HRS" stand on either side of the reset arrow, both in Cold; they are readable but close. The leader of "same loop for the opposite polarity" crosses the current axis. The axes carry no units because it is a sketch: say so aloud. |
| `crossbar_product.png` | good | nothing | Index convention checked against the manual (top electrode i, bottom electrode j, G_ji, I_j = sum_i G_ji V_i): correct. The bus lines are 6 px, wires in the other graphics 4 px (deliberate, they are the electrodes). The figure does not say that the bottom lines sit at (virtual) ground: worth one spoken sentence. |
| `neuron_analogy.png` | fixed | Numbers on the traces were 37 px digits (11 pt): now 44 px in slightly larger badges (r = 26 px), and the badges were re-placed so that none touches a curve, a dashed line or an axis (badge 1 of the membrane trace was 3 px from the time axis; badge 2 of the voltage trace was 4 px from the discharge line, now 8 px clear on all sides). "leak" is 13 pt. The spike of column 2 now starts at the cell body and the spike of column 3 is clearly further along the axon, as the captions say. 2.79 V and 0.29 V agree with LAB_CONTEXT.md. Circuit checked: C parallel to the VO2, both to ground; the discharge loop in column 2 runs from the top plate through the VO2 back to the bottom plate. | It is the densest image of the batch. On the slide it gains from being built up in three steps (column by column); the script could export three cropped versions. The time traces have an arrowhead on the time axis only, the I-V sketches on both axes. |
| `vo2_transition.png` | good | nothing | 68 C is the textbook value of the manual; our own 60.7 C (heating) belongs to `rt_r5c5.png`, so the slide text should say that this is the textbook picture. "heating" and "metal" are both Hot and stand one above the other (58 px apart, no contact). Left margin of the subtitle is 38 px: do not crop the PNG. |
| `oscillator_to_computer.png` | fixed | VO2 symbol of card 2 is now the half / half box of the other circuit schematics; V_set, V_reset and "half a period" are 13 pt (they still fit their cards). Checked: the LRS branch points at the origin, the two traces of card 3 are exactly half a period apart, the 7-node graph of card 4 is properly coloured with three phases. | The axis of card 3 says "Voltage" without a symbol (it is the V_bias of each oscillator). Cards 1 and 2 repeat `synapse_vs_neuron_iv` and `circuit_oscillator` in small, which is the point of an outlook slide but means the slide should not follow those two directly. |
| `three_families.png` | fixed | "this lab" pills: text 13 pt, pill enlarged to 216 x 64 px to keep its padding. | The icons have unlabelled axes (they are icons, not plots). Nothing else. |
| `_contact_concepts.png` | rebuilt | follows the seven images | |

## Consistency across the batch after the changes

- Type: 44 px labels, 46 px captions, 50 to 54 px headings (68 px for the one formula); Inter everywhere;
  symbols italic, units and subscripts upright.
- Strokes: 4 px outlines and wires, 7 px curves, 3 px dashed reference lines, filled triangular arrow
  heads everywhere.
- Colour meaning: Hot = set / LRS / metallic / heating / firing, Cold = reset / HRS / insulating /
  cooling; Amber = stored weight or first oscillator phase, Sky = computing element or second phase,
  Purple = third phase. Green is not used in this batch (no reference or model curve).
- No numbers except V_set = 2.79 V and V_reset = 0.29 V in `neuron_analogy.png` (tick labels of a
  sketched waveform, values of device R5C5).
