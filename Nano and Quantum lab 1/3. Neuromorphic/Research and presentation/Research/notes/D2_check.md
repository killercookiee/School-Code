# D2 independent check (25 Nov 2026)

Build: check_chapter.sh D2 prints CHAPTER OK (13 pages).

## References (15 DOI entries + 2 arXiv)
Every DOI re-run through doi2bib.py (Crossref): title, volume, pages, year identical to the .bib; the two arXiv entries
(2505.09663, 2501.12644) identical. All \source labels (authors, year, journal) match. sebastian2020memory is in the .bib but not cited (harmless).
Buchel: NeurIPS 2025 confirmed by the PDF footer (39th NeurIPS).

## Claims checked (source place)
- Ambrogio: 35 M PCM, 34 tiles, 512x2048 tiles, 12.4 TOPS/W (chip 4, Fig 6a text), WER 9.258 % vs 7.452 % SW (+1.81, 0.88 from SWeq 8.378), KWS 86.14 % vs 85.88 %, 45 M weights / >140 M PCM / 5 chips (intro/abstract). Added from the paper: system estimate 6.7 TOPS/W; "no explicit digital processing" applies to the RNNT.
- NeuRRAM: 99.0 / 85.7 / 84.7 %, 70 % error cut (abstract); 48 cores, 3 M cells (Fig 1b); 25.34 -> 85.99 % with noise injection (Fig 5 text); 535x EDP projection (Methods); seven non-idealities (Fig 4a text); relaxation within <1 s (Methods); TiN/HfOx/TaOx/TiN, 130 nm; CIFAR error 14.3 % between 13.0 (4 bit) and 15.7 (3 bit) (Fig 1e, viewed).
- Le Gallo (arXiv): 92.81 vs 93.67 %, 16.1-63.1 TOPS, 2.48-9.76 TOPS/W, 4,194,304 weights, FPGA on the board.
- HERMES core: 1.59 TOPS/mm2, 10.5 TOPS/W, 1 GHz, 4 um ADC pitch, 256 ADCs, two cores for MNIST/CIFAR (abstract/text).
- Leroux: 8 Gb KV cache for Mistral 7B, tau = 5 ms (simulated), 65 ns, 6.1 nJ/token/head, speed-up x100 (H100) to x7000 (Jetson), energy x40,000-90,000 (Fig 5 text), abstract two/four orders vs contribution list five/two.
- Buchel: Phi-3-mini, Llama-3.2-1B, <1 % tokens, MATH-500 +4.74 %, noise model from the 64-core chip.
- Jiang: no commercial success, edge niche, TaOx retention >=10 y, endurance >1e7 / 1e12, GST 1e8.
- Abstracts (Europe PMC / web search): Yao (eight 2,048-cell arrays, >96 %, >2 orders), Hung (22 nm, 5.2-15.2 ns, 194.4/15.6 TOPS/W), Rao (2,048 levels, 256x256, commercial foundry), Jung (64x64, 28 nm, 93.23/95.24, 98.86/99.28), Lanza, Mannocci.
- Lab link and arithmetic redone: 25 V^2/22 kOhm = 1.14 mW; x30 ns = 34 pJ; 1/12.4 TOPS/W = 81 fJ; ratio 420; 1/15.6 = 64 fJ; 1.6 mW x 333 ns = 0.53 nJ; 0.2 V / 0.13-0.45 kOhm = 1.5-0.44 mA; Schmid abstract (20 ps, <1.7 V, few fJ) confirmed. All numbers agree with LAB_CONTEXT.md.

## Changed
- t50 = 0.12 us is a half-time, not "return within 0.12 us" (takeaway, ourlab, Q&A).
- "Same attention numbers" ordering: Leroux abstract (latency 2, energy 4) vs contributions (energy 5, latency 2) stated correctly.
- NeuRRAM EDP: body says 1.6-2.3x lower (abstract: "two-times better"); marked as peak values.
- Ambrogio: added 6.7 TOPS/W system value; talk sentence no longer says 12 TOPS/W on "35 million devices" (that is the best single chip; the speech model used five chips).
- HERMES is a single core, takeaway now says "full chips and single cores".
- Retention: "10 years is the target" replaced by what Jiang states (>=10 y reported for TaOx).
- 256 cells of 0.44-1.5 mA = 0.11-0.38 A (was "hundreds of mA").
- "not because of the physics" softened (not shown).
- Huang milestone annotations and "pivotal transition", and the company list for Lanza, wrapped in \unverified{}.
- Leroux tau marked simulated.
- \SIrange rendered as "0.13 - -0.45" in math mode with the shared preamble; replaced by \num--\SI in this chapter.

## Remains doubtful
- Huang review: full text/annotations not readable (paywall, cookie redirect); milestone list and "pivotal transition" unconfirmed.
- Yao, Hung, Rao, Jung, Lanza: abstract only. Lanza company statements unverified.
- Figures: licence lines present for 3 figures with CREDITS.json; own plot has owncredit only.

## Verification of the repair (independent verifier, 25 Nov 2026)

Source used: Research/papers/huang2024memristor.pdf (NSF PAR copy, publisher layout, 14 pages), read in full text (papers.py text --max), Fig. 4 viewed as an image. The earlier doubt "Huang full text not readable" is resolved.

### Confirmed
- Bib entry huang2024memristor identical to a fresh doi2bib.py output for 10.1038/s44287-024-00037-6. No other new references were added.
- Table D2:tab:huang1: all 10 rows (node, capacity, precision, efficiency, review ref. number) match the review's Table 1 cell by cell; review refs 29/47/48/125/88/84/38/30/31/95 are Hung 2021, Hung 2023, W.-H. Huang 2023, Xue 2021, Khwa 2022, Prabhu (CHIMERA), Wan (NeuRRAM), Le Gallo, Ambrogio and Mori (4 nm SRAM). Counts 18 RRAM + 3 PCM + 2 SRAM correct. E_op = 1/eta arithmetic re-done (5.1, 2.4, 4.0, 2.4, 1.4, 455, 23, 102, 81, 11 fJ).
- Footnotes "highest precision achieved" / "peak energy efficiency reported"; SRAM 33.3-49.9 vs PCM 0.4-1.55 TOPS/mm2; "not yet mature enough ... low area efficiency"; "substantial portion of both area and power"; "pressing need"; "pivotal transition"; "still in its early phase"; "2D to 3D"; 2,048 levels / 16-64 states / 4-6 bit; 1T1R "leading choice" and selector demands; on-chip learning "remains a major challenge"; 100x for sign-based backprop vs write-and-verify; low-conductance cells for IR drop; "gap remains ... commercially ready edge AI accelerators"; TetraMem competing interests (Q.X., J.J.Y.); device-class paragraph; milestone annotations (Prezioso 12x12 TiO2, Li 2018 128x64, Lin 2020 first 3D, Rao 2,048 "highest to date"); ref. 129 titled "spintronic".
- Fig. 4 (image): 4b labels 12.4 [31], 251 [48], 9.76 [30], 40 [38], 110.14 [37]; 4c crossbar area share at most about 38 % (14 nm [30]); 4d 28-nm [39] crossbar energy about two-thirds, AD/DA reaching the outer ring for 40 nm [85]. Bracket legend (30, 31, 37, 38) correct.
- NeuRRAM: "EDP as a figure of merit ... rather than TOPS/W", Extended Data Fig. 12c-e, peak values at 100 % utilisation (wan2022compute p. 14). Le Gallo 2.48-9.76 TOPS/W (its Table I), Ambrogio 12.4 TOPS/W: agree with Table 1.
- Author overlap: Meng-Fan Chang is an author of hung2021four; Abu Sebastian of legallo202364 and khaddamaljameh2022hermes.
- Lab numbers in the reformatted LRS paragraph recomputed from task_2_switch_sweep_r5c5.txt (I > 0.6 mA): V 0.229-0.302 V, I 0.67-1.74 mA, R 133-452 Ohm = 0.13-0.45 kOhm, as LAB_CONTEXT.md. 0.2 V / 0.13-0.45 kOhm = 1.5-0.44 mA.
- Figure credit "(c) Springer Nature Limited 2024, private study only" in caption and CREDITS.json; slide_worthy false in D2.json.

### Corrected
1. Headline span 2.2-718 TOPS/W: the 718 (Khwa 2022, review ref. 88) contradicts the title of that paper in the review's own reference list ("20.5-65.0 TOPS/W", also so cited by Le Gallo 2023), and the Xue 2021 row (417.96) exceeds its title's 195.7 TOPS/W. Now marked "as printed" with an asterisk in the table and a caveat in takeaway 1, the benchmark bullet, the Synthesis and the Q&A; conservative top 416.5 TOPS/W (Hung 2023, 2.4 fJ, span about 190); safe wording "from a few to a few hundred TOPS/W". D2.json summary, key_number and exam answer updated.
2. "Large multicore chips sit near 10 TOPS/W" (new Q&A) and "full chips ... stay near 10 TOPS/W" (takeaway 4) were contradicted by the review's own Fig. 4b (W.-H. Huang 2023, about 1.7e7 cells, 251 TOPS/W; Yao 2020 110.14). Narrowed to IBM's analogue-weight PCM chips, with the 251 TOPS/W processor named as unchecked.
3. "High values belong to single macros at low precision" was an inference: now "mostly to single macros, in the case we could check (Hung 2021) at their lowest precision".
4. "Agree with the primary papers" now says Hung 2021 was abstract only and only efficiency values were compared.
5. ourlab "keeps neither [state] without bias" was wrong (the HRS is the zero-bias state): now "only the HRS survives, so it cannot even store the one bit of a binary cell".
6. Multibit input encoding: the review gives parallel subarrays as well as time sequences; both now named.

check_chapter.sh D2: CHAPTER OK (15 pages). Pages 1, 4, 5 and 13 rendered and read; table, asterisks and Fig. 4 render cleanly.

### Still doubtful
- Which of 718 / 65.0 (Khwa) and 417.96 / 195.7 (Xue) is right: the ISSCC papers are closed; possibly the table uses a different normalisation. Not resolvable from open sources here.
- Table 1 rows of unopened works (Hung 2023, W.-H. Huang 2023, Xue, Khwa, CHIMERA, SRAM) and Fig. 4b's 251 and 110.14 TOPS/W remain the review's numbers.
- Fig. 4c,d shares are read off radar charts (approximate).

## Doubts raised in proofreading
- Khwa 2022 718 TOPS/W and Xue 2021 417.96 TOPS/W: the chapter already marks both as printed values that contradict the cited titles (20.5-65.0 and 195.7 TOPS/W, confirmed in the review's reference list, ref. 88). Not a new error; text left.
- Khwa 2022 as "PCM, 40 nm" / "40 nm PCM macro": the review's reference 88 is titled "A 40-nm, 2M-cell, 8b-precision, hybrid SLC-MLC PCM computing-in-memory macro". Consistent with the source; text left.
- Hung's macro 64 fJ at 8 bit against 5.1 fJ in Table 1: 1/15.6 TOPS/W = 64 fJ (8-bit mode), 1/194.4 TOPS/W = 5.1 fJ (binary, best end). Different operating modes, both stated; text left.
