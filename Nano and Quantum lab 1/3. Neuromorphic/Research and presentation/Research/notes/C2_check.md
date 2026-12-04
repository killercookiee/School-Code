# C2 check (independent)

Build: check_chapter.sh C2 -> CHAPTER OK (no LaTeX fixes needed).

## References
All 10 bib entries re-fetched with doi2bib.py (9 DOIs, 1 arXiv id 2604.21487): title, first author, year, journal, volume, pages all identical. No entry replaced. \source labels match entries (Bohaichuk label gained volume/page, lost an unverified affiliation list).

## Claims checked against the source (PDF text, Yi also arXiv 1809.07867 incl. supplement)
- Yi: 23 behaviours, 2 devices + 4-5 passive R,C (p.5-6, Fig. 4 caption); ISI median 29.3 us, 82.5 uA, 5-50 uApp noise (Fig. 6, p.7-8); 576 devices, yield 98-100 %, CV 7-13 %, >26.6 M cycles, Ea 0.2 eV, surge above 60 C, "near 67 C", Ge doping 96 C (main text); threshold 0.4-1.3 V; 1300 gates / 11 behaviours; 1.8e14 spikes/J = 5.6 fJ, below 3 um2; 100x faster, 16 % energy of NbO2; Class 1/2 rule 0.35 C1 (main text). Supplement: 24 % for 18x volume, 1.15 fJ, slopes 0.96/0.924, 20 fF ~1 um2, 11-14 uW at 100 MHz, static <10 % above 100-400 MHz, stray 1 nF, coaxial cables, Table with RL 5k/5k, C 5/2 nF, +-1.5 V. All confirmed.
- Yi Fig. 1e: set about 1.25 V at about 0.1 mA, hold about 0.4 V (read from the figure image) -> 0.13 mW ok.
- Bohaichuk: 28.5 ns, 0.68 ms, 36.5 ns, 0.5 MHz vs 0.3 kHz, 1.3 vs 100 pJ, 14 ns, L=5 um W=4 um, ~5 nm VO2, Pd, 3 orders of heated volume, lumped model only changes C_th. Confirmed. NOT in chapter before: pJ values are energy of the pulse delivered to the 50 ohm load, and the same paper has 93 fJ (300 nm device). Added.
- Yuan: 104.8-253.5 kHz (0-0.98 N), 111.2-282.69 kHz (0-1275 lux), 2000 pF, 5 V, 2.9 nJ, 90.33 % (simulated), +-1.35/0.85 V, 1000 cycles, 20 nm PLD. Confirmed. The paper says 2.9 nJ is "lower than" the few-pJ state of the art (a slip); chapter's "above" is the physically right reading, now noted.
- Zhang: 2.05 V, 38 pJ, protective inhibition, power-free piezo. Confirmed.
- Duan: +-0.8/0.6 V, >1e9 cycles, <50/<25 ns, 4x4 network, 83.24 % simulated, Poole-Frenkel statement, XOR. Confirmed.
- Parihar: OU with fluctuating boundary, sigmoid, >10 devices, transistor in series. Confirmed, but "threshold noise dominates, not thermal" was too strong: paper says for the range of thermal noise in their experiments threshold fluctuations account for most of it; thermal noise is estimated, not measured. Fixed (takeaway, source block, synthesis, notes json, QA).
- Oh: 61.4 ns, 199.5 pJ/65 ns, 50 nm gap, 70 nm Al2O3, Ti20/Au30 heater, 5000 cycles, LeNet-5 98.38 % (simulation), CBRAM edge detection. Confirmed.
- Bersano: 40-410 kHz, 18 pJ (memristor energy, voltage integration), 8 uW, 12.41 uW median, 2.5 uW lowest, <430 C PLD, 60 nm, 6 um2, exp/Gauss/Gamma, two coupled oscillators. Confirmed; preprint.
- Pollner: 167 MHz, previous 9 MHz, networks 2 kHz/3 MHz, 30-60 nm gap, V-shaped electrode, Al2O3 substrate, transmission line. Confirmed.
- Schmid 2024: 20 ps, <1.7 V, 15 ps incubation, 1-5 fJ, 100 ps relaxation scale. Confirmed.
- Pickett 2013: paper paywalled, not opened (publisher page needs login). Statements on Joule heating and on Yi "grounding the capacitors" could not be confirmed: wrapped in \unverified.

## Lab link and arithmetic (all redone)
RS > 2.5 V / 0.58 mA = 4.31 kOhm ok. t_c = 10 us ln(3.71/1.21) = 11.2 us, t_d = 0.2913 us ln(2.6735/0.1735) = 0.80 us, f = 83 kHz ok. Thevenin 4 x 31/41 = 3.02 V behind 7.56 kOhm, t_c = 18.6 us, f = 51.5 kHz ok. Re-ran the simulation script: 51.6 kHz, 16.5 nJ, 158.6 pJ at 10 pF, consistent. C V0 (Vset-Vreset) = 10 nJ ok. 1/(0.33+0.12) us = 2.2 MHz ok. All numbers agree with LAB_CONTEXT.

## Changed
1. Takeaway "four orders of magnitude" (1.3 pJ to 2.9 nJ is 3.3 orders) -> "more than three", plus warning that energy definitions differ (Bohaichuk: pulse into 50 ohm; Bersano: memristor energy; Yuan: total supply). Synthesis debate 2 likewise.
2. Parihar wording (above). 3. Pickett unverified. 4. Bohaichuk 93 fJ, affiliation dropped.
5. Yuan "above few-pJ" note. 6. Duan: "800 C-class" was not in Duan; replaced by NbO2 high-temperature IMT with Yi's 800 K.
7. Our V_set drift (2.90 to 2.67 V, one-way over four loops) is not shown to be random threshold noise: reworded in ourlab and QA.
8. "Answer to open point 4" (heated volume needs >333 ns) was presented as a result; it is a hypothesis and conflicts with the ps switching of the same device family (Schmid): marked as possible reading, contact/pulse delivery not excluded. "Thermal tail" for our relaxation marked unverified. Talk sentence reworded (no longer claims the cause is heating and cooling).
9. "comparable to Yuan's 2.9 nJ" -> nJ range, factor 6. 10. Yi Fig. 2 caption current pulse width (few us, up to 10 mA). 11. Own figure: y-axis limit so the V_set label is not cut; CREDITS.json entry added for own_pa_neuron.png.

## Figures
All 4 files exist and are legible (viewed). Yi Fig. 1c-e, 2, 6a-c,e-g match captions; credit lines and CREDITS entries present (CC BY 4.0).

## Still doubtful
- Pickett 2013 details (not opened).
- Why R5C5 does not switch at 9 V/333 ns: unexplained, thermal explanation is hypothesis only.
- Energy per spike figures are not comparable across papers.
- Yi's supplement was read in the arXiv version (v?), may differ slightly from the journal supplement.
- Bersano is an unreviewed preprint. Yuan's 2.9 nJ vs "state of the art" wording is garbled in the source.

## Doubts raised in proofreading

- (C2/C3) C2 gives about 17 nJ per spike, C3 3.9 nJ for the same circuit. Different quantities: 17 nJ is the energy drawn from the supply in C2's own simulation (fixed 31 kOhm HRS model), 3.9 nJ = C(Vset^2-Vreset^2)/2 is the capacitor energy (3.85 nJ confirmed). Numbers kept; C2 takeaway and talk sentence now say "from the supply" (takeaway also names the 3.9 nJ capacitor energy); C3 energy paragraph labels 3.9 nJ as capacitor energy and adds that the supply delivers about 14-17 nJ (C2, C4); C3 talk sentence says "in the capacitor (more from the supply)".
- (C2/C3) Yi endurance written as 26.6 million / 26.6x10^6 / 2.66x10^7. Source (yi2018biological p.4): "> 26.6 million cycles". Same value, notation only: not an error, left.
- (C2/C3) C3 "more than 2.66x10^7 cycles" vs C2 ">26.6 million": same value as the source; not an error, left.
- (C2/C3) Yuan 2.9 nJ vs our 17 nJ "factor 6 lower" (17/2.9 = 5.9, correct). The clause "a different definition of the total" was wrong: Yuan (p.5) compute input voltage x output current, total energy / spike count, i.e. supply energy per spike, the same definition as our 17 nJ. Fixed in C2 to "the same supply-energy definition, but their device sets at 1.35 V".
- (C2/C3) C3 "spread covers seven decades": the plotted benchmark entries (C3_energy_map.py, from Fang 2026 Table 1) run from 0.34 pJ to 20 nJ, log10 = 4.8; the 5.6 fJ and 0.1 pJ lines are reference lines, not entries; Fang gives no decades figure. Fixed to "about five decades (0.34 pJ to 20 nJ)".

Build after the edits: check_chapter.sh printed CHAPTER OK.
