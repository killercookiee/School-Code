# Style of the talk: one look for every figure, schematic and slide

Talk: 20 minutes plus 10 minutes of questions, on the lab exercise "Neuromorphic electronics: VO2
memristors". Slides are 16:9, 13.333 in x 7.5 in. Final home: Google Slides (built as .pptx first).
Read `LAB_CONTEXT.md` for the measurement and its numbers.

## What the examiners' guideline asks (it is graded)
- Figures and schematics instead of text; no half-empty slides; sources noted on the slide for every
  borrowed image; slide numbers.
- **No screenshots of programs**: only plots made from the data.
- **Define quantities on the slide**: every symbol on an axis is written out once (e.g. "bias voltage on
  the device, V_bias").
- Errors and digits: a value is quoted with its uncertainty and no more digits than it supports
  (2.79 +- 0.09 V, never 2.7853 V). No relative differences of Celsius temperatures.
- Stay positive: a failed attempt is shown as what was learned from it.

## Colours (colour-blind safe; hex without #)
| Role | Hex | Use |
|---|---|---|
| Ink | 13233A | titles, axis lines, main text, dark slide background |
| Slate | 4A5568 | secondary text, tick labels, captions |
| Line | CBD2DC | grid lines, hairlines, card outlines |
| Mist | F3F5F8 | card and panel background |
| Paper | FFFFFF | slide and figure background |
| Hot | D55E00 | heating, set transition, low resistance / metallic state, the accent of the deck |
| Cold | 0072B2 | cooling, reset transition, high resistance / insulating state |
| Green | 009E73 | reference, model or expected curve |
| Amber | E69F00 | highlight, a third data series |
| Sky | 56B4E9 | a fourth series, light fills |
| Purple | CC79A7 | a fifth series |
Meaning is constant across the whole talk: **Hot = set / metallic / heating, Cold = reset / insulating /
cooling, Green = reference or model.** Never use red and green as the only difference between two curves.

## Type
Font: **Inter** everywhere (installed on this machine; in matplotlib: `plt.rcParams['font.family'] = 'Inter'`;
in SVG: `font-family="Inter, Arial, sans-serif"`). Mathematical symbols italic (V, I, R, T), units upright,
subscripts as real subscripts (V_set written as V with subscript "set").

## Figures made from data (matplotlib)
- Make each figure at the size it will have on the slide, so the type sizes below are real:
  `half` = 6.2 x 4.6 in (figure beside text or beside another figure), `wide` = 11.8 x 4.9 in (alone under
  the title), `third` = 4.0 x 3.6 in. Give every figure in `half`; add `wide` when it has two or more panels.
- Axis labels 15 pt, tick labels 13 pt, legend and annotations 13 pt, panel letters none. Line width 2.2,
  markers 5-6 pt, axis lines 1.2 in Ink, light grid in Line only when it helps reading values.
- White background, no title inside the plot (the slide title says it), no box around the legend, direct
  labels on curves instead of a legend when there are three curves or fewer.
- Axis label = quantity name, symbol and unit: "Bias voltage on the device, V_bias (V)".
- Mark what the talk points at: arrows for the sweep direction, a labelled dot at the set and reset
  points, a dashed line with its value for a threshold. One message per figure.
- Uncertainty shown wherever the data give one (band, bar, or mean +- s.d. marker).
- Save `Presentation/assets/<name>.png` (300 dpi) and `<name>.pdf`; tight bounding box with 0.05 in padding.
- Keep the script (one file per figure or one module with functions) in `Presentation/build/figures/`, reading the
  raw data read-only from `/Users/killercookie/neuro_lab/neuromorph_phi/`. Every number drawn or annotated
  comes from the data, computed in the script.

## Schematics (hand-written SVG, then PNG)
- Flat, clean, technical: 2 px strokes in Ink, fills from the table, rounded corners 4 px, generous spacing,
  labels 22-26 px on a 1600 px wide canvas (they must read at 13 pt on the slide), no gradients, no drop
  shadows, no clip-art. Standard circuit symbols (zigzag or box resistor used consistently: use the IEC box).
- Canvas: `half` = 1488 x 1104 px, `wide` = 2832 x 1176 px (240 px per inch of slide).
- Convert with `/opt/homebrew/bin/rsvg-convert -w <width> -o out.png in.svg` and LOOK at the PNG (Read tool)
  before you call it done: overlapping labels, text running out of boxes and misaligned wires are the usual faults.
- Save `Presentation/assets/<name>.svg` and `<name>.png`.

## Every asset gets an entry in `Presentation/assets/ASSETS.json`
`{"file", "kind": "data|schematic|photo|literature", "size": "half|wide|third", "shows": "<one sentence>",
"quantities": ["V_bias: bias voltage on the device (V)", ...], "numbers": {"V_set": "2.79 +- 0.09 V", ...},
"source": "own data: <files>" | "<bibkey>, Fig. N, licence", "script": "<path>"}`
(read the file, add your entries, write it back; several agents share it, so re-read it just before writing).
