#!/usr/bin/env python
"""make_script.py : the speaker script as a PDF, made from the deck itself.

    ~/neuro_venv/bin/python Presentation/build/make_script.py

Reads deck_spec.js (titles, sections, speaker notes) and the rendered slides in render/slide-NN.png
(run ./build.sh first), and writes ../Speaker_script.pdf: every slide with what to say, its time
budget and the running time, then a timing table. Re-run it after any change of the deck.
"""
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
import os
OUT = HERE.parent / os.environ.get("SCRIPT_OUT", "Speaker_script.pdf")
SPECNAME = os.environ.get("SCRIPT_SPEC", "./deck_spec.js")
NODE = Path.home() / ".nvm/versions/node/v22.11.0/bin/node"
WPM = 120  # speaking rate of the time budgets in deck_spec.js (finishing pass: a non-native speaker who points at
           # the figures; it was 130): a note fits its budget if it holds at most two words per second

SYMBOLS = {
    "µ": r"\ensuremath{\mu}", "μ": r"\ensuremath{\mu}", "Ω": r"\ensuremath{\Omega}", "Ω": r"\ensuremath{\Omega}",
    "°": r"\ensuremath{^\circ}", "±": r"\ensuremath{\pm}", "≈": r"\ensuremath{\approx}", "×": r"\ensuremath{\times}",
    "≤": r"\ensuremath{\le}", "≥": r"\ensuremath{\ge}", "→": r"\ensuremath{\rightarrow}", "←": r"\ensuremath{\leftarrow}",
    "−": r"\ensuremath{-}", "–": "--", "—": "---", "·": r"\ensuremath{\cdot}", "η": r"\ensuremath{\eta}",
    "τ": r"\ensuremath{\tau}", "Δ": r"\ensuremath{\Delta}", "θ": r"\ensuremath{\theta}", "π": r"\ensuremath{\pi}",
    "κ": r"\ensuremath{\kappa}", "ρ": r"\ensuremath{\rho}", "α": r"\ensuremath{\alpha}", "σ": r"\ensuremath{\sigma}",
    "φ": r"\ensuremath{\varphi}", "∝": r"\ensuremath{\propto}", "√": r"\ensuremath{\surd}", "∞": r"\ensuremath{\infty}",
    "²": r"\ensuremath{^2}", "³": r"\ensuremath{^3}", "₀": r"\ensuremath{_0}", "₁": r"\ensuremath{_1}", "₂": r"\ensuremath{_2}",
    "₃": r"\ensuremath{_3}", "₅": r"\ensuremath{_5}", "“": "``", "”": "''", "‘": "`", "’": "'", "…": r"\ldots{}",
    "\u00a0": "~", "\u2009": r"\,", "\u202f": r"\,", "‑": "-", "≪": r"\ensuremath{\ll}", "≫": r"\ensuremath{\gg}",
    "⁻": r"\ensuremath{^-}", "⁺": r"\ensuremath{^+}", "′": "'", "∼": r"\ensuremath{\sim}", "≠": r"\ensuremath{\neq}",
    "é": r"\'e", "á": r"\'a", "ó": r"\'o", "ö": r'\"o', "ő": r"\H{o}", "ü": r'\"u', "ű": r"\H{u}", "í": r"\'i", "ú": r"\'u",
    "É": r"\'E", "Á": r"\'A", "Ö": r'\"O', "ı": r"\i{}", "č": r"\v{c}", "ž": r"\v{z}", "š": r"\v{s}",
}


def tex(s):
    """deck markup and plain text -> LaTeX"""
    s = s or ""
    out, i = [], 0
    pat = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|_\{(.+?)\}|\^\{(.+?)\}|\{(?:hot|cold|green|amber|slate|ink|purple):(.+?)\}")
    for m in pat.finditer(s):
        out.append(plain(s[i:m.start()]))
        if m.group(1) is not None:
            out.append(r"\textbf{" + tex(m.group(1)) + "}")
        elif m.group(2) is not None:
            out.append(r"\textit{" + tex(m.group(2)) + "}")
        elif m.group(3) is not None:
            out.append(r"\ensuremath{_{\mathrm{" + plain(m.group(3)) + "}}}")
        elif m.group(4) is not None:
            out.append(r"\ensuremath{^{\mathrm{" + plain(m.group(4)) + "}}}")
        else:
            out.append(r"\textbf{" + tex(m.group(5)) + "}")
        i = m.end()
    out.append(plain(s[i:]))
    return "".join(out)


def plain(s):
    r = []
    for ch in s:
        if ch in "\\":
            r.append(r"\textbackslash{}")
        elif ch in "&%#$_{}":
            r.append("\\" + ch)
        elif ch == "~":
            r.append(r"\textasciitilde{}")
        elif ch == "^":
            r.append(r"\textasciicircum{}")
        elif ch in SYMBOLS:
            r.append(SYMBOLS[ch])
        elif ord(ch) > 127:
            r.append("?")
        else:
            r.append(ch)
    return "".join(r)


def detail_key(d):
    figs = d.get("figs") or []
    items = d.get("items") or []
    return (d.get("id") or d.get("fig") or (figs and (figs[0].get("file") if isinstance(figs[0], dict) else figs[0]))
            or (items and isinstance(items[0], dict) and items[0].get("fig"))
            or ("table:" + "|".join(d["rows"][0]) if d.get("rows") else d.get("kind")))


def detail_tex(det):
    """the explanations of one slide: a heading per section; lines "- x" become a list, "Q: " / "A: " a question and its answer"""
    out = []
    for head, text in det.get("sections", []):
        out.append(r"\par\vspace{5pt}{\sffamily\bfseries\small\color{ink} " + tex(head) + r"}\par\vspace{1pt}")
        for line in text.split("\n"):
            line = line.strip()
            if not line:
                continue
            if line.startswith("- "):
                out.append(r"{\small\hangindent=1.2em\hangafter=1 \textbullet~" + tex(line[2:]) + r"\par}")
            elif line.startswith("Q: "):
                out.append(r"\vspace{2pt}{\small\itshape " + tex(line) + r"\par}")
            else:
                out.append(r"{\small " + tex(line) + r"\par}")
    return "\n".join(out)


def seconds(note):
    m = re.match(r"\s*\[(\d+):(\d\d)\]", note or "")
    return int(m.group(1)) * 60 + int(m.group(2)) if m else 0


def mmss(t):
    return f"{t // 60}:{t % 60:02d}"


def main():
    spec = json.loads(subprocess.run(
        [str(NODE), "-e", "const s=require('" + SPECNAME + "');process.stdout.write(JSON.stringify(s))"],
        cwd=HERE, capture_output=True, text=True, check=True).stdout)
    slides = spec["slides"]
    dfile = HERE / "slide_details.json"
    details = json.loads(dfile.read_text(encoding="utf8")) if dfile.exists() else {}
    missing = []
    body, rows, run, cut_words, over = [], [], 0, 0, []
    for n, sl in enumerate(slides, 1):
        note = sl.get("notes") or ""
        t = seconds(note)
        text = re.sub(r"^\s*\[\d+:\d\d\]\s*", "", note)
        # spoken words only: the markers "[pause]" and "[cut N:" (a passage to leave out if the talk runs late) are not said
        words = len(re.sub(r"\[cut \d: |\[pause\] ", "", text).split())
        backup = sl.get("section") == "Backup"
        img = HERE / "render" / f"slide-{n:02d}.png"
        head = f"Slide {n}" + (" (backup)" if backup else "") + f" \\quad {tex(sl.get('title', ''))}"
        if backup:
            timing = "for the discussion"
        else:
            fit = round(words / WPM * 60)
            cut_words += sum(len(c.split()) for c in re.findall(r"\[cut \d: ([^\]]*)\]", text))
            if fit > t:
                over.append((n, words, fit - t))
            timing = f"budget {mmss(t)} \\quad starts at {mmss(run)} \\quad {words} words (about {mmss(fit)} at {WPM} words per minute)"
            rows.append((n, sl.get("section", ""), tex(sl.get("title", "")), t, run, words))
            run += t
        def para(p):  # a note line "Label: text" (speaker notes in points) gets its label in bold
            m = re.match(r"(\[pause\] )?([A-Z][A-Za-z ,/()0-9+\-]{1,34}):\s+(.*)", p, re.S)
            return ((r"\textit{[pause]} " if m.group(1) else "") + r"\textbf{" + tex(m.group(2)) + ":} " + tex(m.group(3))) if m else tex(p)
        paras = "\n\n".join(para(p.strip()) for p in re.split(r"\n\s*\n|\n", text) if p.strip())
        body.append(
            "\\begin{minipage}{\\linewidth}\n"
            f"{{\\sffamily\\bfseries\\color{{ink}} {head}}}\\par\\vspace{{2pt}}\n"
            f"{{\\footnotesize\\color{{slate}} {timing}}}\\par\\vspace{{6pt}}\n"
            "\\begin{minipage}[t]{0.40\\linewidth}\\vspace{0pt}\n"
            + (f"\\fbox{{\\includegraphics[width=\\linewidth]{{{img.as_posix()}}}}}\n" if img.exists() else "(slide image missing: run build.sh)\n")
            + "\\end{minipage}\\hfill\n"
            "\\begin{minipage}[t]{0.57\\linewidth}\\vspace{0pt}\\raggedright\\small\n"
            f"{paras}\n"
            "\\end{minipage}\n\\end{minipage}\n\\par\\vspace{4pt}\n"
            + (detail_tex(details[detail_key(sl)]) if detail_key(sl) in details else "")
            + "\n\\par\\vspace{6pt}{\\color{slate}\\hrule}\\vspace{10pt}\n")
        if detail_key(sl) not in details:
            missing.append(n)
    table = "\n".join(f"{n} & {sec} & {title} & {mmss(t)} & {mmss(st)} & {w} \\\\" for n, sec, title, t, st, w in rows)
    total_words = sum(r[5] for r in rows)
    doc = r"""\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}
\usepackage[a4paper,margin=1.7cm]{geometry}\usepackage{graphicx,xcolor,longtable,booktabs,amsmath,amssymb}
\definecolor{ink}{HTML}{13233A}\definecolor{slate}{HTML}{4A5568}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{0.3pt}
\begin{document}
{\sffamily\bfseries\LARGE\color{ink} """ + tex(spec["meta"].get("title", "Talk")) + r"""}\par\vspace{4pt}
{\large Speaker notes: the points to say, then the explanations behind each slide}\par\vspace{6pt}
{\small\color{slate} Made from the deck's speaker notes (the same text is in the notes field of each slide). Main part: """ + mmss(run) + f", {total_words} words, i.e. about {mmss(round(total_words / WPM * 60))} at {WPM} words per minute" + r""". The notes are points to glance at, not a text to read out: each line starts with a bold label (Message, Axes, Labels, Graph, ...); say it in your own words. Rehearse aloud with a clock: pauses, pointing at figures and the change of slides take time that the word count does not show. On a backup slide, say the ``Short answer'' first; the rest of the note is material for the follow-up questions.}\par\vspace{12pt}
""" + "\n".join(body) + r"""
\clearpage
{\sffamily\bfseries\Large\color{ink} Timing table}\par\vspace{6pt}
{\small\begin{longtable}{@{}r l p{0.52\linewidth} r r r@{}}
\toprule Slide & Part & Title & Budget & Starts at & Words \\ \midrule\endhead
""" + table + r"""
\midrule & & Total & """ + mmss(run) + r""" & & """ + str(total_words) + r""" \\ \bottomrule
\end{longtable}}
\end{document}
"""
    build = HERE / "render" / "_script"
    build.mkdir(parents=True, exist_ok=True)
    (build / "Speaker_script.tex").write_text(doc, encoding="utf8")
    for _ in range(2):
        r = subprocess.run(["/Library/TeX/texbin/pdflatex", "-interaction=nonstopmode", "-halt-on-error", "Speaker_script.tex"],
                           cwd=build, capture_output=True, text=True, errors="replace")
    if r.returncode != 0:
        print("LaTeX failed:\n" + "\n".join(l for l in r.stdout.splitlines() if l.startswith("!") or l.startswith("l."))[:800])
        raise SystemExit(1)
    OUT.write_bytes((build / "Speaker_script.pdf").read_bytes())
    print(f"wrote {OUT}: {len(slides)} slides, main part {mmss(run)}, {total_words} words (about {mmss(round(total_words / WPM * 60))} at {WPM} wpm); "
          f"passages marked [cut N]: {cut_words} words ({round(cut_words / WPM * 60)} s)")
    if details:
        print("explanations: " + ("every slide has them" if not missing else "MISSING for slides " + ", ".join(map(str, missing))))
    print("every note fits its budget" if not over else "OVER BUDGET: " + ", ".join(f"slide {n} ({w} words, {d} s over)" for n, w, d in over))


if __name__ == "__main__":
    main()
