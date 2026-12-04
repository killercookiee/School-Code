# Brief for every research agent (literature swarm, 25 November 2026)

This brief and the prompt that named your topic are your whole task. This is NOT work on the Criticality
code base: skip its start briefing, its knowledge graph, graphify and its lookup order. Do not read or act
on any chat with the operator.

You write ONE chapter of a study file on neuromorphic electronics with VO2 memristors, for a student who
reads it tonight and presents tomorrow. Read `LAB_CONTEXT.md` in this folder first: your chapter must tie
what the world does to what the student measured.

## Rules
1. Work only inside `/Users/killercookie/neuro_ws/` (a link to the student's folder). Everything else on the
   machine is read only. Never delete or rewrite a file that is not yours (your files carry your topic ID).
2. Open sources only: publisher open access, arXiv, PubMed Central, university repositories. No login, no
   paywall bypass, no sci-hub or similar, no sign-up, no forms. Never put a person's name or e-mail from the
   lab documents into a web search or request (searching for published authors by name is fine).
3. Nothing from memory goes in as a fact. Every number and every claim carries a `\cite{}` to a source you
   actually opened (abstract at least; full text when it is open). A BibTeX entry is only ever made with
   `doi2bib.py` (Crossref or arXiv metadata). If you cannot check a statement, either leave it out or wrap it
   in `\unverified{...}`. A wrong reference in front of the examiners is worse than a missing one.
4. Prefer primary papers and well-cited reviews; look for work up to 2026. Say when sources disagree.
5. Light processes only (the machine has 8 GB and many agents share it): no installs, no big downloads
   (a PDF over 45 MB is refused), at most 12 PDFs and 6 figures for your chapter.
6. Write your files early and improve them: a chapter that exists after 20 minutes and is good after 40 is
   the goal. Stop at about 45 minutes of work.

## Tools (run them exactly like this)
```
PY=/Users/killercookie/neuro_venv/bin/python ; T=/Users/killercookie/neuro_ws/_workstation/tools
$PY $T/papers.py search "words" [--n 12] [--from 2018] [--sort cited]   # OpenAlex search
$PY $T/papers.py oa <doi>                      # open-access locations and licence of one paper
$PY $T/papers.py get <bibkey> <pdf-url>        # download to Research/papers/<bibkey>.pdf (skips if there)
$PY $T/papers.py text <bibkey> [--pages 2-4] [--grep "word"]            # read a local PDF
$PY $T/papers.py arxiv "all:words"             # arXiv search (sparingly)
$PY $T/doi2bib.py <doi> --append <ID>          # BibTeX entry from Crossref into Research/bib/<ID>.bib
$PY $T/doi2bib.py --arxiv <id> --append <ID>   # the same for a preprint
$PY $T/figs.py list|page|crop|url|credit ...   # figures: run it with --help once
$T/check_chapter.sh <ID>                       # builds your chapter alone; must end with "CHAPTER OK"
```
You also have web search and page fetch tools (load them with ToolSearch: `select:WebSearch,WebFetch`).
Use them for discovery and for reading open HTML full texts; use the scripts above for metadata, PDFs and
figures. Nature-family open-access PDFs: `https://www.nature.com/articles/<id>.pdf`. ACS pages often refuse
scripts: look for the arXiv, PubMed Central or repository copy (`papers.py oa`), e.g. real.mtak.hu.
Python for your own plots: `$PY` has numpy, scipy, matplotlib, pymupdf, pillow.
The BibTeX key rule (first author's family name + year + first significant title word, e.g.
`yi2018biological`) makes the same paper get the same key from every agent: always take the key that
`doi2bib.py` prints, and use that same key as the PDF file name.

## What you deliver (ID = your topic ID, e.g. B2)
1. `Research/sections/<ID>_<slug>.tex` : the chapter. LaTeX for pdflatex with the shared
   `Research/preamble.tex` (read it: it defines the boxes and shorthands; add no packages, define no global
   macros). ASCII source, SI units with siunitx (`\SI{68}{\celsius}`, `\SI{2.8}{\volt}`,
   `\SI{0.12}{\micro\second}`), chemistry with `\ce{}` or `\VO`. Every label starts with `<ID>:`. To point to another chapter write `Chapter~\ref{ch:<ID>}` (for example `Chapter~\ref{ch:G2a}`): such references resolve in the full build and are reported only as a note by the single-chapter check.
   Structure, in this order:
   - `\chapter{<title>}\label{ch:<ID>}`
   - `\begin{takeaways}` : 4 to 7 bullets, each a full statement with its number and citation.
   - `\section{Why this matters}` : half a page to a page of plain explanation of the physics or the idea,
     written for a third-year physics student, with the defining equations where they exist.
   - `\section{Findings by source}` : grouped in `\subsection`s by sub-theme; inside, one block per source
     opened with `\source{bibkey}{Authors year, journal}` : what they did (sample, method), what they found
     WITH NUMBERS, and how far it can be trusted. This is the core: 6 to 14 sources.
   - `\section{Synthesis}` : what the sources say together; a comparison table (booktabs) whenever
     numbers can be compared (materials, speeds, energies, temperatures, frequencies ...); open debates.
   - `\begin{ourlab}` : the link to OUR measurement in concrete terms (use the numbers of LAB_CONTEXT.md):
     what our result means in this light, how others would have measured it, what one sentence the student
     can say in the talk. Do the small estimate when one is possible and show the arithmetic.
   - `\section{Likely questions}` : 3 to 6 `\QA{question}{answer}` an examiner could ask on this topic.
   Length: 4 to 8 pages when built (core topics may reach 10). Figures: 2 to 6, each with a caption that
   says what to see, ending with `\credit{bibkey}{Fig. N}{licence}` (or `\owncredit{...}` for your own
   plot), included as `\includegraphics[width=...\linewidth]{figures/<ID>/<file>}` in a `figure` with `[H]`.
   Prefer figures from CC BY papers; a figure from a non-open paper may be used for private study only when
   its licence line says so ("(c) publisher, private study only") and never without credit.
2. `Research/bib/<ID>.bib` : only entries made by `doi2bib.py`. (A book or report without DOI: write the
   entry by hand from the publisher's page and add `note = {no DOI}`.)
3. `Research/figures/<ID>/...` plus `CREDITS.json` (through `figs.py credit`).
4. `Research/papers/<bibkey>.pdf` : the open-access PDFs you read (shared flat folder).
5. `Research/notes/<ID>.json` : `{"id", "title", "summary" (5 sentences), "key_numbers": [{"quantity",
   "value", "source_key", "where_in_source"}], "sources": [{"key", "doi", "title", "year", "open_pdf":
   true|false, "relevance": 1-5, "one_line"}], "figures": [{"file", "caption", "slide_worthy": true|false}],
   "slide_ideas": [..], "exam_questions": [{"q", "a"}], "contradictions_or_doubts": [..]}`
6. Run `check_chapter.sh <ID>` until it prints `CHAPTER OK`, then read your built PDF once
   (`Research/_build/<ID>/test.pdf`, pages as images with the Read tool) to catch broken tables and figures.

## Style of the text
Plain, exact physics prose: short sentences, defined symbols, numbers with units and uncertainties as the
source gives them. No hype words, no filler. When the lab manual or the report says something the
literature contradicts, say so plainly and give the source: the student must not be surprised in the exam.
