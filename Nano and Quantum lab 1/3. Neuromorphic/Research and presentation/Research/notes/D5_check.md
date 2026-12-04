# D5 independent check (25 Nov 2026)

## Build
check_chapter.sh D5 -> CHAPTER OK (14 pages). Page images checked: no broken table, no overrun, figures legible.

## References (26 .bib entries)
All 23 DOI entries re-fetched with doi2bib.py and compared (title, authors, year, journal, volume, pages): identical, no change. SpiNNaker2 arXiv 2401.04491 title/authors/year match. Hala Point, Akida, Pulsar are hand entries without DOI (company documents); contents confirmed on the pages (Intel newsroom, BrainChip product brief PDF, Innatera press release). \source labels match their entries.

## Claims checked against the source (page/place)
- Merolla 2014 abstract (OpenAlex): 5.4e9 transistors, 4096 cores, 1e6 neurons, 2.56e8 synapses, 63 mW at 400x240, 30 fps. OK. Akopyan abstract: 65 mW OK.
- Davies 2021 p.2-4: "as low as 70 mW" (TrueNorth), "few, if any", "modest if any", analog chips quote, "at least five companies", >100 groups, 131072 neurons/128 cores/128 kB/1024 neurons, Pohoiki 768 chips, 1e8 neurons, "under 300 W". OK.
- Frenkel 2023 Table IV + footnotes p.13: TrueNorth 26 pJ at 0.775 V (20 Hz, 128 synapses), Loihi 23.6 pJ at 0.75 V (pre-silicon, lower bound), SpiNNaker 11.3 nJ incremental, DYNAP-SE 134 fJ / 30 pJ, HICANN-X 0.78 pJ (best-case from 200 mW), Tianjic 1.54 pJ/SOP and 40k neurons/10M synapses (p.17), densities 2.6k / 2.5k, "early stage" quotes, 10 um2 and 1.6 um2 per synapse (p.11). Ratios 1.5x (ODIN) to ~224x (DYNAP) and 2.35x SpiNNaker OK.
- Darwin3 (Europe PMC full text): 2.35e6 neurons, 575 cores, 358.5 mm2, 22 nm, 5.47 pJ at 0.8 V, Table 6 = 14 chips, DYNAP-SE 417 fJ, SpiNNaker2 22 nm 10 pJ, Loihi2 Intel 4/31 mm2/8k per core, synthesis footnote. OK.
- Intel Hala Point page: 1152, 1.15e9, 128e9, 140544 cores, max 2600 W, 20 petaops, >15 TOPS/W, >10x/12x vs Pohoiki, Intel 4, Sandia, 17 April 2024. OK.
- NorthPole abstract: 25x FPS/W, 5x FPS/transistor, 22x latency, 12 nm GPU. OK.
- Furber 2014: 18 ARM968, 96 kB, 128 MB, 1 W/package, 1200 boards, ten cabinets, 75 kW. OK.
- SpiNNaker2 preprint: 152 M4F, 128 kB, >35k chips, ~5e6 PEs. OK.
- BrainScaleS-2: 512 neurons, 4 quadrants of 256x128 (=2^17), 1.000-fold acceleration. OK.
- DYNAP-SE (Moradi): 43.79 mm2, 883 pJ/260 pJ, 6.84 nJ/2.2 nJ, 2.5 ns, 30 %/20 % area. OK.
- Sourikopoulos 2017: 4 fJ, 35 um2, 4 fF, 112 mV, 100 pW, 25 kHz (Table 3), 78.3 fJ/200 um2/50 fF, ATP ~10 pJ. OK.
- Rubino 2021 Table: 16 pJ at 30 Hz 0.8 V, 1 pJ at 2.1 kHz, 883 pJ, 50 pJ. OK. Indiveri 2011: <4 pJ (0.6 um), <10 pJ, 0.35 um Izhikevich, 10^4. OK.
- NeuroBench Table 6 p.12 and text: 79.90/79.64 %, 0.028 vs 0.934 mJ, 84 vs 45 ms, 60.9x, 33.4x, Loihi 2 37.24x power, 4x larger problems at <=10 ms, TABU better at >=10 s. OK.
- Speck (Yao): 0.42 mW, 128x128, 9.5 -> 3.8 mW, 0.70 mW. OK.
- Yi 2018: 23 behaviours, <0.1 pJ and <100 um2, 3 um2, 5.6 fJ. OK.
- Bohaichuk 2019: 100 pJ vs 1.3 pJ, 93 fJ (L = 300 nm, energy into 50 ohm load). OK.
- Yuan 2022: ~2.9 nJ per spike read, calibration resistor OK; capacitor not stated (see changes).
- Christensen 2022: $0.2 bn 2025 -> $22 bn 2035, "thin on the ground", "significant advantage". OK.
- Tianjic abstract (Europe PMC): "just one chip" bicycle. OK.
- Pulsar page: 21 May 2025, 600/400 uW, 100X/500X, RISC-V, CNN/FFT. OK. Akida: pure digital 28 nm, 20 NPCs, M4, up to 300 MHz, 32 devices. OK.
- Arithmetic of the ourlab box redone: 63 nW/neuron, 0.27 mW/63 nW = 4.3e3; 2600 W/1.15e9 = 2.26 uW, ratio 119; 3 uW (Pohoiki); E = 3.85 nJ; 3.85 nJ/4 fJ = 9.6e5; /26 pJ = 148; C = 8e-15/7.7 = 1.04 fF. All correct. Lab numbers (V_set 2.79, V_reset 0.29, 0.27 mW, 2.90 -> 2.67 V, 1 of 5 devices) agree with LAB_CONTEXT.md.

## Changes
1. Schmid 2024: "set under 20 ps" corrected to "20 ps long pulses" (abstract wording), 2 places.
2. Yuan 2022: removed the claim that the 2.9 nJ was obtained with a 2 nF capacitor (the paper does not say; 2000 pF appears only in the tactile example). Text and ourlab box fixed; paper's own explanation added.
3. Frenkel/DYNAP-SE: "incremental value leaves out event broadcast" was wrong (that footnote is for ROLLS); replaced by the paper's explanation (static power, routing in 0.18 um).
4. BrainScaleS-2: synapse array is four 256x128 quadrants, not two 256x256 arrays; text and caption fixed; area statement softened to what the floor plan shows.
5. NeuroBench figure caption: removed "Hala Point is of this kind" and "all in the left box" (not in the source); now restricted to products found here.
6. "SpiNNaker2 is the largest by core count" -> developers' description, conditional.
7. ourlab: "17 nJ from chapter C2" -> 16-17 nJ from C2 and G3a (G3a gives 15.6 nJ).
8. Wrapped in \unverified: Kudithipudi "critical juncture"; Pickett Joule-heating detail; Tianjic "SNN mode"; reason for TrueNorth 63/65/70 mW differences.
9. Typo "puts put"; CREDITS.json entry added for the own plot energy_ladder.png.

## Still doubtful
- Kudithipudi 2025 and Pickett 2013: not opened.
- Hala Point, Akida, Pulsar numbers are company claims.
- Loihi 23.6 pJ is a simulation lower bound; DYNAP-SE 134 fJ vs 417 fJ unresolved; 10 pJ vs 5.6 fJ biology differ by definition.
- The comparison of dc set power per device with per-neuron chip power is only indicative (stated in the chapter).
- The 2.9 nJ of Yuan is the paper's own figure whose comparison sentence ("lower than ... few pJ/spike") is internally odd.

## Doubts raised in proofreading
- VO2 neuron range 0.1 pJ to a few nJ / 0.1-3000 pJ (papers read) against 0.1 pJ-4 nJ in the figure caption ("ours included"): different sets, each stated. Not an error; text left.
- Synthesis (1) "1-30 pJ for ten years in good CMOS chips" against SpiNNaker 11.3 nJ, DYNAP-SE 134 fJ, HICANN-X 0.78 pJ in the table: loose. Added "(custom digital chips; SpiNNaker's software-processed events and some analog-chip values lie outside this range)".
- Our oscillator energy 3.85 / 3.9 nJ against "at least 4 nJ" in the takeaways: 0.5 x 1 nF x (2.79^2 - 0.29^2) = 3.85 nJ, so "at least 4 nJ" was a wrong lower bound. Takeaway changed to "at least about 3.9 nJ (the capacitor energy; more is drawn from the supply)". In the ourlab box the supply energy "16-17 nJ (C2, G3a)" changed to "14-17 nJ (C2, E1, G3a), depending on the model" (C2 17 nJ, G3a 15.6 nJ, E1 14 nJ; confirmed value about 14-15 nJ). The talk sentence's "about 4 nJ" is a rounding and was left.
