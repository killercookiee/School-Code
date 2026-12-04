# What we measured (read this before you research anything)

A third-year physics-engineering student gives a 20-minute talk (plus 10 minutes of questions) on the lab
exercise **"Neuromorphic Electronics: VO2 memristors"** (BME, Nanotechnology and Quantum Applications
special laboratory 1). The audience and examiners are the group that built the exercise (a memristor /
atomic-scale-electronics research group: VO2 nanogap devices, Ta2O5 and Nb2O5 memristors, noise, fast
pulsed switching). This research file is the student's background reading for the talk and its questions.
The student's own research interest is quantum computing and quantum neural networks, so honest links to
quantum hardware matter, without overselling them.

Full texts, read them when your topic touches the measurement:
- lab report (LaTeX, 36 kB): `/Users/killercookie/neuro_lab/Lab Report/main.tex` (figures `fig_*.pdf` beside it)
- lab manual (PDF, 26 pages): `/Users/killercookie/neuro_lab/Neuromorphic_Speclab_updated.pdf`
- raw data: `/Users/killercookie/neuro_lab/neuromorph_phi/` (task_1 ... task_4 folders, `teacher data/lab2/`),
  evaluation script `/Users/killercookie/neuro_lab/Lab Report/make_figures.py`
These are READ ONLY: never change anything outside `/Users/killercookie/neuro_ws/`.

## The samples
- VO2 **nanogap** memristors. THE STACK IS DOCUMENTED IN THE LAB MANUAL: its Figure I.3.1b (page 4; a crop is
  `_workstation/manual_fig_I31_device_stack.png`: look at it) shows an SEM image of "a representative memristor
  studied in this laboratory exercise" with the electrodes labelled Pt, and the "schematic material structure
  of the investigated memristors": **Pt (60 nm) on Ti (5 nm) electrodes, a gap of about 30 nm, a VO2 film of
  50 nm, on SiO2**. What the manual does NOT state: how the VO2 film was made (oxidised vanadium or sputtered),
  what lies under the SiO2, and the age of the chip. Chip `VO2_Sp_150804_chip4`: a 5 x 5 array of planar
  two-terminal devices with 150 um contact pads. The published devices of the same group differ in detail
  (Posa 2023: Ti/Au electrodes on VO2 over V2O5 on SiO2/Si; Schmid 2024: Au/Ti on sapphire; Schmid 2026: Ti/Pt),
  so numbers from those papers are comparisons with sister devices, not properties of our chip.
- Volatile (threshold) switching: high resistance state (HRS) at low voltage, low resistance state (LRS)
  above a set voltage, back to HRS below a smaller reset voltage of the SAME polarity.
- Papers of the group on exactly these devices: Posa et al., ACS Appl. Nano Mater. 6, 9137 (2023),
  doi 10.1021/acsanm.3c00150 ("Interplay of thermal and electronic effects in the Mott transition of
  nanosized VO2 phase change memory devices"); Schmid et al., ACS Nano 18, 21966 (2024),
  doi 10.1021/acsnano.4c03840 ("Picosecond femtojoule resistive switching in nanoscale VO2 memristors").

## The set-up
- DC: NI myDAQ (16 bit; output limited to 2 mA) drives the device in series with RS = 2.170 kOhm; the bias on
  the device is V_bias = V_AI0 - V_AI1, the current I = V_AI1 / RS. Two needle probes on micromanipulators,
  two-wire measurement. Peltier stage with a PT-1000 sensor BESIDE the chip for R(T).
- Pulsed: arbitrary waveform generator (Siglent SDG1062X, 30 MSa/s used, one sample = 33 ns) sends a
  pre-pulse (readout), a programming pulse and an after-pulse (readout) through the device to a 50-ohm
  terminated oscilloscope (OWON XDS3102A, 10 ns per point); a second channel carries the reference.
  Transmission through a series resistance R in a Z0 = 50 ohm line: V_trans / V_in = 2 Z0 / (2 Z0 + R), so
  R(t) = 2 Z0 (eta V_in / V_trans - 1), eta = probe throughput.

## The results (pair 11, sessions on 5 and 12 November 2026)
| Task | Result |
|---|---|
| 1. I(V) test on a 4.7 kOhm SMD resistor | R = 5.17 +- 0.01 kOhm (multimeter through the needles 5.20 +- 0.05), 10 % above nominal, cause not found |
| 2. I(V) of five devices, 0 -> 4 V -> 0 | four devices (R1C1, R1C2, R1C3, R3C2: 83-91 kOhm) did NOT switch up to 4 V; device **R5C5** (52 kOhm, visibly cleaner) switched in all 4 loops |
| 2. R5C5 loop | V_set = 2.79 +- 0.09 V, V_reset = 0.29 +- 0.03 V (bias across the device); I just before set 0.09 mA, so P_set about 0.27 mW; HRS resistance falls from 52 to 31 kOhm between 0 and V_set; in the LRS the bias stays at 0.23-0.30 V while the current varies (0.67-1.7 mA), i.e. R_LRS = 0.13-0.45 kOhm; I just before reset 0.67 mA; V_set fell from 2.90 to 2.67 V over the four loops |
| 3. R(T) of R5C5 at 0.3 V drive | 54 kOhm at room temperature -> 60 Ohm in the metallic state (three orders of magnitude, most of it within about 4 C); T_IMT = 60.7 C heating, 58.1 C cooling (R crossing 1 kOhm), hysteresis 2.7 C; about 9 C BELOW the textbook 68 C. Insulating branch: 41.8 kOhm at 33 C and 19.9 kOhm at 55 C on heating. After the thermal cycle the room-temperature resistance was 32 % higher (54.3 -> 71.5 kOhm). Single run, ramp twice as fast as recommended, sensor beside the chip. |
| 4. Pulsed set-up test | probe throughput eta = 0.98 +- 0.01; SMD resistor from the pulsed method 5.04 +- 0.06 kOhm (2.5 % below DC) once the scope range was reduced to 80 mV |
| 4. Our devices under pulses | NO switching: R5C5 stayed at 51 kOhm during a 333 ns pulse with about 9 V across the device (3x the DC set voltage, about 1.6 mW, i.e. 6x the DC set power) and did not even show heating (resistance during the pulse = before the pulse); R2C5 did not switch either (4 V, 667 ns) |
| 4. Supervisor's data set (device "2p2", same chip, 22 Oct 2026) | a 4 V (entered) 133 ns pulse did not switch but lowered R by about a fifth during the pulse; a 5 V pulse: R stayed near 22 kOhm for about 30 ns, then halved between two 10 ns samples, reached 6 kOhm at the end of the pulse (set time <= 10 ns after a 30 ns delay). Relaxation back to the HRS (33 kOhm): t50 = 0.12 +- 0.03 us for readout levels up to 0.95 V, growing to 1.05 us at a 2.0 V readout; NOT exponential (slow rise, then a fast return) |
| 5. Oscillator | not measured (no time). Design estimate from R5C5: oscillation needs RS > (V_set - V_reset)/(I_reset - I_set) = 4.3 kOhm; with RS = 10 kOhm, C = 1 nF, V0 = 4 V a frequency of the order of 100 kHz is expected |

## Open points of the report (good targets for the literature)
1. Why is T_IMT 60 C and not 68 C (film stress, stoichiometry, grain size, doping, or the sensor)?
2. Why does only one of five devices switch below 4 V? Device-to-device spread, forming, gap size, ageing.
3. Is the DC set thermal (Joule heating to T_IMT) or field assisted? The HRS resistance at the set point
   (31 kOhm) corresponds to only about 44 C on the measured R(T) curve, not 60 C.
4. Why does a 9 V, 333 ns pulse not switch a device that sets at 2.8 V in DC? Thermal time constants,
   incubation (delay) time versus voltage, the heated volume.
5. Why is the relaxation non-exponential and slower at a higher readout voltage?
6. What would the oscillator have done (frequency, waveform, energy per spike), and what are such oscillators used for?
7. Drift: V_set falling from loop to loop, the resistance rising after one thermal cycle.

## The references the course gives for this talk
[1] Aguirre et al., Hardware implementation of memristor-based artificial neural networks, Nat. Commun. 15, 1974 (2024), doi 10.1038/s41467-024-45670-9
[2] Liu et al., Artificial neuronal devices based on emerging materials: neuronal dynamics and applications, Adv. Mater. 35, 2205047 (2023), doi 10.1002/adma.202205047
[3] Huang et al., Memristor-based hardware accelerators for artificial intelligence, Nat. Rev. Electr. Eng. 1, 286 (2024), doi 10.1038/s44287-024-00037-6
[4] Yi et al., Biological plausibility and stochasticity in scalable VO2 active memristor neurons, Nat. Commun. 9, 4661 (2018), doi 10.1038/s41467-018-07052-w
[5] Maher et al., A CMOS-compatible oscillation-based VO2 Ising machine solver, Nat. Commun. 15, 3334 (2024), doi 10.1038/s41467-024-47642-5
Also cited by the manual: Morin, Phys. Rev. Lett. 3, 34 (1959); Koomey et al., "Electricity demand growth and data centers: a guide for the perplexed" (2025); von Neumann's 1954 patent and Wigington, Proc. IRE 47, 516 (1959) on oscillator (parametron-type) computing.
(Check every DOI yourself with the tools: the ones above were typed from memory.)

## Added 25 Nov 2026, 09:40: first results of our own re-analysis (details and caveats in the chapters)
These come from the analysis chapters of this study file (G2a, G3a, G3b, G3c, B8); use them WITH their
caveats and prefer the wording of the chapter and of its checker's report (Research/notes/<ID>_check.md).
- Device as its own thermometer (G2a): on the HRS branch the effective temperature rises linearly with the
  dissipated power, R_th = 60 +- 6 K/mW; at the last point before the set T_eff = 44.3 +- 0.8 C, 16 K below
  T_IMT. The HRS non-linearity follows the power, not the voltage: it is Joule heating; a field term is not
  needed to describe it. A purely thermal trigger then requires a local hot spot 2 to 3 times hotter than
  the average (not imaged, so this stays an inference). Four-loop set power 0.26 +- 0.02 mW.
- Insulating branch (G2a): activation energy 0.24 +- 0.01 eV on heating (28-42 C).
- LRS (G2a): constant voltage 0.231 +- 0.001 V above 1.2 mA (a filament that widens with current); holding
  power at the reset about 0.20 mW.
- Oscillator (G3a, G3b, G3c agree): with the leakage through the HRS included, RS = 10 kOhm, C = 1 nF and
  V0 = 4 V give about 55-60 kHz (45-70 kHz over the V_set drift), not the report's order-of-magnitude 100 kHz
  (the report itself notes that its estimate neglects the HRS current). 100 kHz needs V0 of about 5 V.
- Thermal scale: the thermal time of R5C5 was NOT measured. The 0.12 us relaxation belongs to device 2p2; for R5C5
  the DC heat path is slow (more than about 5 to 12 us, an inference). See Research/notes/_settled.md.
- Device stack: see "The samples" above (corrected 10:25: the manual's Figure I.3.1b documents Pt 60 nm / Ti 5 nm /
  gap about 30 nm / VO2 50 nm / SiO2 for the investigated memristors; an earlier note here and the consistency
  editor's notes wrongly said the stack was not documented).

## Added 25 Nov 2026, 10:40: facts confirmed by the student
- The talk is on **26 November 2026, in the evening** (title slide date).
- The supervisor of our measurement was **Zsigmond Pollner**. He is the first author of the group's 2026 paper on
  VO2 oscillators (Pollner et al., Adv. Electron. Mater. 2026, key `pollner2026vo`, PDF in Research/papers; digest in
  chapter X1b): conventional RS-C oscillators and a fast variant up to 167 MHz, and the slowing of the reset by a
  readout offset. So the person most likely to ask about Task 5 (the oscillator we designed but did not build) and
  about the relaxation data he recorded himself (device 2p2, 22 Oct 2026) wrote that paper. He is also a co-author
  of Schmid et al. 2024 (picosecond switching). Acknowledgement on the slides: "Zsigmond Pollner, supervisor of
  the measurement: guidance at the set-up and the data set of 22 October 2026".

## Added 25 Nov 2026, 10:50: the settled statements
`Research/notes/_settled.md` lists 18 points on which chapters disagreed, as settled by the synthesis chapter S1
and its checker against the raw data (oscillator 55 to 60 kHz; what the 9 V pulse did; whose device the relaxation
data are; the three meanings of "thermal resistance"; thermal or field; sensor lag; the change after the thermal
cycle; energies per cycle; the device stack). Where this sheet and that list differ, that list is right. Two rows of
the results table above are superseded by it: "did not even show heating" (row "Our devices under pulses": the
resistance was 12 to 20 % lower during the pulse; it did not switch) and the oscillator estimate (55 to 60 kHz).
