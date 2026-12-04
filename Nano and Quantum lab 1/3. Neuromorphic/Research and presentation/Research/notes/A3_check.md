# A3 check (independent)
Build: CHAPTER OK (11 pages); layout pages looked at, no broken tables/margins.

## References
All 18 bib entries re-fetched with doi2bib.py (17 DOIs + arXiv 2604.21487): title, first author, year, journal, volume, pages identical. No change. Labels in \source{} match.

## Claims checked against the source
- Sengupta 2010 (local PDF): squid 100 mV / 1.5 ms (p.1 intro); 1098 nC/cm2, 2.3e12 ATP/cm2; 65 nC/cm2, 1.35e11, factor 17; efficiency 9 % squid 6.3 C; heights 55.5-129 mV; >10-fold energy from overlap; 2.36e8 Na+, 8e7 ATP, 10,000 synapses (Discussion); 3 Na+/ATP; mossy fibre 250 us. All OK.
- Izhikevich 2003 (PDF): rest -70..-60, threshold -55..-40, apex +30, tens of thousands of neurons in real time; RS/IB/CH parameters. OK.
- Izhikevich 2004 (PDF, Fig. 2 image): FLOPS LIF 5, LIF+adapt 10, Izhikevich 13, HH 1200; 20 features; LIF "one of the worst models" quote. OK.
- Yi 2018 (PDF): yield >98 %, CV <13 %, 50-600 nm, >26.6 M cycles, 23 behaviours, 2 devices + 4 or 5 R,C, 100x100 nm, rest 0.2-0.3 V, 100x faster/16 % energy vs NbO2, targets 0.1 pJ and 100 um2, 70 um2 and 3 um2, 1.8e14 spikes/J = 5.6 fJ, grounded capacitors vs Pickett. OK. Fig. 2 spike ~1 V, tens of us: OK.
- del Valle 2020 (PDF + Fig. 3 image): 50 nm gap, Ti/Au, heater, RthCth ~1e-8 s, warm-up 130->70 ns for 14->21 mA, 3e-9 J per ~30 ns spike -> ~1e-11 J, TiO2 factor 20, >2 orders; Cth 1e-12 J/K, Sth 1e-4 W/K. OK.
- Attwell 2001 abstract: 47/34/13/3 %, 145 mL/100 g/h, <=15 %. Alle 2009 abstract: 1.3x, vs 4. Howarth 2012 abstract: 50/21/20/5/4 %. Levy 2021 abstract: 0.1 W, 3.5 W, 35x. Bi & Poo abstract: 20 ms LTP/LTD windows, NMDA. All OK.
- Liu 2023 (PDF): "tens to hundreds of femtojoule", picowatt resting, >microwatt oscillators, 1-200 Hz. OK.
- Bersano 2026 (arXiv abstract): 18 pJ, 8 uW, 40-410 kHz, 60 nm, 6 um2, <430 C. OK.
- Lab manual: "about 30 W" brain. OK.

## Lab arithmetic redone
tau1 8 us, Vinf 3.2 V, t1 15.7 us, tau2 0.29 us, t2 0.80 us, f 60.7 kHz; supply energy per cycle integrated numerically 13.96 nJ; 1/2 C(Vset2-Vreset2)=3.85 nJ; Rth 1.4e5 K/W; Cth 8.6e-13 (~1e-12); 30 pJ; ratios 1e3 / 1e5. All agree with LAB_CONTEXT numbers.

## Changed
- 0.88 uF/cm2 is the voltage-independent part in Sengupta's gating-capacitance model, not "the squid model" capacitance: reworded.
- Overlap factor "1.24 to 4" replaced by "1.3 to 4" (Alle 1.3, squid 4, both verified); the Howarth 1.24 is now \unverified.
- \unverified added: Howarth 4 Hz mean rate and 1.24 ratio (only abstract read; PMC blocked), Lennie "<1 %" (abstract not reachable), Yi "kHz range" in table. Text claiming "Howarth read in full" and "Lennie read as abstract" corrected.

## Doubtful
- Howarth 1.24 and 4 Hz; Lennie <1 %; Crane/Kumar/Pickett statements rest on abstracts (not re-opened); Pickett's material NbO2 unconfirmed here.
- The "5.6 fJ is per synaptic event" reading is the chapter's own interpretation, not from a source.
- HH exponents (m^3 h, n^4) already marked unverified. 8.6e10 neurons, 1e-19 J/ATP unverified (marked).

## Verification of the repair (25 Nov 2026, independent verifier)
Scope: the energy-definitions repair (A3_repair.md, _gaps.json entry A3). Rebuild after corrections: CHAPTER OK (15 pages); Table 1.2 (energy definitions, p. 9) and pp. 9-10 viewed as images, no overflow.

### References
- The 6 new entries (schneider2018ultralow, schneider2022supermind, lezmy2021optimising, sourikopoulos20174, bohaichuk2019fast, yuan2022calibratable) re-fetched with doi2bib.py: authors, title, journal, volume, pages, year identical.
- Added by the verifier: schmid2024picosecond (doi2bib.py, 10.1021/acsnano.4c03840) for the "few fJ per set event" statement (PDF: "the injection of 1 - 5 fJ energy").

### Numbers checked against the sources (local PDFs unless stated)
- Sengupta 2010: 2.36e8 Na+, ~8e7 ATP, 10,000 output synapses, ~4 cm of 0.3 um axon collateral (Discussion); C0 = 0.88 uF/cm2. OK. (4 cm x pi x 0.3 um = 37,700 um2, consistent with the chapter's 43,000 um2 at 0.88 uF/cm2 and 0.1 V.)
- Yi 2018 SI Fig. 2: "1 ATP = 10^-19 J", "1 MAC/J = 1 spike/J" ("For simplicity", for comparison with digital computers), 1.8e14 spike/J = 5.6 fJ/spike, no derivation. OK.
- Lezmy 2021 (accepted ms.): ~12,000 Ca2+, ~4,000 transmitter molecules, ~400,000 Na+ and Ca2+, presynaptic share ~15 %, 3 Na+ per ATP, release probability often ~0.25. OK.
- Sourikopoulos 2017: "estimated in the 10 pJ range, from the ATP consumption"; 4 fJ/spike (simplified neuron). OK.
- Schneider 2018 abstract (Europe PMC REST): "roughly 10 fJ per synaptic event in the human brain". OK.
- SuperMind 2022: "typically requires on the order of 10^-14 J [7]", [7] = Dayan and Abbott textbook. OK.
- Liu 2023: "tens to hundreds of femtojoule", refs [16] Purves textbook, [86b] Moujahid et al., [118] Laughlin et al. 1998: "modelling papers" changed to "papers on the energy cost of neural signalling".
- Bohaichuk 2019: 0.5 MHz / 1.3 pJ vs 0.3 kHz / 100 pJ ("total pulse energy"); 93 fJ "to a 50 Ohm oscilloscope load" for the 300 nm device. The method for 1.3 pJ is not stated: now "very likely" the same definition.
- Yuan 2022: ~2.9 nJ = total energy (input voltage x output current) / spike number. OK.
- del Valle 2020: "energy consumption of 3e-9 J/spike", definition not stated: takeaway no longer calls it "total energy".
- Bersano 2026: "memristor energy ... 18 pJ per spike", obtained by voltage integration. OK.
- Arithmetic redone: 3.78 pJ; 8 pJ, 10.4-32 pJ; 113-1136 um2 and 43,000 um2; 1.33e5 ATP -> 13.3 fJ, x0.25 = 3.3 fJ; 20 W/5.6 fJ = 3.57e15/s, /1e4 = 3.6e11/s; 1e4 x 3.3 fJ = 33 pJ = 1.0-3.2 x (10.4-32 pJ) (text said "a few times": now "one to four times").

### Our data, recomputed from the raw files
- task_2_switch_sweep_r5c5.txt + _3cyc.txt (4 loops): V_set = 2.785 +- 0.092 V, V_reset = 0.287 +- 0.026 V, P before set 231-273 uW; 1/2 C (V_set^2 - V_reset^2) = 3.84 nJ at 1 nF (chapter 3.9 nJ, rounding of 2.79/0.29: OK).
- Oscillator model (RS 10 kOhm, C 1 nF, V0 4 V, R_H 40 kOhm, R_L 0.3 kOhm): t1 15.68 us, t2 0.80 us, f 60.7 kHz, supply energy 13.96 nJ per cycle. OK.

### Corrections made (minimal edits)
1. Open debate (c) and the energy Q&A said sub-pJ VO2 spikes exist only in simulation / "femtojoule neuron claims are simulations". False by the chapter's own source: Bohaichuk measured ~93 fJ (output pulse), and the examiners' group measured a few fJ per set event (Schmid 2024). Rewritten: output pulses ~93 fJ, single set events a few fJ, complete neurons with supply energy 18 pJ to nJ; only below 0.1 pJ per full spike from the supply are there only simulations. Takeaway 5, the table (93 fJ added to the CNT-VO2 row) and the paragraph after the table adjusted the same way.
2. The "5.6 fJ is a synaptic-event energy" was stated as fact (takeaway 2, row C of the table, paragraph (C), ourlab, Q&A "5.6 fJ or 4 pJ?"). Yi call it per spike and the MAC convention is only for plotting against digital chips. Now: "has the size of one synaptic event (our reading)"; "i.e. it is a brain-wide operation count" removed.
3. Talk sentence: "the femtojoule figures one reads are per synaptic event" limited to the brain-level figures (5.6, 10 fJ), so that it cannot be turned against the group's own fJ switching.
4. Ourlab: "f = 61 kHz, consistent with the order of 100 kHz of the report" contradicted LAB_CONTEXT and G3a-c (55-60 kHz, the report neglects the HRS leak): corrected.
5. Thermal paragraph: "HRS at the set point corresponds to 45-50 C" -> about 44 C (G2a: T_eff = 44.3 +- 0.8 C; my own Arrhenius estimate with 0.24 eV from 41.8 kOhm at 33 C gives 43 C at 31 kOhm).
6. A3.json exam answer on spike energy corrected in the same sense.
7. Open debate (c) (verifier's own first rewrite) no longer calls Bersano 18 pJ and del Valle 3 nJ "supply energy": 18 pJ is memristor energy, del Valle's definition is unstated, only Yuan counts total input energy; the statement is scoped to this chapter's sources.

### Still doubtful / not fixed
- The synaptic-event reading of Yi's 5.6 fJ remains our inference (now labelled). The ion-count estimate treats all 4e5 ions as Na+ and one release site per synapse (Lezmy notes >6 release sites per connection in rat cortex).
- 8.6e10 neurons stays \unverified; Attwell & Laughlin 2001 not opened for the ion counts.
- Thermal paragraph still offers "or the field helps"; G2a finds the HRS non-linearity is Joule heating with no field term needed (a hot spot is the remaining inference). Not part of the repair; left for the owner.
- Chapter C3 (benchmark table, line 115) lists a VO2 LIF neuron at 0.34 pJ/spike, below the 18 pJ lowest complete neuron in A3's sources; not verified here, not imported into A3 (still above the 0.1 pJ target).
- Chapter is 15 pages (brief: core topics up to 10).
- Other chapters edited by the repairer were not changed by me (not my files). Same flat wording "per synaptic event" for Yi's 5.6 fJ in A1 lines 150, 191, 210, C3 lines 9, 136, 173 and G3c line 196 (suggest "the size of a synaptic event, our reading"); F2 line 143 already says "have the size of". D5 needs no change.

## Doubts raised in proofreading

- Table: thermal-neuristor integration time R_th C_th ~ 10 ns vs warm-up 130-70 ns and ~0.8 us integration of a pulse train: different quantities. del Valle et al. (p. 4) estimate R_th C_th ~ 1e-8 s; the 70-130 ns are measured warm-up times (Fig. 3a), the 0.8 us the integration over several pulses (Fig. 3b). Consistent with the source: left.
- Measured VO2 neuron energies "about 0.1 pJ to 3 nJ" vs "93 fJ" in the takeaways: 93 fJ = 0.093 pJ, i.e. about 0.1 pJ (the Bohaichuk 300 nm device), not the VO2-only 100 pJ nor Yi's target. Not an error: left.
