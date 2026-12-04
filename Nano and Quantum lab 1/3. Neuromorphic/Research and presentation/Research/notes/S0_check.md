Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# S0 check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/S0_the_story_in_brief.tex` ("The whole story in brief"), synthesis.
Final build: `check_chapter.sh S0` -> CHAPTER OK, 20 pages. The cross-chapter `\ref{ch:..}` show as ?? (expected).
There is one overfull box (17.8 pt), and it is not in the chapter text. It comes from the unbreakable URL of the
`koomey2025electricity` entry in the bibliography, which was copied unchanged from A1.bib, so I left it alone.

## 1. Citations and bibliography
- All 97 `\cite` keys exist in `bib/S0.bib`, and S0.bib has no unused entries.
- I compared every S0.bib entry, whitespace-normalised, with the entry of the same key in the topic-chapter .bib
  files. All are unchanged copies.
- Two keys did not belong to their statement. Both were re-cited:
  - "400 to 1000 W per W" cooling overhead: it cited `toomey2020superconducting`, which does not contain it.
    The 400 W/W is in `toomey2019design` ("a constant factor of about 400 W/W"); "less than 1000 W to cool 1 W"
    is in `schneider2022supermind`. Re-cited to that pair, as F2 does. `toomey2019design` was copied unchanged
    from F2.bib, and `toomey2020superconducting` stays for the 10 aJ.
  - "0.24 us thermal time fitted to VO2 neuristors": it cited `qiu2024reconfigurable`, which does not contain
    it. The value (tau_th = Cth/(Sc+Se) ~ 241 ns) is a model parameter in `zhang2024collective`. Re-cited and
    reworded to "used in simulations of". The orphaned qiu entry was removed from S0.bib.

## 2. Source PDFs opened (papers.py text, full text grepped)
I confirmed the following in the PDFs:
- **maher2024cmos:** 220 K, 80x80x60 nm3, Rs 50 kOhm, CL 11.27 nF. Table 1: 9 oscillators, 11,500 (us), ~2 kHz,
  <=0.75, 180 (uW). Coupling "at least approximately 1 %". >42 % for 9 nodes, up to 75 % (Max-3SAT), stable
  within 25 cycles. Projected 13 uW, <1 us.
- **posa2023interplay:** Tc 66.22 C, 7.2 C lower on cooling, V_set 1.71 V, extrapolation to ~80 C,
  E_gap 565 meV, "only a few VO2 grains".
- **schmid2024picosecond:** 20 ps, <1.7 V, 15 ps incubation, ~5 fJ with ~1 fJ Joule heat, HRS recovered within
  600 ps, 113 GHz UXR oscilloscope. RS = 0.3-1 kOhm with a Femto current amplifier (Methods). Set/reset ~550/250 mV.
- **pollner2026vo:** 167 MHz record, RS > 4500 Ohm, resets 4.4 / 28.8 / 36.4 / 54.4 ns, 2 fF device stray C.
- **yi2018biological:** 7-13 % CV, 98-100 % yield of 576, >26.6 million cycles, 5.6 fJ as the estimated brain
  value.
- **pouget2021basic:** V-V 2.62 / 3.18 A, gap ~0.7 eV.
- **Smaller checks:**
  - sze2017efficient: DRAM 200x.
  - mehonic2022brain: 20 W, 7.9 MW.
  - koomey2025electricity: about 8 % of US electricity in 2030.
  - king2025beyond: 5627 qubits, 12 mK.
  - maher2024highly: <5 % selected; 10 % at "the boundaries of tolerance".
  - kalcheim2020non: ~0.3 K.
  - torok2026memristor: 100-800 Hz.
  - fehervari2024noise: P_conv 1.5 %.
  - peterseim2016optical: 256 +- 4 meV.
  - dutta2021ising: 30 % -> 96 %, "in silico".
  - grimm2020stabilization: 6 GHz, K/2pi 6.7 MHz, ~2.6 photons.
  - reglade2024quantum: >10 s, >490 ns.
  - putterman2025hardware: 1.65 %.
  - agliardi2025mitigating: 80 vs 83 % at 156 qubits.
  - aguirre2024hardware: 70-90 % area, 80-88 % energy.
  - clasun2025coupled: 59 spins, 8.2-10.0 mW.
  - todrisanial2024computing: 1968-node ring-oscillator network.
  - toomey2020superconducting: ~10 aJ.
  - reuer2023realizing: 48 ns.
  - senanian2024microwave: n = 0.3 photons per ~1 us round, >97 %.
  - fang2026recent: 0.34 pJ.
  - bersano2026monolithically: 18 pJ.
  - yuan2022calibratable: 2.9 nJ.
  - sourikopoulos20174: 4 fJ.
  - hamerly2019experimental: >50 vertices.
  - huang2022quantum: up to 40 qubits.
  - davies2021advancing: 131 072.
  - schofield2022decoupling: 85-95 C.
  - kumar2017physical: ~400 K / ~1000 K.
  - qazilbash2007mott: 342.4 K and 360 K.
  - park2013measurement: 65.0 +- 0.1 C.
  - cao2009strain: 1.2 K/kbar.
  - liu2018recent: 5.0 +- 0.8 kJ/mol.
  - shao2018recent: 3-5 orders.
  - mead1990neuromorphic: "factor of 1 billion".
  - wan2022compute: 3 million cells, 85.7 %.
  - legallo202364: 92.81 / 93.67 %.
  - ambrogio2023analog: 12.4 TOPS/W.
  - rao2023thousands: 2048 levels.
  - torok2023quantum: 3-8 Ta atoms.
  - csontos2023picosecond: 20 ps.
  - yao2024spike: 0.42 mW.
  - frenkel2023bottom: "early stage".
  - battistel2023real: 1 us.
  - mouny2023memristor: 4.2 K.
- Without a PDF, checked against the topic chapter and `_consistency.md` only: iea2025energy, azevedo2009equal,
  brown2020language, honjo2021100000, inagaki2016coherent, intel2024halapoint, merolla2014million,
  ethw2024parametron, vonneumann1957nonlinear, dwave2026system, lee2008metal (H2: 0.5 MHz), lee2011fast,
  li2015conductance, lucas2014ising, rnnow2014defining, tindall2026dynamics, goto2019combinatorial,
  chu2022fabrication, chua1976memristive.

## 3. Own measurement (LAB_CONTEXT.md, Lab Report main.tex)
- These agree with LAB_CONTEXT and the report:
  - Task 2: V_set 2.79(9) V, V_reset 0.29(3) V, 52 -> 31 kOhm, four-loop P_set 0.26(2) mW, V_set 2.90 -> 2.67 V.
  - Task 3: T_IMT 60.7 / 58.1 C, 2.7 C hysteresis, 54 kOhm -> 60 Ohm.
  - Task 4: eta 0.98(1), SMD 5.04(6) kOhm; R5C5 51 kOhm, 9 V, 333 ns; 2p2 delay ~30 ns, t50 0.12(3) / 1.05 us.
  - Task 5: RS > 4.3 kOhm.
- Arithmetic re-done:
  - 7.9 MW / 20 W = 4e5.
  - Posa P_set 1.71 V x 40 uA = 68 uW, so ours is 3.9x.
  - 66.9 - 60.7 = 6.2 K.
  - Posa cooling 66.22 - 7.2 = 59.0 C, 0.9 K from our 58.1 C.
  - 1.6 / 0.26 = 6.
  - 0.12 us / 600 ps = 200.
  - (2.79 - 0.29) / (0.67 - 0.092 mA) = 4.33 kOhm.
  - T = 10 us x ln(3.71/1.21) = 11.2 us (89 kHz); with 1.1 nF, 81 kHz.
  - Thevenin 4 V x 31/41 = 3.0 V and 4 V x 52/62 = 3.4 V.
  - 0.5 x 1 nF x (2.79^2 - 0.29^2) = 3.85 nJ.
  - 14 nJ x 60.7 kHz = 0.85 mW.
  - 3.85 nJ / kT(300 K) = 9e11.
  - V_set drift 0.23/2.79 = 8 %.
  - 2p2: (8 V)^2 / 22 k = 2.9 mW and (10 V)^2 / 22 k = 4.5 mW.
- **Corrected, Task 1:** "all lie 10 % above the nominal value" is false for the pulsed value (5.04/4.7 = +7 %).
  Now "7 to 11 % above".
- **Corrected, Task 3, the +32 %:** it said the rise "was gone about 70 minutes later" (B5, based on the 51 kOhm
  Task-4 pre-pulse reading). The report's own table (main.tex l. 322) gives 67 +- 1 kOhm after that pulse, and G2b
  puts the pre-pulse reading ~15 % low and the same-hour low-voltage value at 62 kOhm. It is now stated as an open
  question, with the readings and the contact-change alternative (W3).
- **Added, Task 4:** the report's 67 kOhm after the R5C5 pulse, as a third reading of the missing heating (as the
  G2a and G3a checkers did in their chapters).
- **Corrected, published stacks:** the group's published stacks now also name the epitaxial PLD VO2 on sapphire of
  Pollner 2026, which S0 uses for 167 MHz and 4.5 kOhm (`_consistency.md` §2).
- **Corrected, our stack (after the coordinator's 10:25 correction in `_consistency.md`):** S0 said the electrode metal
  and the substrate of our chip are "not documented". That is wrong. The manual's Fig. I.3.1b (I checked
  `_workstation/manual_fig_I31_device_stack.png`) shows Pt 60 nm on Ti 5 nm, a ~30 nm gap and 50 nm VO2 on SiO2.
  The text now says so, and also what the manual does not state (how the film was made, what lies under the SiO2).

## 4. Results of the re-analysis and simulation chapters (against their checkers' reports)
- **G2a (checked):**
  - Correct as quoted: Rth 60(6) K/mW, 44.3(8) C, 16 K, rms 0.9 vs 5.2 %, Vc > 15 V (fit-free; weak field term
    not excluded), LRS 0.231 V above 1.2 mA, reset at 0.20 mW, tau > 12 us, Ea 0.24(1) eV.
  - Hot-spot factor: changed to "about twice the mean (1.9 from the set power, robust; up to 2.6 in one fitted
    model)", the number the G2a checker says the data fix.
  - "Four silent devices heat 4-8x less": G2a's 12-25 %, which holds only if their film has the same temperature
    coefficient. That condition was added.
- **G3a / G3b / G3c (checked):**
  - Correct as quoted: 53 / 61 / 60 kHz, 45-70 kHz with "lower end may mean no oscillation" (G3c caveat), 3 % ->
    10 %, 6.4 nJ device, 14-16 nJ supply, 9 mA model discharge, 83 K/mW needing twice the set current, 38-44 C,
    96.5 % colouring, 99.9 % -> 6 % Max-cut, 10 % detuning needing C_c >= 10 %, rheobase 92(4) uA, 21-207 kHz,
    no Class-1 onset.
  - Energy per spike: "set entirely by the 1 nF capacitor" contradicts G3a (6.4 nJ in the device) and G3c
    (6.3 nJ = 1.6 E_C). Takeaway, paragraph and table row 11 now give >= 3.85 nJ in C and about 6.3 nJ dissipated.
  - "With t50 = 0.12 us our chip would stop at a few MHz": C1 gives roughly 1-10 MHz for t50 = 0.12-1.05 us.
    Changed to match.
  - Fig. S0:fig:map: S0's caption names colours that G3a's caption does not. I checked them against the plot:
    blue B2-V 0.1 us, orange B2-V 10 us, green/teal B2-T, black analytic. They match.
- **G2b:** its checker's report (`G2b_check.md`, 10:17) appeared during this check. I had first wrapped the G2b
  numbers in `\unverified{}`; once the report confirmed them, I removed the wraps. The report confirms:
  - the chip's parasitic transient (pre-pulse bias of -15 %);
  - t_inc 78(3) ns (independently 76.4 +- 3.1), with 35(6) ns on the flat top;
  - the 2p2 powers of 2.4 / 3.8 mW, all reproduced. S0 now gives these next to its 2.9 / 4.5 mW, which use the
    cold 22 kOhm. The conclusion (R5C5's 1.6 mW was below its neighbour's threshold) holds with either pair;
  - a 12-20 % fall of R5C5 during the pulse against the same-hour low-voltage readings (62-66 kOhm).
  S0 previously said only "the checkers bound any fall to about 10 %" (G3a's comparison against the pre-pulse
  reading). Both references are now given. G2b's caveats were added: the energy before the set (223 vs ~310 pJ)
  depends on the parasitic model, and the holding level is not shown by the data. The intro sentence now names G2b
  among the checked chapters.
- `_consistency.md` read: S0 agrees with every corrected value in it (P_set 0.26-0.27 mW, ~44 C at the set,
  55-60 kHz, Pt/Ti stack per the manual (coordinator correction), D-Wave 12.5 kW, Yi numbers, Maher numbers, brain 5.6 fJ vs pJ).

## 5. Layout
- I looked at pages 1-10 (the text, the takeaways, the 15-row table on p. 9 and both reused figures): no broken
  tables. Pages 11-20 are the bibliography, which I checked through the log only.
- Fixed two rendering faults that my edits had introduced: "0.12 - -1.05 us" (an \SIrange inside math) and "((35 +- 6) ns".

## Still doubtful
- R5C5 during its pulse: a fall of under 10 % against the pre-pulse reading, or 12-20 % against the same-hour
  low-voltage reading. It depends on the reference; either way it was far from the set.
- Whether the +32 % after the thermal cycle relaxed or was a contact change.
- How the film of our chip was made (oxidised V or sputtered) and what lies under its SiO2: the manual does not say.
- The 45 kHz lower end of the oscillator range: it depends on extrapolation, and it could mean no oscillation.
- Every circuit, neuron and network number for R5C5 is a model with an ohmic or clamped LRS, instant switching
  and a 9 mA discharge that was never measured.
- "Best measured Mott neuron 0.34 pJ" is a value from a review table (Fang 2026); the papers define energy per
  spike differently.
- Sources without an open PDF (listed in §2) were checked only against their topic chapters.
