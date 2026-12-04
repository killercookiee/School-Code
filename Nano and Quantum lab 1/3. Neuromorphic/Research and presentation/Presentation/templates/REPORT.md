## Template scout result

**Failed:** `REPORT.md` was not written. The harness blocks subagents from writing report .md files. The full report text is below; please save it to `/Users/killercookie/neuro_ws/Presentation/templates/REPORT.md` yourself. `illustrations/CREDITS.md` was written.

**Other gaps:**
- **No-login sources:** Slidesgo requires an account for every download, so it was skipped. SlidesCarnival's "Minimal Scientific Conference Slides" is the best fit by look but is Canva-only and needs a login. BME publishes logos and the BME font only, no slide template.
- **Thumbnails:** the template fonts are not installed on this Mac, so LibreOffice drew the text in a serif fallback. The thumbnails show layout and colour only.
- **Size limit:** two other downloads went over 30 MB and were deleted: Clean Minimal (43 MB) and Simple Market Research (37 MB).

### Ranked choice
Each folder holds `<name>.pptx`, `<name>.pdf`, `thumbs/sNN.png` and `contact_sheet.png`.
1. **Cordelia** (first choice): `/Users/killercookie/neuro_ws/Presentation/templates/cordelia/cordelia.pptx`
2. **Antonio** (second choice): `/Users/killercookie/neuro_ws/Presentation/templates/antonio/antonio.pptx`
3. **Volsce**: `/Users/killercookie/neuro_ws/Presentation/templates/volsce/volsce.pptx`
4. **Iden**: `/Users/killercookie/neuro_ws/Presentation/templates/iden/iden.pptx`

**Illustrations** (in `/Users/killercookie/neuro_ws/Presentation/templates/illustrations/`, with `CREDITS.md`):
- `Blausen_0657_MultipolarNeuron.png` (CC BY 3.0)
- `Complete_neuron_cell_diagram_en.svg` (public domain)
- `Chemical_synapse_schema_cropped.jpg` (public domain, NIA/NIH)
- `Bioicons_Pyramidal_Neuron_CC0.svg` (CC0)
- `Bioicons_DBCLS_neuron_CCBY4.svg` (CC BY 4.0)
- Extra: `Memristor.svg`, the HP Pt/TiO2/TiO2-x stack (public domain)

Share-alike images were avoided on purpose.

---
### REPORT.md content (not saved)

# Slide template and tool scout (2026-11-25)

Target: 20-minute physics lab talk, 16:9, about 20 slides, figure-heavy, final home Google Slides. Only direct, account-free links were used.

All four kept templates are SlidesCarnival originals. They were built in Google Slides, so they are native 16:9 at 10 x 5.625 in. They have real placeholders and a slide-number placeholder on every content layout.

**Licence (all SlidesCarnival items):** CC BY 4.0. Credit SlidesCarnival with a link to slidescarnival.com; a footer line or the final Credits slide is enough. Keep the Credits slide if you keep any of the template's stock photos. Do not redistribute the unmodified template file.

**Render caveat:** the fonts are not installed locally, so the thumbnails use a serif fallback. They will look right in Google Slides.

| # | Template (path) | Source | Fonts | Strengths | Weaknesses | Automation |
|---|---|---|---|---|---|---|
| **1** | **Cordelia** (`cordelia/`, 3.1 MB, 40 slides) | slidescarnival.com/template/cordelia-free-presentation-template/216. Google Slides copy: docs.google.com/presentation/d/1o8rz_Bw9PfG0cWYVIIEg5Pefwghe_31s8W1V-ZJISoc/template/preview | Source Sans Pro and Roboto Slab, both Google fonts. If Slides lacks Source Sans Pro, use "Source Sans 3". | White background, one blue accent, faint node-and-edge network motif in the corners that fits the neuromorphic topic. Content area 8.3 x 3.9 in. | The corner motif is covered by full-bleed figures. | Best of the four. TITLE, TITLE_1 (section divider), TITLE_AND_BODY, TITLE_ONLY (title at 0.86/0.34 in, 8.28 x 0.77; number at 9.19/5.19), 2- and 3-column, CAPTION_ONLY, BLANK. No art on layouts or master. |
| 2 | **Antonio** (`antonio/`, 2.6 MB, 39 slides) | .../antonio-free-presentation-template/84. Google Slides copy: docs.google.com/presentation/d/1mvqC3Q9Dsrqd5kt0RFrSBoKOKCSt42Bqv-hRb0xy7As/template/preview | Lato and Raleway | White, thin multi-colour bottom rule, solid-blue section dividers. | Title only 7.07 in wide; light title weight; slightly corporate. | Good. Small rule shapes on the layouts do no harm. |
| 3 | **Volsce** (`volsce/`, 2.8 MB, 39 slides) | .../volsce-free-presentation-template/4227 | Montserrat and Poppins | Pale grey-blue, quiet, periwinkle accent. | 3-D cube texture on every layout adds noise behind plots; title box only 3.9 in. | Good placeholders. The decoration is a GROUP on each layout. |
| 4 | **Iden** (`iden/`, 1.9 MB, 39 slides) | .../iden-free-presentation-template/9655 | Karla and Encode Sans Semi Condensed | Near-white, airy, pastel. | Blob shapes on the left; body starts at x = 4 in, so figures get only about 5.4 in of width. | Real placeholders, but offset. |
| 5 | Salerio (inspected, not kept) | .../salerio-free-presentation-template/1875 | Roboto Condensed | Navy title bar. | Busy angled ribbons. | Real placeholders. |
| 6 | Minimalist Thesis Defense (inspected, not kept) | .../template/minimalist-thesis-defense/21360 | Roboto and Archivo Black | Academic structure. | Canva export at 20 x 11.25 in; heavy triangles and photos. | Poor: every slide uses BLANK with free text boxes. |
| 7 | Minimal Scientific Conference Slides | .../template/scientific-conference-slides/331609 | (Canva) | Ideal look. | Canva login required, so not downloaded. | n/a |
| 8 | Desdemona, Cadwal, Professional Minimalist (inspected, not kept) | SlidesCarnival | Montserrat, Karla, DM Serif | (none noted) | Loud lime or rainbow blocks; Professional Minimalist has a dark background. | Mixed. |

**Other sources:**
- **Slidesgo:** an account is needed for every download, and free use requires keeping its credits slide.
- **BME:** bme.hu/en/identity_elements offers only `BME TTK LOGO_2025.zip` and `bme_font.zip`. The logo is usable on the title slide.

**First choice, Cordelia:**
- The only light template whose decoration fits the topic (a sparse graph of nodes and synapse-like edges).
- All decoration lives in the background, so the slide stays free for large I-V and conductance plots.
- Google fonts, and real placeholders with slide numbers.
- Route to Google Slides: open the copy link and use Make a copy, or upload the filled .pptx and choose "Open with Google Slides".

**Second choice, Antonio:** equally automatable and plainer.

**Cordelia theme colours:**
- dk1 #263238 (text)
- lt1 #FFFFFF (background)
- dk2 #607D8B
- lt2 #ECEFF1
- accent1 #0091EA (main blue)
- accent2 #0053A3 (dark blue)
- accent3 #607D8B (blue-grey)
- accent4 #CFD8DC
- accent5 #ECEFF1
- accent6 #ACDBF8
- hlink #0091EA

**Plot colours:** use Okabe-Ito, which is colour-blind safe: #0072B2 #E69F00 #009E73 #D55E00 #CC79A7 #56B4E9 #F0E442 #000000.

**python-pptx note:** the theme's major/minor fonts say Arial. When adding new text boxes, set `font.name = "Source Sans Pro"` explicitly.

**Free tools, no account needed:**

| Purpose | Tools |
|---|---|
| Circuits | circuit-diagram.org/editor (SVG/PNG export); Falstad CircuitJS falstad.com/circuit (export SVG, live simulation); local `schemdraw` (Python) |
| Diagrams | app.diagrams.net (draw.io, "Device" storage); excalidraw.com |
| Icons | Tabler tabler.io/icons (MIT); Lucide lucide.dev (ISC); Phosphor phosphoricons.com (MIT); Font Awesome Free (CC BY 4.0, needs a credit line) |
| Illustrations | Bioicons bioicons.com (CC0, BY or BY-SA per folder); Servier Medical Art smart.servier.com (CC BY 4.0); SciDraw scidraw.io (CC BY 4.0); NIH BioArt bioart.niaid.nih.gov (public domain); Wikimedia Commons (check each file, avoid BY-SA) |
| Colour | Paul Tol personal.sron.nl/~pault; colorbrewer2.org (colour-blind-safe filter); projects.susielu.com/viz-palette; Coblis simulator color-blindness.com/coblis-color-blindness-simulator |
| Fonts | fonts.google.com |
| Equations | codecogs.com/latex/eqneditor.php (PNG/SVG) |