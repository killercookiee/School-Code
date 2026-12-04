# H2 check (independent)

Build: check_chapter.sh H2 prints CHAPTER OK (13 pages with bibliography); built PDF pages 2, 8-11 viewed, no broken table/box.

## References
All 40 DOI entries re-fetched with doi2bib.py and compared field by field (title, year, journal, volume, number, pages): no difference. Author lists of Yi 2018, Yao 2020, Pollner 2026 inspected by eye: correct. arXiv 1601.06246 (Pergament) matches. Hand-made entries (Hebb, Minsky, Mead book, von Neumann patent, Nobel background, Intel, Sandia): von Neumann patent (filed 28 Apr 1954, granted 3 Dec 1957, IBM) confirmed on Google Patents; Intel and Sandia pages confirmed. Nothing removed. widrow1960adaptive is in the .bib but not cited (harmless).

## Claims checked against the source (place)
1 Mead: 1e-7 J/op chip, 1e-5 box, 1e-9 ultimate silicon, brain 1e16 ops/s, few W, "factor of 1 billion" - p. 1629 (read on page image).
2 Yi: yield >98 %, CoV <13 % (7-13 %, 50-600 nm), >26.6 million cycles, 23 behaviours, VO2 100x faster / 16 % energy (simulation) - p. 4-5, 9; "same dimensionality as HH" p. 4; Fig. 1e thresholds ~1.25/0.38 V.
3 Schmid: 20 ps, <1.7 V, 15 ps incubation, few fJ, earlier >=300 ps and >=100 fJ - p. 1, 4, 7.
4 Pollner: 167 MHz, >order of magnitude, ~30 nm gap, V-shaped electrode, 100 MHz limit from set/reset times - p. 1, 2, 9.
5 Kim 2010: up to 1 MHz (0.525 MHz in Fig. 2), percolative MIT, ETRI + Basov - p. 1-4. Lee 2008 abstract (Crossref): >0.5 MHz. Taketa 1975 abstract: rectangular pulse waveform, depends on ambient T.
6 Pergament: Tt = 340 K, 1e5 within 0.1 K, hysteresis ~2 K, S-shaped I-V, load line - p. 3, 1-2. Shao: "first reported by Morin in 1959" p. 1. Posa 2023: T ~ 68 C p. 1.
7 Maher: up to nine VO2 oscillators, SHIL, <25 cycles - abstract, p. 9.
8 Merolla abstract (OpenAlex): 5.4e9 transistors, 4096 cores, 1e6 neurons, 256e6 synapses, 63 mW, 400x240 at 30 fps.
9 Yao abstract (Europe PMC): eight 2,048-cell arrays, five-layer CNN, >96 % MNIST, >2 orders of magnitude over GPU.
10 Prezioso (arXiv 1412.0611): single-layer perceptron, 3x3 images, 3 classes.
11 Wan p. 1: 99.0 / 85.7 / 84.7 %, 2x better energy efficiency. Modha abstract: 25x FPS/W, 22x lower latency, 12 nm GPU.
12 Davies 2021 p. 3: 131 072 neurons, 128 cores. Hala Point (Intel press release, Sandia): 1152 chips, 1.15e9 neurons, 128e9 synapses, 140 544 cores, 2600 W, 20 petaops, >15 TOPS/W, Intel 4; Sandia received 1 Feb 2024, "biggest brain-based computing system".
13 Pickett 2013 abstract (Europe PMC): two nanoscale Mott memristors, Joule heating, all-or-nothing spiking with signal gain. Material not named there.
14 Nobel background: launch pad, Hebb, hiatus, reinvented, Weiss field, Boltzmann machine 1983-85, Hebb rule/energy with threshold zero (p. 4-8). Todri-Sanial Fig. 2: von Neumann 1954, Goto 1959. Mehonic p. 3: neuromorphic coined late 1980s by Mead.
15 Krizhevsky p. 1, 7. Strukov abstract (Semantic Scholar): Chua "fourth fundamental element".

## Changed
- Krizhevsky: 60 M parameters / 650 000 neurons belong to the ILSVRC-2010 model; the 15.3 % win was an ensemble variant. Rewritten.
- Rosenblatt date note: the Nobel text cites Rosenblatt's 1962 book, not a 1957 report.
- Pollner devices: sapphire substrate, Au electrodes (also Schmid: Au/Ti on Al2O3, VO2 40 nm on V2O5) - not "our type" (SiO2/Si, Pt/Ti); takeaway, source block and ourlab text corrected.
- Pickett: "niobium oxide" for the 2013 paper was not in any text read; the takeaway no longer states it, the caution box wraps it in \unverified (Yi only names NbO2 for Pickett and Williams 2012).
- Physics: McCulloch-Pitts is a threshold neuron, not integrate-and-fire; synthesis sentence corrected. Hopfield energy: thresholds set to zero stated.
- Oscillator estimate (100 kHz) is 5-10x BELOW the 2008-2010 values, not "where the field was"; "discrete parts" replaced by what Kim/Lee state; "Hence the factor" (causal) replaced by a plain ratio; \SIrange typo fixed.

## Lab link and arithmetic
9 V, 51 kOhm: V^2/R = 1.6 mW; x 333 ns = 0.53 nJ; /5 fJ = 1.1e5 (ok); 9/2.79 = 3.2x; 1.6/0.27 = 5.9x; 340 K = 66.9 C; 2026-1959 = 67, 2026-1962 = 64; RS=10 kOhm, C=1 nF gives RC = 10 us, ~100 kHz order (estimate, as in LAB_CONTEXT). All agree with LAB_CONTEXT.md.

## Doubtful
- Mead's own numbers are internally loose: 1e16 synapses x ~10 /s would be 1e17; the printed "10^6 J" per brain operation lacks the minus sign. Quote his figures as his estimate only.
- Pickett 2013: material of the devices, and the text itself, not read (paywalled).
- Lee 2008, Taketa 1975, Rosenblatt, Maass, Nagumo, Hodgkin, McCulloch-Pitts, Rumelhart: only abstract/bibliographic record or secondary source (as the chapter says).
- Table row "2018 Loihi / 2018 VO2 neuron" and "1.15e9 neurons" are vendor or simulation-level figures.
- Comparing the failed 0.53 nJ pulse with Schmid's fJ is order-of-magnitude only: different devices, substrate, electrodes, and Schmid's energy is for a set device in the kOhm range.
