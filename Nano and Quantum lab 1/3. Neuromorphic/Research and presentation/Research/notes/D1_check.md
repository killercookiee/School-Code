# D1 independent check (25 Nov 2026)

## Build
check_chapter.sh D1: CHAPTER OK (before and after the edits). Built PDF (14 pages incl. bibliography) viewed: no broken tables, no overflow, no empty boxes.

## References (17 entries)
doi2bib.py run on every DOI; title, first author, year, journal, volume, pages identical to the .bib entries for all 17. No paper missing. All \source labels (authors, year, journal) match their entries. li2017analogue is in the .bib but never cited (harmless).

## Claims checked (source, place)
Aguirre 2024 (local PDF): ADC formula, 8 bit / 13 bit for N=256 (p.15; 256 -> 8, 31*256 -> 12.95 -> 13); 70-90 % area, 80-88 % energy, 4x power per bit, 25 % area (p.15); >1 TB/cm2 and <10 fJ/op (p.3); O(n^2) VMM (p.9); 13 64x64 or 4 256x256 arrays for 784 inputs (p.7); "immature technology"; flash ADC ~10 ns, >=8 bit for ResNet-50 (p.15); 4 resistors + 5 capacitors per cell, 130 nm CMOS, dual-side connection (p.29); Table 5 values ~91 %, 91.7 %, 92/82.3 % (p.27; note: the 82.3 % network is 14x14 MNIST, not 8x8); 31 authors, 40 pages, Lanza corresponding, IBM Zurich; github path.
Wan 2022 (local): 99.0/85.7/84.7 %, 70 %, 48 cores, 3 M cells, 130 nm, 4-bit-weight comparability, software emulation overestimates (abstract, p.2).
Ambrogio 2023 (local): 35 M PCM, 34 tiles, 12.4 TOPS/W, 9.258 vs 7.452 % WER, 6.704 TOPS/W, 546.6 samples/s/W at 3.57 W, 14x, 5.4 bit = 42 levels, >45 M weights on >140 M PCM, five chips.
Le Gallo 2023 (local arXiv): 64 x 256x256 cores, 63.1 TOPS, 9.76 TOPS/W, 92.81 vs 93.67 % (ResNet-9, CIFAR-10), >15x throughput per area.
Rao 2023 (open Research Square preprint): 2048 levels, 50-4144 uS, 2 uS, all reads within 1 uS at 0.2 V, 6-bit on-chip = 64 levels, RTN/denoising.
Yao 2020, Ambrogio 2018, Prezioso 2015, Rasch 2023, Zhang 2023, Lanza 2022, Song 2024 (abstracts via Europe PMC / Crossref / OpenAlex): all statements in the chapter match the abstracts, except those listed below.
Molnar 2026 (local): Ta/Ta2O5/Pt, 1 kOhm series, triangle 1.8 V at 1 Hz, 30 nm gap, Au/VO2/Au, 90 volatile memristors reference, scale bars 50 um and 1 um.
Schmid 2024, Csontos 2023 (local): 20 ps, <1.7 V, 15 ps incubation, a few fJ, 100s of ps; Ta2O5 20 ps pulses, thermal diffusion in reset.

## Changed
- Rao: the open preprint names the stack (Pt bottom, Ti/Ta top, HfO2/Al2O3 bilayer); chapter said it was unnamed. Text and table row corrected. "cycled over 10^6 times" is not in the preprint: wrapped in \unverified.
- Song 2024: PDE example and "error below 1e-15" not in abstract, news or accepted-manuscript page: wrapped in \unverified (text and table).
- Wan 2022: "EDP twice as good" was wrong; the abstract says energy efficiency two times better, the text says 1.6 to 2.3 times lower EDP. Fixed.
- Wang 2018: "integration time set by Ag migration or capacitance" and "drift" synapses not confirmed: first wrapped in \unverified, "drift" removed.
- Molnar 2018: only a one-sentence abstract was readable (RSC blocks scripts); the 50 Ohm / sub-ns details are \unverified.
- Rasch: "IBM open toolkit" wrapped in \unverified.
- Aguirre: "retention is a basic requirement" and "retention ... discussed in the text" were not supported (retention appears only for flash); replaced by "stable, non-volatile states" definition and an honest remark. Takeaway "warn against" softened to what the paper says (most studies measured one/few devices and simulated the network).
- Lab link: the t50 = 0.12 us belongs to supervisor's device 2p2, not R5C5; wording fixed in takeaway and ourlab box.
- Oscillator energy: 3.8 nJ / 7.7 fJ = 5e5, so "six orders" changed to "about 5e5 times, nearly six orders".
- Figure own_adc_bits: removed the unsourced label "typical on-chip ADC" (now "8 bit"), regenerated.

## Lab arithmetic redone (all correct)
ln(41.8/19.9)/22 K = 3.4 %/K; 71.5/54.3 = 1.32; 0.04 V^2 x 10 ns / 52 kOhm = 7.7 fJ; (2.79-0.29)/(0.67-0.09) mA = 4.3 kOhm; RC = 10 us -> ~100 kHz; 0.5 nF*(2.79^2-0.29^2) = 3.85 nJ. Values agree with LAB_CONTEXT.md.

## Figures
All five files exist, are legible and show what the captions say (Fig 18 colour map reaches ~0.6 top right in the single-side case); credits and CREDITS.json entries present (own plot has an \owncredit).

## Still doubtful
- Song 2024 PDE/1e-15; Rao 10^6 cycles; Wang 2018 mechanism; Molnar 2018 50 Ohm matching; Rasch toolkit (all marked \unverified).
- Yao 2020, Prezioso, Ambrogio 2018, Wang 2018 checked at abstract level only (paywalled).
- The read-energy estimate (7.7 fJ) ignores the 10 ns settling and the LRS volatility; it is an order-of-magnitude illustration. The 3.4 %/K comparison with "3-7 % per level" is a rough argument, not from a source.
- Le Gallo numbers are from the arXiv version.

## Doubts raised in proofreading
- Takeaway ADC bits (13 bit for 5-bit weights, N = 256, binary inputs): recomputed ceil(log2(1 x 31 x 256)) = ceil(12.95) = 13, and 8 bit for binary weights. Not an error; text left.
