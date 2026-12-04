# Research and presentation: Neuromorphic electronics with VO2 memristors

Made on 25 November 2026 for the oral presentation on measurement 3 (pair 11). This folder is a
self-contained working folder: everything in it can be rebuilt from its own sources.

## Start here
| What | File |
|---|---|
| The slides, FULL version as asked (16:9, 28 main slides (24:05 of budgets) + 6 backup slides, speaker notes in labelled points inside) | `Presentation/Neuromorphic_VO2_talk.pptx` (PDF beside it; the Google Slides copy in your Drive folder `Project_Criticality` is older than this deck) |
| The 20-minute version (22 main slides (20:00) + 12 backup slides) | `Presentation/Neuromorphic_VO2_talk_20min.pptx` (PDF beside it; notes: `Presentation/Speaker_notes_20min.pdf`; spec: `Presentation/build/deck_spec.20min.js`) |
| What to say on each slide, with timing | `Presentation/Speaker_script.pdf` |
| Two pages to print: numbers, definitions, statements to defend, hardest questions | `Presentation/Cheat_sheet.pdf` |
| The study file: 706 pages, 55 chapters, 466 references, organised by topic, then by source | `Research/neuromorphic_research.pdf` |
| The parts to read first, as separate PDFs | `Research/extracts/` (1 the story in brief, 2 open points answered, 3 question bank, 3b mock examination, 4 numbers and formulas, 5 reading plan, 6 and 7 the examiners' own papers, 8 Task 5 on the bench, 9 uncertainty budgets, 10 from this lab to quantum neural networks) |
| The points on which sources and chapters disagreed, as settled against our raw data | `Research/notes/_settled.md` |
| Runnable sample programs (oscillator, coupled oscillators, spiking neurons) and the re-analysis of our data | `Research/simulations/README.md`, `Research/analysis/README.md` |
| The open-access papers that were read (251 PDFs, named by citation key; not tracked by git, see .gitignore) | `Research/papers/` |

**Reading order for tonight** (details in extract 5): the cheat sheet; extract 1 (the story); extract 2 (the
open points); extracts 7 and 8 (your supervisor's oscillator paper and Task 5 as the manual prescribes it); the
speaker script aloud with a clock, twice; extracts 3 and 3b as a self-test.

**How far to trust it.** Every chapter was written by one agent from sources it opened and then checked by a
second, independent agent (references against Crossref, the main numbers in the source, our own numbers against
the raw data); then proofread and reconciled with the settled list. A statement that could not be confirmed is
marked [unverified]. Before a number goes onto a slide or into an answer, look it up in the cited paper anyway.

## Layout
```
Research/
  neuromorphic_research.tex/.pdf   the study file (written by the assembler: do not edit by hand)
  preamble.tex, frontmatter.tex    shared LaTeX set-up, the "how to use" pages
  sections/<ID>_<topic>.tex        one chapter per topic  (edit these)
  bib/<ID>.bib                     references of each chapter (generated from Crossref / arXiv records)
  references.bib                   merged from bib/ by the assembler
  papers/<citation key>.pdf        the open-access papers that were read
  figures/<ID>/                    figures of each chapter + CREDITS.json (source, licence)
  notes/<ID>.json                  per chapter: summary, key numbers, sources, slide ideas, questions
  notes/<ID>_check.md              the independent checker's report on that chapter
  notes/_settled.md                the settled statements (every chapter and the slides agree with it)
  extracts/                        single chapters cut from the full PDF (extract_chapters.py)
  analysis/, simulations/          scripts of our own re-analysis and simulations (re-runnable)
Presentation/
  Neuromorphic_VO2_talk.pptx       the deck (16:9)
  build/deck_spec.js               the content of every slide  (edit this, then run build/build.sh)
  build/build_deck.js              the look: theme, layouts, slide patterns
  build/DECK_API.md                how a slide is written
  assets/                          figures and schematics of the slides (+ their scripts and SVG sources)
  templates/                       free templates and illustrations that were looked at
_workstation/
  LAB_CONTEXT.md                   what we measured, in one page (every agent read this first)
  BRIEF.md, SLIDE_STYLE.md         the rules the research and the figures were made under
  TALK_GUIDELINES.md               the course's guideline for the talk
  tools/                           papers.py, doi2bib.py, figs.py, check_chapter.sh, assemble.py, extract_chapters.py
```
Chapter IDs (printed in the page headers; table at the front of the PDF): A orientation, B VO2 physics and devices,
C neurons / oscillators / networks, D memristive neural-network hardware, E applications, F quantum connections,
G our measurement (methods, re-analysis, simulations), H history and energy-based computing, R fact check of the
manual and the report, W chapters added after a completeness review (Task 5 on the bench, filaments, the R(T) loop,
noise), X the examiners' own papers and the uncertainty budgets, S synthesis (story, open points, question bank,
mock examination, numbers, reading plan, the link to quantum hardware).

## Changing things
- **A chapter:** edit `Research/sections/<ID>_*.tex`, then
  `~/neuro_venv/bin/python _workstation/tools/assemble.py` (rebuilds the whole PDF), or
  `_workstation/tools/check_chapter.sh <ID>` (builds that chapter alone in `Research/_build/<ID>/`).
- **A reference:** `~/neuro_venv/bin/python _workstation/tools/doi2bib.py <doi> --append <ID>` adds the
  Crossref record to `Research/bib/<ID>.bib`; cite it with the key it prints.
- **A slide:** edit its entry in `Presentation/build/deck_spec.js`, run `Presentation/build/build.sh`,
  look at `Presentation/build/render/slide-NN.png`; then `~/neuro_venv/bin/python Presentation/build/make_script.py`
  renews the speaker script. Or simply edit the .pptx / the Google Slides copy by
  hand: the deck is ordinary text boxes and pictures on real layouts.
- **A figure of the slides:** the scripts are in `Presentation/build/figures/` (data plots, they read the raw
  data in `../neuromorph_phi/` read-only) and the schematics are SVG files in `Presentation/assets/`.

`~/neuro_ws` is a link to this folder and `~/neuro_venv` a Python environment with numpy, scipy,
matplotlib, pymupdf and python-pptx (it lives in `Project-Criticality/Log_Folder/claude_code/neuro_talk/`).
LaTeX: BasicTeX (`/Library/TeX/texbin`) with a few extra packages in the user tree.
