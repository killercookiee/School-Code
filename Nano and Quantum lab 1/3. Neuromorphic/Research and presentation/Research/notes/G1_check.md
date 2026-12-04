Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# G1 check (independent)

## Build
check_chapter.sh G1 -> CHAPTER OK (before and after the edits). Built pages 1, 6, 9 viewed: no broken tables, no overflow.

## References
All 13 .bib entries with DOI plus the arXiv one re-fetched with doi2bib.py: title, authors, year, journal, volume, pages identical. (Driscoll arXiv:1109.1834 was later published in Phys. Rev. B 86, 094203 (2012); the arXiv record is correct as cited.) \source labels match the entries.

## Claims checked against the source (local PDF text or open abstract)
- Schmid 2024: Vset/Vreset ~550/250 mV, RHRS ~30 kOhm, RS 0.3-1 kOhm, RS=380 Ohm at 1 Hz, NI USB-6341, Femto DHPCA-100, ~30 nm gap, 40 nm VO2 / 180 nm V2O5 on sapphire (Fig 1, Methods); 20 ps pulses, <1.7 V, 15 ps incubation, 1-5 fJ (abstract, text); 2 fF (Fig 2 caption); Keysight UXR1104A 256 GS/s 113 GHz, Micram 100 GS/s, 65 GHz amp, 67 GHz probes, 0.30 m 70 GHz cables, 60 GHz attenuators, VIn recorded without the device (Methods p.9); ~60 GHz bandwidth limit (p.4-5).
- Csontos 2023: 180x150 nm overlap, C_MEM=3 fF, "resolve R<~20 kOhm" (Sec. 2.2, noise floor of DSO), HRS 10-30 kOhm, reset thermally delayed.
- Posa 2023: Tc 66.22 C, 7.2 C lower on cooling, ratio >600 (30-100 C), Egap 565 meV, 0.2 s triangles at 1 s repetition, RS 380 Ohm, 100 nm V -> ~220 nm.
- Kumar 2017: ~400 K / ~1000 K, TiN plug <100 nm, 2.0x2.5 um crosspoints, uniform with current source, filament with voltage source (Fig 4).
- Kumar 2013: TIMT 340 K, >1 mA at 300 K, 1 K / 2 um, 10 uA steps, STXM. Cheng 2021: 150 nm VO2/TiO2(001), Pt, >=150 cycles, 5020 Ohm +-30, Keithley 6221 + 2182A, 200 kV. Shabalin 2020: 9 keV, 25x25 nm2, 2 mA for 2 h, 5-20 h. Driscoll 2011: 10x10 um, 1 us-1 ms pulses, 40 GS/s, Cext unavoidable.
- Abstract only (read in Semantic Scholar / Europe PMC / Crossref / OpenAlex abstracts): Zimmers, Torrezan (20 GHz, 105/120 ps), Brockman (V2O3, ~150 ps to many ns, thermal), del Valle ("several decades in time"), Schmid 2026 (full PDF also present).
- Data sheets: OWON XDS3102A 100 MHz, <=3.5 ns typical, 12 bit, 500 MS/s dual, 1 MOhm||15 pF, 50 Ohm only on other models; Siglent SDG1062X 150 MS/s, 14 bit, 16 kpts, 16.8 ns / 32.6 ns pulse limits, 4.2 ns square.

## Lab link (recomputed)
Vdrive 2.99 V, 1.25 mA, 1.74 V, 1.84 mA ceiling, 4.3 kOhm, ratio 5.07, 1.96e-2 / 1.96e-3, 12 % error scaling (9.8 x 1.2 %), ln(41.8/19.9)=0.742, Ea 0.29 eV, 11.2 us / 89 kHz, 3.9 nJ, 3.9 ps sampling: all correct. Heating/cooling rates 5.35 / -4.84 K/min, R at 33 and 55 C (41.8k, 19.9k), midpoints 59.4 / 60.0 C re-derived from the raw R(T) file. 50 mV / 150 ms steps confirmed in the report appendix.

## Changed
1. Load-line stability was reversed: the middle point of an S-shaped curve is unstable when |dV/dI| > RS (not <). Fixed.
2. Takeaway 4: "a thousand times coarser" compared 10 ns sampling with 3.9 ps (= 2600). Now says 2600 for sampling and ~1000 for bandwidth.
3. Schmid 2024 HRS recovery: text says restored within 600 ps; the 100 ps figure is the abstract's thermal relaxation time scale. Both now stated.
4. Electrode caution: Schmid's Fig 1a (Au 60 / Ti 5) disagrees with its Methods (50 nm Au / 10 nm Ti); Posa 2023 uses 50 nm Au / 10 nm Ti on Si/SiO2 (not sapphire). The lab manual names no metal, so LAB_CONTEXT's "Pt/Ti, 60/5 nm" is unconfirmed (it copies the Schmid figure label).
5. Termination: added that the manual itself says 50 ohm is not built in on the OWON (confirms external terminators).
6. Kumar 2017 filament result was obtained with no external series resistor: added.
7. CREDITS.json lacked entries for the two own plots: added. notes/G1.json doubt line corrected.

## Still doubtful
- Whether R5C5 is really "Pt/Ti" (manual silent).
- The 12 % error at 51 kOhm is a scaling of one SMD test at 5 kOhm, assuming same range and read-out level.
- Activation energy 0.29 eV uses two points, one near the transition (55 C); the factor 2 in Posa's Egap fit is unconfirmed.
- Parasitic cable capacitance 100 pF/m and signal speed 2e8 m/s are generic values, marked \unverified.
- Figure crops: Kumar Fig 1c has an uncropped alpha/beta/gamma/delta marking not explained in the caption; Fig 2d of Schmid is clipped at the right edge. Cosmetic only.
- Abstract-only sources (Zimmers, Torrezan, Brockman, del Valle): no numbers beyond the abstracts.

## Verification of the repair (independent verifier, 25 Nov 2026)

Scope: everything G1_repair.md lists (takeaway 6, sources Siglent manual / YAGEO RC_P / KOA ESD, subsection G1:sec:vdev with table and figure, Task 1 paragraph, corrected Pulses paragraph, new QA, talk sentence).

### Numbers recomputed from the raw files (own script, not the repair's)
- task4_vo2_r5c5_pulse.txt: header awg_load_ohm=50, scope_ch2_scale=500mV, ch2_offset_V=0.0, ch2_range_V=4.0 (program box). CH2 raw max 2.55875 V, 33 points at that value; after zero subtraction 2.5651 V: confirmed.
- CH2 pre-pulse 0.400-0.405 V depending on window (repair 0.4011, G2b 0.3994): spread 0.3 %, inside the 1 % uncertainty. CH1 pre-pulse (7 points) 0.755 mV (repair 0.754); CH1 last 200 ns of pulse ~8.47 mV raw: confirmed.
- Arithmetic: I = 8.08/(0.983x50) = 0.164 mA; A = 2x4.5x1.0027x1.005 - 0.016 = 9.05 V; C' = 0.4011x8.474/0.754 = 4.51 V; expected pre-pulse CH1 at 62.1 kOhm 0.634 mV (measured +19 %); 0.4011x8.08/0.634 = 5.11 V -> 10.2 V; 0.164x63.6 = 10.45 V; clip bound 2x2.565-0.016 = 5.11 V; generator bound 2x5.07 = 10.1 V; P = 9.05x0.164 = 1.5 mW: all correct.
- Load test over all 26 shot files (6 ours, 20 supervisor's in teacher data/lab2): every header awg_load_ohm=50; CH2 pre-pulse / entered = 1.003-1.020 with my window (repair 1.003-1.017): confirmed, HiZ (0.5) excluded. Unclipped pulses read 0.2-0.6 % above their pre-pulse ratio: supports the 1.005 factor.
- Same-pad shot: CH1/CH2 = 0.993 on the pre-pulse (repair 0.992), 0.98-0.99 on the after-pulse; contact bound 100x(1/0.983-1) = 1.7 Ohm (0.8 Ohm with 0.992). The same-pad test was on an SMD end cap (report Fig. 1c, lab notes), so it applies to Task 1.
- Task 1: 0.6 %, 2.5 %, 1.4 %, 10 %, 500-1000 K: correct.

### Sources
- Siglent SDG1000X manual EN01J (local PDF): Load note on printed p. 13 and p. 98, DC +-10 V HiZ / +-5 V 50 Ohm on p. 17: quotes verbatim.
- YAGEO RC_P (p. 3): 0603 E24 5 % three digits; 0805-2512 E24/E96 1 %, 0.5 % four digits, "first three digits for significant figure and 4th digit for number of zeros"; TCR +-100/+-200 ppm/C above 100 Ohm: confirmed.
- KOA KDST_TN-012 (p. 3): thick film; 100 Ohm up, 1 kOhm down then up, >=10 kOhm down: confirmed.
- Lab manual: "thin film technology SMD reference resistor" (p. 12), "SETUP AWG sends the same waveform to CH1 and CH2" (p. 16), "AWG CH2 -> OSC CH2 directly as the reference. Both oscilloscope inputs are terminated by a 50 Ohm shunt on a T-piece" and Fig. III.4.1c 100 Ohm/(100 Ohm + R_HRS) (p. 23): all verbatim.
- Photo_smd.jpg (lab report): marking reads 4701 (printed upside down); end caps look rough where the needles sit. Confirmed.
- No new DOI references (three hand-written @manual entries with note "no DOI", allowed by the brief); doi2bib not applicable.

### Corrected
1. Clip explanation: "500 mV/div -> saturates at 2.56 V" is true only with zero offset; the supervisor's 4 V shot at the same 500 mV/div but ch2_offset_V=1.3 clips at 3.86 V. Added this, so nobody infers the ceiling from the scale alone.
2. Pulses paragraph: "the report's 'no heating during the pulse' does not hold; such a drop is a few kelvin of heating" overstated the cause. Now: the report's "R during the pulse = before" does not hold; IF thermal, the R(T) branch converts the 12 % into ~4 K (ln(1/0.88)/0.0337 per K); a field part cannot be separated.
3. Build: the repair left six \ref{ch:G2b}, so check_chapter.sh printed CHAPTER HAS PROBLEMS. Replaced by plain "chapter G2b" (the convention of the other chapters). Now CHAPTER OK, 16 pages; pages 11-12 (table, figure, ourlab) viewed: no overflow, figure readable.

### Logic and cross-chapter consistency
- 9.0(1) V and the band follow from the stated assumptions; C' is correctly labelled a consistency check, not an independent measurement. The upper bound C rests on G2b's tail-corrected current; with the raw 8.47 mV it would be 10.9 V. The hard band 5.1-10.1 V does not depend on this.
- B4 cites the band as 9.05(9) V with bounds 5.11-10.45 V (CH1 bound as upper edge) and I = 0.165 mA; G1 states 5.1-10.1 V (generator bound). Not a contradiction (10.1 is the tighter of two upper limits), but B4 could tighten its P band to 0.84-1.66 mW. C1 (entered = half of V0, 9 V on R5C5) agrees.
- The 12(3) % fall during the pulse contradicts LAB_CONTEXT's "resistance during the pulse = before"; decided for G2b (own re-analysis of the plateaus), as the chapter now says.
- Pulsed SMD value: 5.04(7) kOhm (G2b) in Task 1 against 5.04 +- 0.06 (report) in the Fig. 1.3 caption; both are sourced, harmless.

### Still doubtful
- Cause of the 10 % SMD offset: open (wrong part or damage); the KOA data are for thick film.
- The 1.005 linearity factor comes from the unclipped 3 V and 5 V shots of the supervisor's session (22 Oct), not from our own generator settings.
