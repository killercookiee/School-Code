> **CORRECTION by the coordinator (25 Nov, 10:25).** One finding of this file is WRONG: it says the lab manual names
> no electrode metal and that the stack and substrate of our chip are "not documented". The manual's Figure I.3.1b
> (page 4; crop in `_workstation/manual_fig_I31_device_stack.png`) shows the "schematic material structure of the
> investigated memristors": Pt (60 nm) on Ti (5 nm) electrodes, gap about 30 nm, VO2 50 nm, on SiO2, and an SEM
> image with the electrodes labelled Pt. So LAB_CONTEXT.md was right (it is now also more precise). Not stated in
> the manual: how the film was made, what lies under the SiO2, the age of the chip. Chapters that this pass changed
> to "not documented" are being corrected. Everything else in this file stands.

# Cross-chapter consistency check (consistency editor, 25 Nov 2026)

Method: all `key_numbers` of the 40 notes files were dumped and compared; the chapter sources were grepped
for every quantity that appears in two or more chapters; each disagreement was settled in the source PDF
(`Research/papers/<key>.pdf`, text extracted with pymupdf) or, for our own numbers, against
`_workstation/LAB_CONTEXT.md`. Edits are minimal (numbers or a few words), each chapter rebuilt with
`check_chapter.sh` afterwards. Chapters without a checker's report at the time (G2a, G2b, G3c) were
checked last and only read, see the end.

Legend for "changed": **edit** = chapter text changed; **none** = consistent or a genuine source
difference already stated in the chapters.

## 1. Our device and set-up (must equal LAB_CONTEXT.md)

| Quantity | Chapters | Values found | Correct value | Source / place | Changed |
|---|---|---|---|---|---|
| V_set, V_reset (R5C5) | A3, B1, C1-C5, D5, E1-E5, F2, F6, G1, G3a-c, H1 ... | 2.79 / 0.29 V everywhere (G3a 2.74/0.28 V is its model output, labelled) | 2.79 +- 0.09 V / 0.29 +- 0.03 V | LAB_CONTEXT Task 2 | none |
| V_set drift | C4, E3, E4, F3, G3c, H1 | 2.90 -> 2.67 V, 0.23 V, 8 % | 2.90 -> 2.67 V | LAB_CONTEXT | none |
| P_set (R5C5) | A1, A2, B3, B6, B7, D5, G2a, G3a, ... | 0.27 mW (most); 0.25 mW (A1 arithmetic, B6, B7 check); 0.26 mW (B3, G3a, G2a four-loop mean 0.258 +- 0.018) | 0.27 mW (LAB_CONTEXT, first loop; 2.79 V x 0.09 mA rounded gives 0.25); four-loop mean 0.26 +- 0.02 mW (G2a) | LAB_CONTEXT Task 2 and 09:40 addendum | **edit B6** (table cell and text 0.25 -> 0.27 mW, R_th 1.5e5 -> 1.4e5 K/W); others none (0.25-0.27 within rounding) |
| T_IMT heating / cooling, hysteresis | B1, B2, B6, E5, F2, G1, G3a, R5 ... | 60.7 / 58.1 C, 2.7 C everywhere; G3a table 60.5 C / 2.8 K (its sigmoid fit); G1 also 61.7/58.3 (max slope), 59.4 (centre) | 60.7 / 58.1 C, 2.7 C at the 1 kOhm crossing | LAB_CONTEXT Task 3 | **edit G3a** (comparison-table cell 60.5 C / 2.8 K -> 60.7 C / 2.7 K; the fit values stay in its text) |
| Equivalent temperature of the HRS at the set point (31 kOhm on the R(T) curve) | B2, B3, B6 (x2), B7, E2, E5, G2a, G3a | 45-50 C (B2, B6 x2, B7, E2, E5: the old LAB_CONTEXT wording); 43-44 C (B3); 44.3 +- 0.8 C (G2a); 38-43 C (G3a, scaled/unscaled) | about 44 C | LAB_CONTEXT open point 3 (updated) and addendum (G2a 44.3 +- 0.8 C); B3 checked 43-44 C. The lab report (main.tex) does not contain 45-50 C; it came from the first version of LAB_CONTEXT | **edit B2, B6 (x2), B7, E2, E5, R5 (x2)**; **edit B3** (its "the lab report's estimate of 45-50 C" reattributed to the earlier open-point estimate). B2: dependent R_th 84 -> 71 K/mW and dT 0.8 -> 0.6 K recomputed. S4 (synthesis chapter, not a topic chapter) quotes 45-50 C as the earlier value and corrects it: left |
| R(T) values | A2, B1, D1, E1, E5, F4, G1, G2a, E4 | 54 kOhm -> 60 Ohm; 41.8 kOhm (33 C), 19.9 kOhm (55 C); 54.3 -> 71.5 kOhm | same | LAB_CONTEXT Task 3 | none |
| HRS at low bias / at set; LRS | many | 52 -> 31 kOhm; R_LRS 0.13-0.45 kOhm; I_reset 0.67 mA | same | LAB_CONTEXT Task 2 | none |
| Series resistor RS (DC) | B2, B5, B6, A2, C1, G1, G3a | 2.17 kOhm everywhere | 2.170 kOhm | LAB_CONTEXT set-up | none |
| Oscillation criterion RS_min | B6, C1, C2, D1, A2, A3, C5, E1, E3, F3, G1, G3a, H1 | 4.3 kOhm everywhere | 4.3 kOhm | LAB_CONTEXT Task 5 | none |
| Pulse on R5C5 | A2, B4, B8, D2, G2a, H2 | 9 V, 333 ns, 51 kOhm, 1.6 mW, 5.9-6.3 x P_set | 9 V, 333 ns, ~1.6 mW, ~6x P_set | LAB_CONTEXT Task 4 | none |
| Device 2p2 (supervisor) | A1, B4, C1, D2 | 5 V entered ~ 10 V on 22 kOhm, set <= 10 ns after ~30 ns | same | LAB_CONTEXT Task 4 | none |
| t50 relaxation | B6, D3, D4, E4, F3, F5, G2b, G3c | 0.12 (+-0.03) us up to 0.95 V readout, 1.05 us at 2.0 V; G2b also "t50 = 0.10 us at zero readout" in its comparison table | 0.12 +- 0.03 us / 1.05 us | LAB_CONTEXT Task 4 | none (G2b's 0.10 us is its own extrapolation, chapter not yet checked, left alone) |
| Fastest set/reset of "ours" | B6 table | <= 10 ns / t50 = 0.12 us under "Ours (R5C5)" | these are device 2p2 values (R5C5 never switched under pulses) | LAB_CONTEXT Task 4 | **edit B6** (cell labelled 2p2) |
| R(T) ramp rate | B1, B2, G1 | 5.3 / 4.8 K/min (B1, G1: fit over 35-60 C); 6.0 / 3.5 C/min (B2: near the transition) | both correct for their windows; "twice the recommended rate" (LAB_CONTEXT) | own analyses of the task-3 file | none (each chapter states its window) |
| DC set-up | G1, G3a, G3c, R5 | myDAQ 16 bit, 2 mA output limit, RS 2.17 kOhm, 50 mV steps, PT-1000 beside the chip, two-wire | same | LAB_CONTEXT set-up; ni2019mydaq | none |
| Pulsed set-up | B4, D4, E4, F2, G1, R5 | AWG 30 MSa/s = 33 ns per sample, scope 10 ns per point, 50 Ohm terminated | same; G1 and R5 add that the OWON XDS3102A has only 1 MOhm || 15 pF inputs, so the 50 Ohm must be external feed-through terminators (the manual says a shunt on a T-piece) | LAB_CONTEXT; owon2023xds3000 | none (a nuance of LAB_CONTEXT, not a contradiction) |
| Probe throughput, SMD | G2b, R5 | eta = 0.983(3), 0.98; 5.04(7) kOhm | 0.98 +- 0.01; 5.04 +- 0.06 kOhm | LAB_CONTEXT Task 4 | none |
| Task-5 oscillator frequency (RS 10 kOhm, C 1 nF, V0 4 V) | A3 61, C1 54 (50-89), C2 51, C3 50-70, C4 61, C5 ~60, E1 50-69, E2 61 (52-67), G3a 53 (45-60), G3b 60.5, G3c 60 (45-70) kHz; ideal formula 89 kHz / 11.2 us (B6, G1, H1, G3b, G3c, C1); F3 uses 100 kHz | 55-60 kHz with HRS leakage (45-70 kHz over the V_set drift); 89 kHz only without leakage; 100 kHz needs V0 ~ 5 V | LAB_CONTEXT addendum (G3a, G3b, G3c agree) | **edit F3** (100 -> 60 kHz: 25 cycles = 0.42 ms, 0.4 uJ per spin), **edit B6, G1** (one clause: leakage-corrected 55-60 kHz, oscillator-simulation chapter G3a); H1 not changed (it uses the formula only for a jitter estimate and discusses the HRS leakage itself) |
| Energy per oscillator cycle | A3 14, C1 15, C2 17, C4 14, E1 14, G3a 15.6 (source), G3b 14 nJ; capacitor 3.8-3.9 nJ everywhere | 3.85 nJ in C (= 0.5 x 1 nF x (2.79^2 - 0.29^2)); 14-17 nJ from the supply depending on the model | model-dependent, all simulations | none (each labelled as own simulation) |
| Our R_th (thermal) | A2 1.3e5, A3 1.4e5, B3 1.3e5, B4 1.5e5, B6 1.5e5, B7 1.4e5, B8 144 K/mW, F2 0.9-1.4e5, B2 72-133 K/mW, G2a 60 +- 6 K/mW (mean) and 135 K/mW (hot spot), G3a 83 (fit) / 143 K/mW | two definitions: (T_IMT - T0)/P_set ~ 1.3-1.5e5 K/W (spread only from the assumed T0 = 22-27 C and P_set 0.25-0.27 mW) vs the resistance-weighted mean 60 +- 6 K/mW | LAB_CONTEXT addendum (B8 140 K/mW; G2a 60 +- 6 K/mW) | none (B6 value moved to 1.4e5 with P_set) |
| Activation energy of the insulating branch | B1 0.252 (fit 30-50 C) and 0.292 (two points), B3 0.29, F4 0.29, G2a 0.243 +- 0.006 (28-42 C), G3a 0.26 +- 0.03, LAB_CONTEXT 0.24 +- 0.01 eV | range-dependent: 0.24 eV (28-42 C), rising towards the transition; 0.29 eV is the two-point value 33/55 C | LAB_CONTEXT addendum: 0.24 +- 0.01 eV (28-42 C) | none (each chapter states its range; G2a explains the range artefact) |

## 2. The group's published devices (electrodes, substrate, film, gap)

| Quantity | Chapters | Values found | Correct value | Source / place | Changed |
|---|---|---|---|---|---|
| Posa 2023 stack | B1, B2, B3, B5, B6, B8, G1, G2a, R5 | Ti/Au (10/50 nm), ~30 nm gap, 100 nm V oxidised -> 30-50 nm VO2 on 180 +- 10 nm V2O5, Si/SiO2 (1 um SiO2) | same | posa2023interplay p. B (Results) and Methods ("50 nm thick Au with a 10 nm thick Ti", "Si wafers covered by 1 um SiO2") | none |
| Schmid 2024 stack | B4, B6, B8, G1, R5 | Au/Ti, 40 nm VO2 on 180 nm V2O5 on sapphire | Au(60)/Ti(5) in Fig. 1a, 50 nm Au / 10 nm Ti in Methods (paper inconsistent with itself, G1 says so); sapphire 480 um | schmid2024picosecond Fig. 1a; text "evaporated on top of a sapphire substrate"; Methods | none |
| Schmid 2026 stack | B5, B6 | Ti/Pt 10/50 nm, ~40 nm gap, 40 nm VO2 on 180 nm V2O5 | same (substrate not stated) | schmid2026voltage Methods ("10 nm Ti and 50 nm Pt") | none |
| Pollner 2026 / Torok 2026 stack | B6, C1, E2, H2 | 50 nm epitaxial PLD VO2 on Al2O3, Ti 5 nm / Au, gap 30-60 nm | same | pollner2026vo Fig. 1e and Methods | none |
| Our chip: electrodes, substrate | B1, B5, B6, C1, E2, G1, H2 | Pt/Ti (all); substrate "SiO2/Si" stated as fact in B6 table, C1 table, E2, H2, G1 | Pt/Ti per LAB_CONTEXT (not in the manual); substrate NOT documented for chip VO2_Sp_150804_chip4 (LAB_CONTEXT gives SiO2/Si only for the published devices) | LAB_CONTEXT "The samples" and 09:40 addendum; manual p. 11 names only the ~30 nm active region and 150 um pads | **edit B6, C1, E2, G1, H2** (substrate "not documented"; G1: the group also has Ti/Pt devices, Schmid 2026) |
| Posa 2023 R(T) | B1, B2, B3, B4, B6, G1, G2a, G3a, R5 | T_c 66.22 C heating, 7.2 C hysteresis, ratio > 600, E_gap 565 meV | same | posa2023interplay p. B ("Tc = 66.22 C", "Egap = 565 meV") | none |
| Posa 2023 E_a | B1 ~0.26 eV (own reading of the inset), G2a E_gap/2 = 0.282 eV | the paper gives only "E_gap = 565 meV"; its convention is not stated | both are readings; within ~10 % | posa2023interplay Fig. 1e caption | none (table only) |
| Posa 2023 V_set, I_set, P_set | B3, B5, B6, B8, E2, G2a, G3a, G3c | 1.71 V, ~40 uA; P_set 65 uW (B3, B8, plot), 67 uW (G2a, 1.7 V x 39 uA), 68 uW (B6, 1.71 V x 40 uA), ~70 uW (G3a) | 1.71 V, ~40 uA; P_set 65-68 uW (plot reading vs product) | posa2023interplay Fig. 2 | none |
| Posa 2021 film T_c | B2, B5, B6, C5 | 49 +- 7 C (B6, C5); 55-57 C heating / 43-45 C cooling (B2, B5) | both in the source: 49 +- 7 C is the combined value, 55-57 / 43-45 C the branches | posa2021rational abstract (49 +- 7 C, bulk 68 +- 6 C) and Results ("55-57 C and 43-45 C") | none |
| Schmid 2024 set | A1, B4, B6, B7, B8, C2, C3, D2, F4, G1, G3a, H2, R5 | 20 ps FWHM, < 1.7 V, 15 ps incubation, "a few fJ", ~5 fJ (4 fJ capacitive, ~1 fJ Joule), "1-5 fJ" | all in the source | schmid2024picosecond abstract; p. 6-7 ("~5 fJ ... ~1 fJ ... C U^2/2 ~ 4 fJ"); intro "1-5 fJ" | none |
| Schmid 2024 reset | B4, B6, B7, B8, C2, G2a, G2b, G3a, R5 | within 600 ps (most); "hundreds of ps" (B7, G3b); "100 ps scale" (C2) | "recovered within 600 ps" (Fig. 4c); abstract "100's of picoseconds"; intro "reduced to the 100 ps time-scale" | schmid2024picosecond | none (all three phrasings are the paper's) |
| Pollner 2026 | B6, C1, C2, H2 | 167 MHz record, previous 9 MHz, RS > 4500 Ohm | same | pollner2026vo p. 2-3 | none |

## 3. VO2 material constants

| Quantity | Chapters | Values found | Correct value | Source / place | Changed |
|---|---|---|---|---|---|
| Bulk transition temperature | B1, B2, C3, C5, E5, F4, H2, R5, G1 | 340 K = 66.9 C (Pouget; B1, R5, H2); 341 K / 68 C (Cui; E5); 65.0 +- 0.1 C equilibrium (Park; B2); 68 +- 6 C (Posa 2021; B2, B6); "near 67 C" (Yi; C3); "typical 68 C" (Maher; C5) | sources differ: single-crystal values 340-341 K; Park's zero-stress triple point 65.0 C; 68 C is the rounded textbook value | pouget2021basic; park2013measurement; posa2021rational abstract | none (chapters attribute each value) |
| Offset of our T_IMT from bulk | B1, G1, R5, report | 6.2 K vs 340 K; 7 K (centre 59.4 vs 66.9); report's "9 C" vs 68 C | 6.2 K (heating) vs 66.9 C; 5.5 K vs Posa heating | R5 table | none |
| Resistivity jump | B1, H2, E5, A2 | 3-5 orders (films), up to 1e5 (crystal), > 1e4 (sapphire), 1e4 (sol-gel) | sample-dependent | shao2018recent; pergament2016vanadium; hillman2014ultra | none |
| Latent heat | B1, B8 | 5.0 +- 0.8 kJ/mol (1200 +- 200 cal/mol) | same | liu2018recent | none |
| Volumetric heat capacity | B4 3.6 (Sood), B8 3.0 (3.07 at 336 K; notes Sood's 3.6) | sources differ: 3.0 MJ m^-3 K^-1 from 690 J/kgK x 4340 kg/m3 vs 3.6 used by Sood | schmid2026voltage SI; sood2021universal | none (B8 states both) |
| Thermal conductivity, insulating crystal | B8 | 5.8 W/mK | same | lee2017anomalously | none |

## 4. Literature devices quoted in several chapters

| Quantity | Chapters | Values found | Correct value | Source / place | Changed |
|---|---|---|---|---|---|
| Yi 2018 device | A3, B5, C2, C3, E3, G3c | 100 x 100 nm2 (range 50-600 nm), 100 nm sputtered VO2, Ti/Pt, SiNx/Si, CV 7-13 % (A3 "< 13 %"), yield 98-100 % of 576, > 26.6 million cycles, 23 behaviours | same | yi2018biological Methods ("5 nm Ti/25 nm Pt", "100-nm-thick", "7-13%", "576", "> 26.6 million") | none |
| Yi 2018 energy targets | A1, A3, C2, C3, D5, F2, G3a, G3c | < 0.1 pJ/spike (> 1e13 spikes/J), < 100 um2; brain 1.8e14 spikes/J = 5.6 fJ/spike | same | yi2018biological Discussion | none |
| Brain energy per spike / event | A1, A3, C3, D5, F2, R5 | 5.6 fJ (Yi); "tens-hundreds fJ" (Liu); 4 pJ (A3, ATP); 10 pJ (D5, Sourikopoulos); 10 fJ per synaptic event (F2, Furber via Toomey); 5-100 fJ (Schmid) | sources differ by ~1e3: the 5.6 fJ figure is a whole-brain average (20 W / spike count), the pJ figures are per action potential from ATP | A3 line 133 and D5 line 153 state the disagreement | none |
| Brain power, neurons | A1, A3, R5 | 20 W (all); 86.1 +- 8.1 billion neurons (Azevedo) vs "1e10 neurons, 1e14 synapses" (Mehonic) | 20 W; neuron count differs between sources (A1 states it) | mehonic2022brain; azevedo2009equal | none |
| Bohaichuk 2019 | B4, B8, C1, C2, D5 | VO2-only: FWHM 28.5 ns + 0.68 ms transient (B4, C2) vs 17 ns + 0.24 ms (B8); CNT: 36.5 ns FWHM (C2) vs 27 ns (B8); 1.3 pJ / 100 pJ, 0.5 MHz / 0.3 kHz; 93 fJ, 14 ns, 11 MHz | all correct: FWHM and transient duration vs fitted decay constants | bohaichuk2019fast p. 6 ("FWHM of 28.5 ns ... 0.68 ms ... time constant of 17 ns ... 0.24 ms ... FWHM of 36.5 ns and single decay constant of 27 ns") | none (B8 labels them "decay") |
| bersano2026 1T-1VO2 neuron | A3, B7, C2 | 18 pJ/spike, 40-410 kHz, 8 uW, 6 um2, 60 nm VO2 | same | consistent | none |
| Yuan 2022 sensory neuron | C2, D4, E1, E2, D5 | 2.9 nJ/spike; Vth 1.35 V, Vhold 0.85 V; 105-283 kHz | same | consistent | none |
| Maher 2024 ONN | C1, C4, C5, E1, F1, F3, F6, G3b, H1 | 9 oscillators, ~2 kHz, 180 uW/osc, 11,500 us, accuracy <= 0.75; projected > 64, ~1 us, ~30 MHz, 13 uW; stable within 25 cycles (10 colouring, 13-15 Max-cut, 23 Max-3SAT); > 62 % / > 42 %; up to 75 %; single oscillator at 220 K, RS 50 kOhm, CL 11.27 nF, VDD 5 V | same | maher2024cmos Table 1, Fig. 1d caption, p. 4-6 | none |
| Dutta PTNO Ising solver | C4, C5, E1, F3, G3b, H1 | 8 oscillators (VO2 + NMOS), 30 % -> 96 % with > 600 anneal cycles; 1.3e7 solutions/s/W (100 nodes, simulated); 87 MHz at 100 nodes; ~20 uW/osc + 5.51 uW readout | same | dutta2021ising (arXiv text) p. 12-17 | none; note: E1 cites the same work under two keys (dutta2021ising and the preprint dutta2020ising) |

## 5. Computing systems and energy context

| Quantity | Chapters | Values found | Correct value | Source / place | Changed |
|---|---|---|---|---|---|
| Data-centre electricity | A1, R5 | 415 TWh (1.5 %) 2024 -> ~945 TWh (just under 3 %) 2030 (IEA 2025); 485 -> 950 TWh (IEA 2026, A1); US 8 % in 2030 (EPRI high case, Koomey); world "a little under 1 %" (2018) and "around 1 %" | all in the sources | iea2025energy; koomey2025electricity p. 7 and appendix | none |
| ICT share 2030 | A1, R5 | 8-51 % (Andrae), 21 % expected | same | andrae2015global | none |
| TrueNorth | D5, H2, F2 | 1e6 neurons, 2.56e8 synapses, 4096 cores, 63 mW, 5.4e9 transistors; 26 pJ/SOP (Frenkel, D5) vs 25 pJ (Furber via Toomey, F2) | sources differ slightly (26 vs 25 pJ) | merolla2014million; frenkel2023bottom; toomey2019design | none |
| Loihi / Hala Point | D4, D5, H2 | 131072 neurons, 128 cores; >= 23.6 pJ/SOP (lower bound); Hala Point 1.15e9 neurons, 1.28e11 synapses, 1152 Loihi 2, <= 2600 W | same | davies2021advancing; intel2024halapoint | none |
| D-Wave size and power | C5, F3, F1 | 5627 qubits (Advantage), 1222 (Advantage2 proto), 12 mK; "about 5000 qubits" (C5, F1); power: 15 kW "cryogenic cooling only" (C5, from Cilasun) vs 12.5 kW average electrical and 15 kW cooling capacity (F3, D-Wave site spec) | sources differ: Cilasun et al. list 15,000 W as the power ("cryogenic cooling only"); D-Wave's own spec gives 12.5 kW electrical, 15 kW coolant capacity | clasun2025coupled Table and text; dwave2026system (via F3 and F3_check) | **edit C5** (QA: both figures with sources), **edit F3** (one clause naming Cilasun's 15 kW) |
| CIM size | C5, F3, F6 | 100 spins / 10,000 connections (McMahon); 2000 (Inagaki); 100,512 DOPO (Honjo) | same | consistent | none |
| Simulated bifurcation | C5, F3, F6 | 2000-node Max-cut in 0.5 ms on FPGA, ~10x faster than CIM | same | goto2019combinatorial | none |
| Parametron | C4, F6, H2 | 1954 patent (filed 28 Apr 1954, granted 3 Dec 1957), PC-1 4200 parametrons, 10-30 kHz clock | same (C4 key ethw2025parametron, F6 ethw2024parametron: the same ethw.org page, https://ethw.org/Milestones:Parametron,_1954, under two keys) | consistent | none |

## 6. LAB_CONTEXT.md contradicted by the group's papers or the manual (reported, NOT edited)

1. **Electrode thicknesses.** LAB_CONTEXT: "two Pt/Ti electrodes (about 60 nm Pt, 5 nm Ti)". 60 nm / 5 nm are exactly
   the **Au**/Ti thicknesses in Fig. 1a of Schmid 2024 (whose Methods say 50 nm Au / 10 nm Ti); the group's only Pt
   paper (Schmid 2026) uses 10 nm Ti / 50 nm Pt; Posa 2023 uses 10 nm Ti / 50 nm Au. The lab manual names no
   electrode metal at all (p. 11 mentions only the ~30 nm active region and 150 um x 150 um pads). So "Pt/Ti, 60/5 nm"
   is not supported by any document we have.
2. **Film thickness.** LAB_CONTEXT: "roughly 50 nm VO2 film (thermally oxidised vanadium ...)". The oxidised-V devices
   have 30-50 nm (Posa 2023) or 40 nm (Schmid 2024, 2026) VO2 on 180 nm V2O5; 50 nm is the thickness of the
   epitaxial PLD film of Pollner 2026 and Torok 2026, which is not oxidised V.
3. **Substrate.** LAB_CONTEXT "SiO2/Si in the published devices" holds for Posa 2023 only; Schmid 2024 is on sapphire
   (480 um Al2O3), Pollner/Torok on sapphire, Schmid 2026 does not state it.
4. **Internal contradiction of LAB_CONTEXT.** "The samples" says Pt/Ti; the 09:40 addendum says the published devices
   are Au/Ti, which misses the Ti/Pt devices of Schmid 2026 (same group, same oxidation route).
5. **Advice for the talk.** The stack of chip VO2_Sp_150804_chip4 (metal, film, substrate) is documented nowhere we have;
   ask the supervisor before naming metal or substrate, or say "Pt/Ti according to the lab context".
6. **Termination (nuance, not a contradiction).** LAB_CONTEXT calls the scope "50-ohm terminated"; the OWON XDS3102A has
   only 1 MOhm || 15 pF inputs, so the termination is an external 50 Ohm shunt (G1, R5, owon2023xds3000).
7. Open point 3 now says "about 44 C" (it said 45-50 C before; eight places in six topic chapters still had the old value and were changed, plus B3's attribution).

## 7. Notes on the edits and on files not edited

- Cross-chapter pointers were written as plain text ("the oscillator-simulation chapter G3a"), not as
  `Chapter~\ref{ch:..}`: `check_chapter.sh` counts undefined references as problems, and the task requires
  CHAPTER OK after each edit.
- Rebuilt after the edits, all CHAPTER OK: B2, B3, B6, B7, C5, E2, E5, F3, G3a, H2, R5. C1 and G1 print "CHAPTER HAS
  PROBLEMS" only because of cross-chapter `\ref{ch:..}` that were already in them (C1: ch:C2, C4, E1, G3a-c, W1;
  G1: ch:G2b), which resolve in the full build; no other problem.
- Bib entries copied unchanged: `dwave2026system` (F3.bib -> C5.bib), `clasun2025coupled` (C5.bib -> F3.bib).
- Notes JSON files of other chapters were not touched; stale key_numbers after the edits: B2.json ("R_th 84-133 K/mW;
  dT = 0.8-1.2 K" -> now 71-133 K/mW, 0.6-1.2 K), F3.json ("~250 us and ~0.25 uJ per spin per solution at 100 kHz"
  -> now ~0.42 ms and ~0.4 uJ at ~60 kHz).
- G2a and G3c got their checker's reports during this pass; read, consistent with LAB_CONTEXT, not edited. G2b has no
  checker's report yet and was not edited; its "t50 = 0.10 us at zero readout" (comparison table) and eta = 0.983(3)
  are its own re-analysis values, compatible with LAB_CONTEXT (0.12 +- 0.03 us, 0.98 +- 0.01).
- Concurrent editing: other agents changed B2 and B6 while this pass ran; the edits above were re-checked in place.
