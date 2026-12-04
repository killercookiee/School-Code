#!/usr/bin/env python
"""assemble.py : builds the whole study file from the chapters.

    /Users/killercookie/neuro_venv/bin/python _workstation/tools/assemble.py [--no-build]

1. merges Research/bib/*.bib into Research/references.bib (one entry per key; two keys for the same DOI are
   folded into one and the \\cite keys in the chapters are rewritten),
2. writes Research/neuromorphic_research.tex (parts and chapters in the order of PARTS below; a chapter that
   does not exist yet is skipped and reported),
3. runs pdflatex + bibtex and reports undefined citations, missing figures and the page count.

To add a chapter: put Research/sections/<ID>_<slug>.tex and Research/bib/<ID>.bib in place, add the ID to PARTS.
"""
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
R = WS / "Research"

PARTS = [
    ("Orientation", "What the field is about and how to read this file.",
     ["S0", "A1", "H2", "A2", "A3"]),
    ("Vanadium dioxide: the material and the device", "The physics behind every curve we measured.",
     ["B1", "B2", "B3", "B4", "B8", "B5", "B7", "E5", "B6", "X1", "X1b"]),
    ("Our measurement in the light of the literature", "How we measured, what the data say when pushed further, and what to say about each open point.",
     ["S1", "G1", "X2", "G2a", "G2b", "R5", "W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"]),
    ("From one device to computing: neurons, oscillators, networks", "What the volatile switch is for.",
     ["C1", "G3a", "C2", "G3c", "C3", "C4", "C5", "G3b", "H1", "E1", "E2", "E3", "E4"]),
    ("Memristive neural-network hardware", "The synapse side and the systems (course references 1 and 3).",
     ["D1", "D2", "D3", "D4", "D5"]),
    ("Connections to quantum computing", "Where this lab meets quantum hardware, honestly.",
     ["F1", "F2", "F3", "F4", "F5", "F6", "S5"]),
    ("For the talk", "Questions, numbers and a reading order for tonight.",
     ["S2", "S6", "S3", "S4"]),
]

ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.S)


def split_entries(text):
    """BibTeX entries of a file as (key, text) with brace matching."""
    out, i = [], 0
    while True:
        m = ENTRY.search(text, i)
        if not m:
            break
        depth, j = 0, text.index("{", m.start())
        while j < len(text):
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if m.group(1).lower() not in ("comment", "string", "preamble"):
            out.append((m.group(2), text[m.start():j + 1]))
        i = j + 1
    return out


def doi_of(entry):
    m = re.search(r"\bdoi\s*=\s*[{\"]\s*([^}\"]+)", entry, re.I)
    return m.group(1).strip().lower().replace("https://doi.org/", "") if m else None


def merge_bibs():
    entries, by_doi, uses = {}, defaultdict(list), Counter()
    for bib in sorted((R / "bib").glob("*.bib")):
        for key, text in split_entries(bib.read_text(encoding="utf8", errors="replace")):
            uses[key] += 1
            if key not in entries:
                entries[key] = text
                d = doi_of(text)
                if d:
                    by_doi[d].append(key)
    alias = {}
    for d, keys in by_doi.items():
        if len(keys) > 1:
            keep = max(keys, key=lambda k: (uses[k], -len(k)))
            for k in keys:
                if k != keep:
                    alias[k] = keep
    for old in alias:
        entries.pop(old, None)
    (R / "references.bib").write_text("% merged by assemble.py from bib/*.bib : edit the per-chapter files, not this one\n\n"
                                      + "\n\n".join(entries[k] for k in sorted(entries)) + "\n", encoding="utf8")
    return entries, alias


def rewrite_keys(alias):
    if not alias:
        return 0
    n = 0
    cite = re.compile(r"(\\(?:cite[a-zA-Z]*|source|credit)\s*(?:\[[^\]]*\])*\{)([^}]*)(\})")

    def fix(m):
        nonlocal n
        keys = [k.strip() for k in m.group(2).split(",")]
        new = []
        for k in keys:
            k2 = alias.get(k, k)
            n += k2 != k
            if k2 not in new:
                new.append(k2)
        return m.group(1) + ",".join(new) + m.group(3)

    for tex in (R / "sections").glob("*.tex"):
        s = tex.read_text(encoding="utf8")
        s2 = cite.sub(fix, s)
        if s2 != s:
            tex.write_text(s2, encoding="utf8")
    return n


def chapter_file(cid):
    found = sorted((R / "sections").glob(f"{cid}_*.tex"))
    return found[0] if found else None


def write_master():
    lines, skipped, used, idrows = [], [], [], []
    for title, blurb, ids in PARTS:
        chapters = [(c, chapter_file(c)) for c in ids]
        if not any(f for _, f in chapters):
            skipped += [c for c, _ in chapters]
            continue
        lines.append(f"\\part{{{title}}}")
        for c, f in chapters:
            if f:
                lines.append(f"\\renewcommand{{\\thischapterid}}{{{c}}}\\input{{sections/{f.stem}}}")
                used.append(c)
                m = re.search(r"\\chapter(?:\[[^\]]*\])?\{(.*)\}\s*\\label\{ch:", f.read_text(encoding="utf8"))
                idrows.append((c, m.group(1) if m else f.stem, title))
            else:
                skipped.append(c)
    rows, last = [], None
    for cid, ctitle, part in idrows:
        if part != last:
            rows.append(f"\\addlinespace\\multicolumn{{3}}{{@{{}}l}}{{\\textit{{{part}}}}}\\\\")
            last = part
        rows.append(f"\\texttt{{{cid}}} & \\ref{{ch:{cid}}} & {ctitle} \\\\")
    (R / "chapter_ids.tex").write_text(
        "% written by assemble.py\n\\chapter*{Chapter identifiers}\\addcontentsline{toc}{chapter}{Chapter identifiers}\n"
        "Each chapter has a short identifier, printed in square brackets in the page header. The text often refers to a\n"
        "chapter by this identifier (for example ``the DC re-analysis, G2a''), and the files of a chapter carry it in\n"
        "their names (\\file{sections/G2a_...tex}, \\file{bib/G2a.bib}, \\file{figures/G2a/}, \\file{notes/G2a.json}).\n\n"
        "{\\small\\begin{longtable}{@{}l r p{0.78\\linewidth}@{}}\n\\toprule ID & Ch. & Title \\\\ \\midrule\\endhead\n"
        + "\n".join(rows) + "\n\\bottomrule\\end{longtable}}\n", encoding="utf8")
    front = (R / "frontmatter.tex")
    master = r"""% neuromorphic_research.tex : written by _workstation/tools/assemble.py (chapter order: PARTS in that script).
% Build:  /Users/killercookie/neuro_venv/bin/python _workstation/tools/assemble.py
% or by hand, from the Research folder:  pdflatex neuromorphic_research ; bibtex neuromorphic_research ; pdflatex x2
\documentclass[11pt,a4paper,oneside]{report}
\input{preamble}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small\nouppercase{\leftmark}}\fancyhead[R]{\small\texttt{[\thischapterid]}\quad\thepage}
\renewcommand{\headrulewidth}{0.3pt}\setlength{\headheight}{14pt}
\setcounter{tocdepth}{0}  % chapters only: every chapter has the same four sections
\title{\textbf{Neuromorphic electronics with \VO{} memristors}\\[6pt]\large Background research for the oral presentation:\\ the field, the physics of our devices, our data re-examined, and where it leads}
\author{Study file for measurement 3 (Neuromorphic Electronics), measurement pair 11\\ Nanotechnology and Quantum Applications special laboratory 1, BME}
\date{Compiled \today}
\begin{document}
\maketitle
""" + ("\\input{frontmatter}\n" if front.exists() else "") + r"""\tableofcontents
\input{chapter_ids}
""" + "\n".join(lines) + r"""

\cleardoublepage
\phantomsection\addcontentsline{toc}{part}{References}
\bibliographystyle{unsrtnat}
\bibliography{references}
\end{document}
"""
    (R / "neuromorphic_research.tex").write_text(master, encoding="utf8")
    return used, skipped


def build():
    tex = "/Library/TeX/texbin"
    out = R / "_build" / "main"
    out.mkdir(parents=True, exist_ok=True)
    env = {"PATH": f"{tex}:/usr/bin:/bin", "HOME": str(Path.home()), "BIBINPUTS": f"{R}:", "BSTINPUTS": f"{R}:",
           "max_print_line": "2000", "error_line": "254", "half_error_line": "238"}  # no wrapped log lines
    cmd = [f"{tex}/pdflatex", "-interaction=nonstopmode", "-file-line-error", "-output-directory=_build/main", "neuromorphic_research.tex"]

    def run():
        return subprocess.run(cmd, cwd=R, env=env, capture_output=True, text=True, errors="replace")

    r = run()
    log = (out / "neuromorphic_research.log").read_text(errors="replace")
    errs = re.findall(r"^(\./[^\n:]+:\d+: .*)$", log, re.M)
    if errs:
        print(f"LATEX ERRORS ({len(errs)}), first ones:")
        for e in errs[:12]:
            print("   ", e[:200])
    b = subprocess.run([f"{tex}/bibtex", "_build/main/neuromorphic_research"], cwd=R, env=env, capture_output=True, text=True, errors="replace")
    bad = [l for l in b.stdout.splitlines() if l.startswith(("Warning--I didn't find", "I couldn't", "Repeated entry")) or "---line" in l]
    for l in bad[:15]:
        print("    bibtex:", l[:200])
    run()
    run()
    log = (out / "neuromorphic_research.log").read_text(errors="replace")
    und = sorted(set(re.findall(r"Citation `([^']*)'", log)))
    refs = sorted(set(re.findall(r"Reference `([^']*)'", log)))
    miss = sorted(set(re.findall(r"File `([^']*)' not found", log)))
    pages = re.search(r"Output written on .*?\((\d+) pages", log)
    if und:
        print(f"UNDEFINED CITATIONS ({len(und)}): {' '.join(und[:40])}")
    if refs:
        print(f"UNDEFINED REFERENCES ({len(refs)}): {' '.join(refs[:40])}")
    if miss:
        print(f"MISSING FILES ({len(miss)}): {' '.join(miss[:40])}")
    pdf = out / "neuromorphic_research.pdf"
    if pdf.exists() and pages:
        shutil.copy(pdf, R / "neuromorphic_research.pdf")
        print(f"built {R / 'neuromorphic_research.pdf'}: {pages.group(1)} pages, {pdf.stat().st_size // 1024} kB")
    else:
        print("NO PDF: see", out / "neuromorphic_research.log")
    return not (errs or und or miss)


if __name__ == "__main__":
    entries, alias = merge_bibs()
    n = rewrite_keys(alias)
    used, skipped = write_master()
    print(f"references: {len(entries)} entries; {len(alias)} duplicate keys folded ({n} citations rewritten)")
    print(f"chapters: {len(used)} in ({' '.join(used)})" + (f"; not there yet: {' '.join(skipped)}" if skipped else ""))
    extra = sorted(p.stem for p in (R / "sections").glob("*.tex") if p.stem.split("_")[0] not in {c for _, _, ids in PARTS for c in ids})
    if extra:
        print("chapters on disk that are in no part (add their ID to PARTS):", " ".join(extra))
    if "--no-build" not in sys.argv:
        ok = build()
        print("BUILD CLEAN" if ok else "BUILD HAS PROBLEMS (listed above)")
