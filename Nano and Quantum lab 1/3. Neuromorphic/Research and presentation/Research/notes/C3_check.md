# C3 independent check (25 Nov 2026)

Build: check_chapter.sh C3 (run with zsh) prints CHAPTER OK, 13 pages. No LaTeX errors.

## References (10 entries)
Every DOI re-run through doi2bib.py: title, first author, year, journal, volume, number, pages all identical to the .bib
(liu2023artificial, kumar2022dynamical, yi2018biological, schmid2024picosecond, duan2020spiking, delvalle2020caloritronics,
zhang2020artificial, woo2022probabilistic, fang2026recent, wang2025memristor). No entry replaced. \source labels match the entries.

## Claims checked against the source (page found by text search of the local PDF)
1. Liu: CMOS neuron "tens of transistors" (Introduction, p.1). OK.
2. Liu: biology "tens to hundreds of femtojoule", picowatt resting; oscillators "exceed microwatt" (Sect. 4, p.25). OK.
3. Liu: all hardware SNNs "single layer of fewer than ten neurons" (Sect. 2.2/4). OK.
4. Liu Table 2: VO2 0.7 V/0.1 mA/0.05 MHz and 2 V/0.05 mA/0.12 MHz; NbO2 0.4-3.5 MHz; TaS2 0.6-2 MHz; TaOx 250 MHz; MTJ >10 000 MHz; swing ratio 2 %-80 %. OK.
5. Liu Table 3: 20 rows, 5 Hz to 1 GHz; VO2 0.75 V, 20 mA, 10 MHz; NbO2 1.3 V, 0.8 mA, 1 MHz; GST is IF. OK.
6. Liu: stochastic VO2 network "up to 25 %" (p.7-8); 250 oscillation cycles annealing; four-oscillator graph colouring (Fig. 7); eight-node Ising with second-harmonic injection locking (Fig. 8); coupling resistive in phase, capacitive antiphase; tau vs delta t0; quadratic interconnects; "tens to hundreds of millivolt". OK.
7. Yi 2018: yield >98 %, CoV 7-13 %, >26.6 million cycles, 50-600 nm, 23 behaviours, 0.2-0.3 V rest, <0.1 pJ and <100 um2 target, 5.6 fJ below 3 um2 in SPICE, "near 67 C". All OK.
8. Schmid 2024: 20 ps pulses, <1.7 V, 15 ps incubation, ~5 fJ, set/reset ~550/250 mV, R_LRS 1e2-1e3, C = 2 fF, HRS restored within 600 ps. OK. Detail the chapter lacked: of the 5 fJ, about 4 fJ is capacitive charging (CU^2/2), Joule heat ~1 fJ.
9. del Valle 2020: 50 nm gap, 70 nm Al2O3, 10-100 ns warm-up, 315 K, 0.87/0.92 V, 12.5 mA heater. OK.
10. Fang 2026 Table 1 (read the figure): 0.34 pJ/450 kHz VO2 row, 37 fJ AFeFET, PCM 5 pJ/1e12, OTS ~nJ, 5.6 fJ (sim) row with ref [53] = a NbOx dropout paper (confirmed in reference list). OK.
11. Kumar 2022: 23 functions from the Yi circuit; fourth order; locally active volatile memristors can oscillate; Fig. 3 gives first order = Joule-heating volatile switch. OK.
12. Arithmetic of the ourlab box redone: P_set = 0.251 mW; V_LRS = 0.117 V; V_inf = 3.02 V; tau = 7.6 us; t_ch = 18.8 us (R_HRS 52k: 14.2 us); f = 52-69 kHz; E = 3.85 nJ (ratio 1.1e4 to 0.34 pJ); 2 fF case 7.8 fJ. All correct. Values agree with LAB_CONTEXT (2.79, 0.29, 0.09 mA, 0.27 mW, 31/52 kOhm, 4.3 kOhm design, 100 kHz).

## Changed
- Takeaway 5 and "Where VO2 sits": claimed VO2 is the only material with oscillator, LIF and HH neurons. The chapter's own table and Liu (Pickett 2013, NbO2 HH) contradict this. Now: VO2 and NbO2; VO2 alone with optimisation networks.
- Fig. 2 caption (del Valle) and text: "0.92 V switches after a delay / incubation time shrinks with overdrive" is not in the figure (switching is at the pulse start). Corrected.
- Ourlab, 333 ns pulse: the inference "just below threshold a 1 us pulse does not switch, so no switch = incubation time" was a non sequitur (0.87 V is simply below threshold). Rewritten; the real reason is marked unverified.
- Kumar: "most HH behaviour from a third-order system" -> Kumar says all 23 could in principle.
- "VO2 switches near room temperature" (physicist objection, T_IMT ~ 67 C) corrected.
- Schmid thermal time "hundreds of ps" -> ~100 ps to 0.6 ns; del Valle "100 ns" -> 10-100 ns.
- The 2 fF energy comparison (8 fJ vs 5 fJ) now says Schmid's devices set at ~0.55 V, not 2.79 V: order-of-magnitude only.
- Wang 2025 numbers (6.9 nJ, 4 nJ, 1 mJ, Loihi/TrueNorth pJ) could not be verified (MDPI/PMC refuse scripts, only abstract reachable): wrapped in \unverified; two statements that rested only on it re-pointed to Liu or removed.
- Table: NbO2 "Poole-Frenkel + heat" not in Liu: \unverified. "Pearson-Anson" name: not used by Liu, stated so.

## Figures
All four files exist and are legible; credits and CREDITS.json entries present. Liu Fig. 1 crop keeps a sliver of the original caption at the bottom (not edited: CC BY-NC-ND forbids modification). del Valle Fig. 2 crop clips the lower axis label and right axis title of panel d (cosmetic). Energy plot data re-read against Fang Table 1: all points match.

## Still doubtful
- Wang 2025 numbers; Poole-Frenkel entry; why our devices did not switch under pulses (open question, not answered by sources).
- Fang table mixes energy and power columns and its own summary (thresholds 0.4-1.3 V) conflicts with its 3.4 V VO2 row.
- Liu's affiliation list (CMU) not checked.

## Doubts raised in proofreading

- (C2/C3) C2 gives about 17 nJ per spike, C3 3.9 nJ for the same circuit. Different quantities: 17 nJ is the energy drawn from the supply in C2's own simulation (fixed 31 kOhm HRS model), 3.9 nJ = C(Vset^2-Vreset^2)/2 is the capacitor energy (3.85 nJ confirmed). Numbers kept; C2 takeaway and talk sentence now say "from the supply" (takeaway also names the 3.9 nJ capacitor energy); C3 energy paragraph labels 3.9 nJ as capacitor energy and adds that the supply delivers about 14-17 nJ (C2, C4); C3 talk sentence says "in the capacitor (more from the supply)".
- (C2/C3) Yi endurance written as 26.6 million / 26.6x10^6 / 2.66x10^7. Source (yi2018biological p.4): "> 26.6 million cycles". Same value, notation only: not an error, left.
- (C2/C3) C3 "more than 2.66x10^7 cycles" vs C2 ">26.6 million": same value as the source; not an error, left.
- (C2/C3) Yuan 2.9 nJ vs our 17 nJ "factor 6 lower" (17/2.9 = 5.9, correct). The clause "a different definition of the total" was wrong: Yuan (p.5) compute input voltage x output current, total energy / spike count, i.e. supply energy per spike, the same definition as our 17 nJ. Fixed in C2 to "the same supply-energy definition, but their device sets at 1.35 V".
- (C2/C3) C3 "spread covers seven decades": the plotted benchmark entries (C3_energy_map.py, from Fang 2026 Table 1) run from 0.34 pJ to 20 nJ, log10 = 4.8; the 5.6 fJ and 0.1 pJ lines are reference lines, not entries; Fang gives no decades figure. Fixed to "about five decades (0.34 pJ to 20 nJ)".

Build after the edits: check_chapter.sh printed CHAPTER OK.
