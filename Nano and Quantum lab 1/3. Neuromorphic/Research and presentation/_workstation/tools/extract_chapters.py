#!/usr/bin/env python
"""extract_chapters.py : handy single-chapter PDFs cut out of the built study file.

    ~/neuro_venv/bin/python _workstation/tools/extract_chapters.py

Run it after assemble.py. It reads the page of each chapter from the PDF's bookmarks and writes
Research/extracts/<name>.pdf for the chapters listed in EXTRACTS (cross-references keep their numbers,
because the pages come from the full build).
"""
from pathlib import Path

import pymupdf

WS = Path(__file__).resolve().parents[2]
PDF = WS / "Research" / "neuromorphic_research.pdf"
OUT = WS / "Research" / "extracts"

# output name -> the beginning of the chapter title as printed in the table of contents
EXTRACTS = {
    "1_The_whole_story_in_brief": "The whole story in brief",
    "2_Open_points_of_our_report_answered": "The open points of our report",
    "3_Question_bank_for_the_discussion": "Question bank for the discussion",
    "3b_Mock_examination": "Mock examination",
    "4_Numbers_formulas_glossary": "Numbers, formulas and glossary",
    "5_Reading_plan": "Reading plan and annotated reading list",
    "6_The_examiners_own_papers_I_devices": "The examiners' own VO2 papers, figure by figure (I)",
    "7_The_examiners_own_papers_II_circuits": "The examiners' own VO2 papers, figure by figure (II)",
    "8_Task5_on_the_bench": "Task 5 on the bench",
    "9_Uncertainty_budgets": "Uncertainty budgets of our results",
    "10_From_this_lab_to_quantum_neural_networks": "From this lab to neural networks on quantum hardware",
}


def norm(s):
    return "".join(c for c in s.lower().replace("’", "'") if c.isalnum())


def main():
    doc = pymupdf.open(PDF)
    toc = [(lvl, title, page) for lvl, title, page in doc.get_toc() if lvl <= 2]
    starts = sorted({page for _, _, page in toc})
    OUT.mkdir(exist_ok=True)
    for name, begin in EXTRACTS.items():
        hit = [(t, p) for _, t, p in toc if norm(t).startswith(norm(begin)[:40])]
        if not hit:
            print(f"not found in the bookmarks: {begin}")
            continue
        title, first = hit[0]
        later = [p for p in starts if p > first]
        last = (later[0] - 1) if later else len(doc)
        part = pymupdf.open()
        part.insert_pdf(doc, from_page=first - 1, to_page=last - 1)
        part.save(OUT / f"{name}.pdf", garbage=3, deflate=True)
        print(f"{name}.pdf : pages {first}-{last} ({last - first + 1} pages)")


if __name__ == "__main__":
    main()
