# D2 repair (25 Nov 2026)

Gap (from _gaps.json): course reference [3], Huang et al. 2024, Nat. Rev. Electr. Eng. 1, 286, had been read only at the level of its abstract, key points and figure titles. Its Fig. 4 benchmark had not been seen.

## What was added
- **Open copy found.** papers.py oa says the paper is closed, and there is no arXiv version. The NSF Public Access Repository serves the full 14-page article freely (record https://par.nsf.gov/biblio/10560117, PDF https://par.nsf.gov/servlets/purl/10560117). It is saved as Research/papers/huang2024memristor.pdf and was read in full.
- **Source block for huang2024memristor** (sec. Findings, first subsection):
  - It now says the paper was read in full.
  - The milestone annotations are confirmed from the reference list, so their \unverified wrapper is removed.
  - Six body-text points were added: the device classes; precision (16-64 states are enough for edge inference, against 2,048 in single devices); most macros use binary cells; sneak paths and 1T1R cells; on-chip learning, including the about 100x gain of sign-based backpropagation; the outlook, which asks for low-conductance cells and says a gap remains to commercially ready accelerators.
  - The competing-interests statement is added: Xia and Yang co-founded TetraMem.
- **New subsection "The review's own benchmark: Table 1 and Fig. 4"** (label D2:sec:huangbench):
  - Table D2:tab:huang1 copies 10 rows of the review's Table 1. We added an E_op = 1/eta column with our arithmetic.
  - Six bullets interpret it: the 2.2-718 TOPS/W span, i.e. 455 fJ to 1.4 fJ per operation, a factor of about 330; large chips sit at the low end; how NeuRRAM is listed (7-43 TOPS/W); agreement with the primary papers we opened; the compute-density gap to a 4-nm SRAM macro; the area and energy breakdown read off the radar charts, marked approximate.
  - One labelling slip of the review is flagged: ref. 129 is listed as RRAM but is a spintronic macro.
  - Figure D2:fig:huang4 is the review's Fig. 4, credited "(c) Springer Nature Limited 2024, private study only" in CREDITS.json.
  - A paragraph "What to attribute to [3], and what to the primary papers" closes the subsection.
- **Changes elsewhere in the chapter:**
  - Takeaways bullet 1 is rewritten: the paper was read in full, with its benchmark numbers.
  - Synthesis: NeuRRAM's TOPS/W statement is corrected. Before, it read "EDP instead of TOPS/W". Now it says NeuRRAM uses EDP as its figure of merit, gives TOPS/W only in Extended Data Fig. 12e, and the review lists 7-43 TOPS/W. The Table D2:tab:chips cell changes to match.
  - Synthesis: the outlook paragraph now quotes both the "pivotal transition" of the abstract (no longer \unverified) and the "gap remains" of the outlook. Huang and Jiang agree on edge inference first.
  - ourlab: a new paragraph "Two states, not 16-64". The LRS paragraph now cites the review's call for low-conductance cells.
  - Likely questions: a new Q&A on what reference [3] concludes.
- **notes/D2.json:**
  - summary updated;
  - 5 key_numbers from the review;
  - source marked open_pdf true;
  - figure added;
  - doubts and exam question updated.
- check_chapter.sh D2 prints CHAPTER OK (15 pages). The new pages 1, 3-5 and 12 were rendered and looked at.

## Key result
Huang et al.'s own Table 1 spans 2.2 to 718 TOPS/W peak, which is 455 fJ to 1.4 fJ per operation, over 21 memristive macros and chips. The large multicore chips (IBM PCM, 9.76 and 12.4 TOPS/W) sit at the low end. Its Fig. 4 shows that AD/DA conversion, not the crossbar, takes most of the energy in most macros. So the review supports the chapter's macro-versus-chip message, and it is now quoted from the full text, not from the abstract.

## What could not be done
- The Table 1 rows for works not opened here are the review's compilation and are not checked against their sources: Hung 2023, W.-H. Huang 2023, Xue 2021, Khwa 2022, CHIMERA and the SRAM macros. The chapter says so.
- Fig. 4b gives Yao 2020 as 110.14 TOPS/W. It could not be checked, because Yao 2020 is closed and the chapter has its abstract only.
- The Fig. 4c,d percentages are read off radar charts, so they are approximate.
- The PAR copy's licence is not CC. The figure is for private study only and should not go on public slides without permission.
- Fixed in passing, outside the gap: the R_LRS and current ranges in the ourlab LRS paragraph had been typeset in math mode and printed "0.13 - -0.45". They are now text ranges (0.13-0.45 kOhm).
