# How the deck is built

`deck_spec.js` holds the content (one object per slide). `build_deck.js` holds the look (theme, layouts,
slide patterns). `./build.sh` builds `../Neuromorphic_VO2_talk.pptx`, validates it, and renders it with
LibreOffice into `render/slide-NN.png` and `render/sheet-N.png` (contact sheets, 9 slides each).
To change a slide: edit its object in `deck_spec.js`, run `./build.sh`, look at `render/slide-NN.png`.
(Another spec file: `./build.sh other_spec.js`; another output: `DECK_OUT=/abs/path.pptx ./build.sh`.)

Slide size 13.333 x 7.5 in. Title area: top, up to two lines at 28 pt (keep titles under about 75
characters; a title states the message of the slide as a short sentence without a final period).
Content area: y = 1.5 to 6.45 in (to 5.6 in when the slide has a `takeaway` card). Source line at the
bottom (10 pt), then the footer with the section tracker and the slide number (made by the layout).

## The spec file
```js
module.exports = {
  meta: { title: "...", author: "...", subject: "..." },
  sections: ["Motivation", "Background", "Methods", "Results", "Outlook"],   // the footer tracker
  slides: [ { kind: "...", section: "Results", title: "...", ...fields, source: "...", notes: "..." }, ... ],
};
```
Every slide: `kind`, `section` (one of `sections`, or "Backup"), `title`, optional `source` (the credit /
reference line: needed for every borrowed figure and every outside number), optional `notes` (speaker
notes organised in labelled points, NOT a script to read out; changed on 26 Nov 2026).
Main-slide notes: line 1 is the time budget `[m:ss]`; then one point per line, `Label: text`, 3 to 7 lines, labels in
this order and only those the slide needs: Message (the one claim) | Set-up | Picture | Axes | Labels (what every
curve, colour, marker and annotation in the figure means) | Graph (how to read it) | Numbers (digits with units and
uncertainty) | Result | Meaning | Caveat | Whose data | Next (one short bridge to the next slide). Each point is one to
three short sentences or telegraphic phrases to glance at and say in one's own words. No markup, no backtick, no
"${". `[pause] ` starts the first point of a slide that opens a new part of the talk. `[cut N: ...]` is no longer used.
Speaking rate: 120 words per minute; the words of a note (labels included, `[pause]` not) divided by 120 must not
exceed its budget; `make_script.py` prints "every note fits its budget" or the slides that are over, and prints each
label in bold in ../Speaker_script.pdf.
A backup note: `[backup]`, then a line "Answers the question(s): ...", then a line "Short answer: ..." (about 50
words, to say first), then the material for the follow-up. At most 12 backup slides.
Images: a file name inside `../assets/` (or an absolute path). The image keeps its aspect ratio and is
fitted into the box of the pattern; a missing file shows as a dashed placeholder and is listed at build.

## Text markup (in every text field)
`**bold**`, `*italic*`, `V_{set}` (subscript, written 25 % below the baseline), `10^{14}` (superscript), `{hot:text}` `{cold:text}`
`{green:text}` `{amber:text}` `{slate:text}` (colour, bold). Symbols are typed directly: µ Ω ° ± × ≈ ≤ ≥ → η τ Δ.
Use the real minus sign − in numbers and formulas. Colour meaning is fixed in the whole talk: hot = set /
metallic / heating, cold = reset / insulating / cooling, green = reference or model.

## Slide kinds
| kind | fields | use |
|---|---|---|
| `title` | `title`, `subtitle`, `lines: [..]` (name, course, affiliation, date), `linesSize` (pt, default 16), `linesY` (in, default 5.25), `fig` or `figs: [..]` (stacked on a white panel), `figCredit` | first slide (dark left half, picture or pictures on a white panel on the right) |
| `contents` | `items: [{head, text}]`, `active` (index highlighted, or -1), `fig`, `figX` (in, default 7.6: where the picture box starts; smaller = a larger picture) | contents; reuse with another `active` as a section divider |
| `figure_text` | `fig`, `figFallback`, `side: "right"|"left"` (where the figure is; default right), `figW` (in, default 7.0), `points: [string | {head, text}]`, `cards: [{value, label, color}]` (above the points), `cardH` (in, default 1.0), `textFig: {file, h, caption}` (a second, smaller picture at the top of the text column), `fontSize`, `gap`, `figCaption`, `takeaway` | one figure with two to four points beside it |
| `wide_figure` | `fig`, `figFallback`, `cards: [{value, label, color}]` (column on the right, optional), `cardW`, `cardH` (in, at most; default 1.25), `figCaption`, `takeaway` | one wide figure (a schematic, a two-panel plot) |
| `two_figures` | `figs: [{file, fallback, head, caption}, {..}]`, `split` (width share of the first, default 0.5), `capH` (in, height kept for the captions: 0.62 (default) for two lines, 0.78 for three), `takeaway` | two figures side by side |
| `stats` | `cards: [{value, label, color}]` (3 or 4 big numbers), then `fig` and/or `points`, `figW`, `takeaway` | numbers that carry the message, with a picture underneath |
| `rows` | `items: [{head, text, color}]` (3 to 4 rows), `fig`, `figW`, `headW`, `takeaway` | a short structured list with a picture |
| `table` | `rows: [[..header..], [..], ..]`, `colW: [shares]`, `fig`, `figW`, `note` (`noteY`, `noteSize`, default 12 pt), `fontSize`, `takeaway` | a small comparison table (at most 6 rows, 4 columns) |
| `summary` | `items: [{fig, fallback, head, text}]` (3 or 4 tiles with a thumbnail), `takeaway` | summary / conclusions |
| `closing` | `leftHead`, `left: [..]`, `rightHead`, `right: [..]` (references), `leftSize` (pt, default 16), `leftGap`, `refSize` (pt, default 12), `refGap` | acknowledgements and references (dark) |

Font sizes are set by the patterns (body 16 to 18 pt, captions 12 pt, sources 10 pt); `fontSize` on a slide
overrides the body size where a pattern accepts it. If text does not fit: cut words, never shrink below 14 pt.

A card is `{value, label, color, size, labelSize}`: the value (default 30 pt) takes the height its type size
needs, the label (default 14 pt) the rest of the card. One line of label fits a card of 1.05 in, two lines a
card of 1.25 in, three lines one of 1.5 in.

**Pictures that do not exist yet.** A missing file shows as a dashed box and is listed at the end of the
build. `figFallback` (or `fallback` inside `figs` and `items`) names an existing picture that is shown in its
place until the requested one arrives; the build then prints "X (shown instead: Y)". Requested pictures are
described in `../assets/REQUESTS.json`.

**Sizes that keep the figures readable** (the figures are drawn for 6.2 in or 11.8 in of width):
- a `half` figure in `figure_text` with `figW: 6.6`: full size without a takeaway, about 90 % with one;
- two `half` figures in `two_figures`: about 82 % without a takeaway, 70 % with one, so leave the takeaway out
  and put the message into the title;
- a `wide` asset (ratio 2.4) needs `wide_figure` (about 84 % with a takeaway); beside a second figure or a
  card column it shrinks to 55 to 70 %, which is too small for a circuit with labels.
- when a figure would be shown below about 90 %, draw it for its slot instead of shrinking it (review round 2):
  a two-panel plot above a takeaway card on 11.8 x 4.0 in (`mechanism_power_vs_voltage`, `lrs_filament`,
  `relax_2p2_recovery_wide`); a half figure in `two_figures` with three-line captions on 6.2 x 4.05 to 4.16 in
  (`time_scales_ladder`, `task5_predicted_trace`, `timt_in_context`); a schematic beside a card column of 3.2 in on
  2064 x 1200 px (`von_neumann_vs_neuromorphic`); `circuit_task5_manual` is 1488 x 970 px and `device_nanogap`
  1488 x 900 px; a plot beside a card column above a takeaway card (`figure_text`, `figW: 6.6`: a box of 6.6 x 4.1 in)
  on 6.85 x 4.25 in (`rt_r5c5`, `thermometer_teff_power`: finishing pass). ASSETS.json names the canvas of each.

**Line breaks.** One title line holds about 58 characters; a longer title breaks into two lines. Type a
non-breaking space (U+00A0) between a number and its unit in titles and takeaways, so that "2.5 %" or
"10 ns" is never split. (`deck_spec.js` holds the real character, not an escape.)

**What fits on one line** (measured on the rendered deck, review rounds 1 and 2): a source line 175 to 180
characters; a takeaway about 92 (98 already wraps); a caption under a half figure in `two_figures` about 75 per
line (two lines fit the default `capH`, three lines need `capH: 0.78`; a fourth line reaches the source line); a
card label in a `figure_text` column beside a 6.6 in figure about 48 (a two-line label needs `cardH: 1.2`). Keep every
takeaway and every source line to one line: a second source line touches the footer. A title may take two lines when
the message needs them (slide 14 names two devices): the content area starts at the same place either way.

**Values that must not break.** Inside a value, type the non-breaking space on both sides of "±" and before the
unit ("60 ± 6 K/mW", "44 ± 1 °C") wherever the text can wrap: summary tiles, card labels, points, table cells,
captions. A hyphenated word that must stay together takes the non-breaking hyphen (U+2011, "re‑analysis").

**Summary tiles.** The four tiles of the summary slide (27 in the full version, 21 in the 20-minute one) use `thumb_*.png` (made by `figures/thumbs.py`): the same data
as the full figures with one feature each, all on one fixed canvas (4.0 x 3.4 in, no tight bounding box), so
the tiles line up. A full result figure shrunk to a tile cannot be read.

## Rules of this talk (from the course guideline and the style file)
- One message per slide; the title says it. No slide with text only: every slide has a figure, schematic,
  photo or number cards. No half-empty slide.
- No screenshots of programs. Every symbol is named once on the slide where it first appears.
- Numbers with their uncertainty and sensible digits (2.79 ± 0.09 V). No relative differences of Celsius values.
- A source line on every slide with a borrowed figure or an outside number: "Figure: Yi et al., Nat. Commun. 9,
  4661 (2018), CC BY 4.0" ; own data: "Own measurement, device R5C5, 5 Nov 2026".
- Failures are told as what they taught (the pulse that did not switch our device shows that a short pulse
  needs more power than the DC set).
- 20 minutes: about 17 to 19 slides before the backup part; speaker notes give the time per slide.
