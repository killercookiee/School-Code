# A1 independent check (25 Nov 2026)

Build: check_chapter.sh A1 -> CHAPTER OK (13 pages), pages 1, 9, 11 viewed: no broken tables/overflow.

## References
All 21 bib entries with a DOI (and the 2 arXiv entries) re-fetched with doi2bib.py: title, first author, year, journal, volume, pages all agree. Source labels agree (Luccioni: label says 2024 = FAccT venue, bib is the arXiv 2023 record; fine). Unused entries: levy2021, masanet2020 (harmless).

## Claims checked (source, place)
- IEA: 415 TWh/1.5% 2024, 945 TWh 2030, 2035 range 700-1700, 1/10 of global growth, nearly half of US growth, just under 3%, 30%/yr accelerated servers, almost half of net increase (web: executive summary, Energy demand from AI). 2026 update 485/950 TWh ~3% (IEA exec summary via search snippet; the key-questions page itself did not show the figures: moderately confirmed).
- Koomey: 8% of US 2030 (EPRI), 2% in 2020, 25% of growth, world ~1% (PDF p.12); Dominion >50% peak load by 2033 (p.9); NVIDIA funding (p.2); DeepSeek (p.3); 2010-2018 little growth (p.14); no "20%" claim of world energy anywhere (grep).
- Andrae: 51% worst case (abstract), CT shares 8-14/6-21/8-51% (p.~22), Huawei affiliation. Data-centre 3-13% in 2030 NOT confirmed.
- Sze: 200x/6x, 3000M -> 61M DRAM accesses, 30x for 8-bit fixed vs 32-bit float add (pp.13-14, 21).
- Mehonic: 20 W, 7.9 MW, 317x, 200 TWh, doubling 24 -> 2 months, 10^10 neurons, late 1980s (pp.1-3).
- Azevedo: 86.1+-8.1, 84.6+-9.8, 19% (Crossref abstract). Brown: 175 billion (arXiv abstract). Manual text: 30 W, 175 million, >20% confirmed in the manual (pp.1-3).
- Luccioni: Table 2 means 0.002, 0.047, 2.907 kWh per 1000 inferences (p.6).
- Lezmy: 2%/20%, 40% of signalling ATP, release prob ~0.25. Roadmap: 5-15% (article p.3), 113 pages, time scales micro-seconds to days (p.35). Yi: >1e13 spikes/J, 0.1 pJ, 1.8e14 spikes/J = 5.6 fJ, <3 um^2 (p.9). Schmid: 20 ps, <1.7 V, 15 ps, few fJ, 100s of ps (abstract). Mohseni: VO2 coupled oscillators, Moore's law (p.1). Kudithipudi: 23 authors.
- Arithmetic: 2.79 V x 0.09 mA = 0.25 mW; 20 W / 8.6e10 = 0.23 nW; ratio 1.1e6; 100 V^2/22 kOhm x 30-40 ns = 0.14-0.18 nJ; ratios 3e4 (~1e4) and 1.5e3 (~1e3) to 5.6 fJ and 0.1 pJ: all correct. Lab numbers agree with LAB_CONTEXT.md.

## Changed
- "six orders of magnitude" (7.9 MW vs 20 W) -> factor about 4e5.
- Koomey quote "no evidence" -> "no strong evidence" (actual wording).
- Andrae: removed the apples-to-oranges comparison (all-CT 2020 scenarios vs measured data-centre share), replaced by the authors' own "exorbitant" remark; data-centre 3-13% wrapped in \unverified; same flag added to the figure caption.
- Luccioni: added that the text-generation task produced only 10 new tokens, so 170 J is not a chat answer (takeaway and source block).
- Dennard Q&A: thermal-voltage/leakage mechanism wrapped in \unverified.
- CREDITS.json: entries added for the three own plots.

## Still doubtful
- Andrae data-centre 2030 range 3-13% (also drawn in the share figure).
- IEA 2026 update figures (485/950 TWh): only via search snippet.
- Horowitz, Mead, Leiserson, Schuman, Kudithipudi, Csaba, Dennard: abstracts only (no open PDF); the chapter says so.
- Energy per set event (0.1 nJ) rests on assuming the generator amplitude is entered for a matched load, and on one supervisor trace.

## Doubts raised in proofreading

- Ratio of our ~0.1 nJ set event to the ~4 pJ action potential quoted as "about 25 times" (0.1 nJ / 4 pJ), while the computed range 0.14-0.18 nJ gives 35-45. Real inconsistency: changed to "about 35 to 45 times". The 10^4 ratio to 5.6 fJ (2.5-3.2e4 for the range) is an order-of-magnitude statement: left.
- 7.9 MW digital simulation vs Mehonic's 10^10 neurons (measured 8.6e10): Mehonic's own words are "approximately the same size"; the factor 4e5 is just 7.9 MW / 20 W, and the source note already flags the neuron count. Not an error: left.
