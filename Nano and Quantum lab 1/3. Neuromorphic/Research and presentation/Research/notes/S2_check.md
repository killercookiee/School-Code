# S2 check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/S2_question_bank.tex` (question bank, 130 `\QA` items, 36 pages built).

## 1. Build
`check_chapter.sh S2`: all cross-chapter `ch:*` references undefined (expected in the single build). The script
still ends with "CHAPTER HAS PROBLEMS" because of one overfull line (23 pt) in the **bibliography**: the URL/title of
`koomey2025electricity` ("BPC-Report-Electricity-Demand-Growth-and-Data-Centers-A-Guide-for-the-Perplexed"). The
entry is an unchanged copy of the A1/R5 entry (the brief forbids editing it), so it was left; it will appear in the
full build too and is a bibliography-style issue, not a chapter-text one. Pages 1-4 (takeaways, caution box, definitions table, first top-15 answers) looked at as images:
the definitions table (Table 1.1) and the caution box render correctly, no broken tables.

## 2. Citations
- All 151 cite keys exist in `bib/S2.bib`; every S2.bib entry is a byte-identical (whitespace-normalised) copy of an
  entry in a topic-chapter .bib.
- Every cite key was checked to occur in the .bib of at least one chapter the answer points to. Two misses fixed by
  adding the chapter reference: `maher2024cmos` (networks QA: + C5), `pollner2026vo` ("don't know" item 2: + C1).
  Hysteresis/lag answers now also point to W3, which holds the lag sign rule and lopez/kepic.

## 3. Source PDFs opened (papers.py text --grep), 15 statements that matter most
| Statement in S2 | Source | Verdict |
|---|---|---|
| Posa: V_set 1.71 V, T_c 66.22 C, 7.2 C hysteresis, ratio > 600, E_gap 565 meV | posa2023interplay p. 3 | confirmed |
| Posa: V_set grows with gap 15-75 nm | posa2023interplay Methods, Fig. 6 caption | confirmed |
| Posa: "V_set varies more between films than with the gap" | Fig. 6 caption says only "different colours = different substrates" | figure interpretation -> softened to "scatters between films (reading of Fig. 6)" (2 places) |
| Posa: P_set linear in T0, extrapolation does not cut zero at T_c (~80 C per B3/G2a) | posa2023interplay Fig. 2 text | confirmed |
| Posa: T_c slightly shifted down after electrical cycling | posa2023interplay p. ~5 ("phase change temperature slightly shifted to a lower value") | confirmed |
| Schmid 2024: 20 ps, < 1.7 V, 15 ps incubation, ~5 fJ (~1 fJ Joule, ~4 fJ capacitive), HRS within 600 ps, 60 GHz | schmid2024picosecond | confirmed; 256 GSa/s = 3.9 ps sampling confirmed |
| Schmid 2024: ionic switches show exponentially decreasing incubation with voltage | schmid2024picosecond p. 7 | confirmed |
| Pollner: 167 MHz record, > 4500 Ohm for oscillation; relaxation 9.6 ns (0.53 V), 28.8 ns (0.59 V) | pollner2026vo p. 8 | confirmed; **"no reset at 0.64 V" was wrong**: source says >> 100 ns -> corrected |
| Schmid 2026: noise rises by an order of magnitude near set/reset; V_set ~1.2 V; 1 % (2 %) cycle-to-cycle variation | schmid2026voltage | confirmed |
| Posa 2021: 49 +- 7 C; 400 C, 3.0-3.5 h window | posa2021rational abstract | confirmed |
| Aguirre: ADC up to 70-90 % (of on-chip crossbar + periphery) and 80-88 % of energy | aguirre2024hardware | confirmed |
| Fehervari: optimum dG/G ~ 13.8 %, P_conv 1.5 % -> 40-50 % | fehervari2024noise | confirmed |
| Maher: C_c ~1 % of C, 10 cycles, 13 uW / < 1 us projection, eta > 0.4, FPGA 16,384 nodes 1200 us (their Table 1) | maher2024cmos | confirmed |
| Kumar 2017: ~400 K Poole-Frenkel NDR vs ~1000-1100 K Mott | kumar2017physical | confirmed |
| Davies: "modest if any benefit", 6e4 lower EDP than GPU (MNIST-type problem) | davies2021advancing | confirmed |
| Yik: Xylo 33.4x less energy, 60.9x less power (-> ~1.8x latency, "about twice") | yik2025neurobench | confirmed |
| Sze: ~200x DRAM vs MAC | sze2017efficient | confirmed |
| Hillman: > 500:1 at 50 GHz, 40 THz cut-off, 0.2 dB, 21(.5) dB, CMOS ~6:1 | hillman2014ultra | confirmed |
Other literature numbers were checked against the topic chapters only (B1, B2, B5, B7, B8, C3, C5, D5, E5, F2, W3,
_consistency.md): all agree (strain 12 K/GPa -> 0.5-0.7 GPa, W 20-26 K/at.%, latent heat 5.0 kJ/mol ~2x sensible heat,
L = 0.11 L0, tau = r^2/(3D) = 0.2 ns at 25 nm, mica 5-10x, Crunteanu 1.6e7 / 2.6e8, cooling 400 to < 1000 W/W,
2-4 mW cryogenic estimate from F2, 4 fJ / 35 um2 CMOS neuron, Fang 0.34 pJ, Hala Point, IEA/Koomey/Andrae).

## 4. Our measurement (LAB_CONTEXT.md, lab report main.tex)
Checked: V_set/V_reset 2.79(9)/0.29(3) V (own recomputation: mean 2.785, s.d. 0.091, s.e. 0.046, slope -69.1 mV/loop,
residual 25 mV with 2 dof), I_set 92(4) uA, P_set 0.26(2) mW (loop 1 0.273, loop 4 0.231 mW, -15 %), T_IMT 60.7/58.1 C
+-1 C, 0.26 C sensor resolution, 54.3(3) -> 71.5(5) kOhm (+32 %), 20-sample averages, SMD 5.17/5.20/5.04 kOhm and 5.19
without zero correction, the first-shot 4 V range (+-40 % -> +-2 %), clipped CH2 on R5C5, step at 2.0 V drive, R5C5 pulse
table 51/51.0/67 kOhm. Arithmetic re-done: 4.3 kOhm criterion, 11.2 us / 89 kHz, 3.85 nJ, 1.84 mA, sqrt(0.27 mW x 85 kOhm)
= 4.8 V, 16 V^2/66 kOhm = 0.24 mW, 2x10^-3 transmission, 10.11 V, PT-1000 +-3.3 K and 0.26 K/Ohm, 0.7 m edge, R_th error
budget sqrt(4^2+7^2+5^2) = 9.5 %, -2.2 %/K x 2.79 V = -61 mV/K, 3.8 K for 0.23 V, hf/kB = 0.29 K at 6 GHz, Phi0 Ic = 2e-19 J,
115-400 and 900 ratios, reservoir theta 24 ns, 10^4-8x10^4 compression.

## 5. Analysis chapters against their checkers' reports
- G2a (checked): numbers quoted correctly (E_a 0.243 eV, R_th 60(6), T_eff 44.3(8), 0.9/5.2 %, 3.2(6) % and V_c > 15 V,
  230.6 mV, 201 uW, -2.2 %/K). Brought in line with the checker: "is Joule heating" -> "mostly Joule heating" (takeaway,
  QA 1); hot-spot factor "two to three times" -> "about twice (135/60; size and temperature not fixed by the data)";
  Posa V_c range 8-9.6 V at 30-50 C (checker's figure reading); Posa's -2.0 %/K labelled as read from their Fig. 2;
  the LRS +-1.2 mV labelled as s.d. of the points.
- G3a, G3b, G3c (checked): frequency now "about 55-60 kHz" (G3a 53, G3b 61, G3c 60) in caution box, takeaway and QAs,
  matching _consistency.md; G3c/G3a caveat added that at V_set = 2.90 V there may be no oscillation (4 V only ~0.4 V
  above the window edge). Drift detuning 8 % x 3.3 = 26 % -> "about 25-30 %". 16 kOhm / twice the set current (G3a),
  10 % mismatch needs C_c/C >= 10 % (G3b), rheobase 92 vs 70 uA (G3c) confirmed.
- **G2b has no checker's report.** The chapter said G2a, G2b and G3c were unchecked; corrected: only G2b is, and the
  How-to-use paragraph now lists the G2b numbers that are unconfirmed. All G2b numbers quoted in S2 match the G2b text.

## 6. What I changed (minimal edits)
1. Takeaways: 129 -> 130 questions; G2b unchecked; "three corrections" -> two corrections plus the disputed pulse result.
2. **R5C5 9 V pulse.** S2 presented G2b's "R fell by 12(3) %, the report's 'no change' was wrong" as a settled
   correction (takeaway, caution box, top-15 QA 2, "anything to correct" QA). It rests only on the unchecked G2b and
   conflicts with checked G3a (< ~10 % at 2 sigma against the pre-pulse) and G2a (report equal within ~4 %); against
   G2b's own corrected pre-pulse (59.6(36) kOhm) the fall is not significant. All four places now state the
   disagreement; the advice to the student is "at most a small change, far too little heating to switch".
   R5C5 pulse power "1.5 mW" -> "about 1.6 mW (1.5 with G2b's corrected R)".
3. **32 % question**: "an hour later the device read 51 kOhm, so the rise had gone" contradicted S2's own statement
   that this pre-pulse value is biased low (G2b: ~62 kOhm same hour; report: 67 kOhm after the pulse), and "an hour
   later" is not in the report. Rewritten: the rise had at most partly gone; a permanent change is not excluded.
4. Ti/Pt devices of the group (schmid2026voltage) added to the electrode caution item and the chip QA (consistency §6.4).
5. Thermometer lag: S2 said a lag "widens" the loop. The sign depends on which lags (W3's sign rule; checked by
   derivation: a sensor that lags the chip narrows the apparent loop, a chip that lags the sensor widens it). Fixed in
   the T_IMT QA and the ramp QA. Note: G1 line 231 states that a lagging thermometer widens the loop, which is the wrong
   sign for that wording; not my file, reported here.
6. Arithmetic: ratio "1.05/0.12 = 8.5" -> "8.5 from unrounded values (1.05/0.12 rounds to 8.8)"; energy ratio
   "10^4 to 10^5" -> "5x10^4 to 2x10^5" (223 pJ and 0.99 nJ against 5 fJ); "power, not energy" -> "power or voltage"
   (G2b's wording, which keeps the field-assist option open).
7. Pollner 0.64 V: "no reset" -> "far above 100 ns".
8. Activation-energy caution item: 0.25 eV is B1's fit to 50 C, not a two-point value.

## 7. What stays doubtful (student should not lean on these)
- Every G2b number (parasitic kernel, 12(3) % fall, 26.9 kOhm, 2.4/3.8 mW, 223 pJ, 0.99 nJ, 304 pJ, t_inc 78(3) ns,
  2.6(7) K/mW, tau > 5 us, beta 1.8, t0 / V_h / 0.57 mA, 10-16 V, "five times hotter"): plausible and internally
  consistent, but no independent re-derivation exists.
- Whether R5C5 changed at all during the 9 V pulse (G2b vs G3a/G2a, above); and whether the post-cycle +32 % recovered.
- Hot-spot size and temperature; a weak field term (V_c ~ 20 V) is not excluded (G2a).
- The 45 kHz lower end of the oscillator range (could be no oscillation).
- Posa figure readings (V_c, -2.0 %/K, scatter of V_set between films).
- The bibliography overfull line (koomey2025electricity URL) that keeps check_chapter.sh from printing CHAPTER OK.

## Addendum
- The koomey2025electricity entry is identical (md5) in A1, R5, S0, S2 and S4.bib, so the bibliography overfull line is
  shared by every chapter that cites it; it cannot be fixed by choosing another copy.
- The lab report never states a temperature for the set point; the takeaway now attributes "45-50 C" to earlier
  chapters (old LAB_CONTEXT wording), not to the report.
- S2 has one table (Table 1.1), viewed on page 3: renders correctly.

## Verification of the update (independent verifier, 25 Nov 2026)
Scope: the material listed in `S2_update.md` (reworked top 15, new and merged thematic items, caution box,
definitions table, takeaways, how-to-use paragraph). No earlier version of the file exists, so the whole bank was
read and every item that draws on W1-W4, X1, X1b, X2, G2b, S1/_settled.md or the repairs (C1, B8, G1, B3, B4, A3,
C5, B2, D2) was checked against that chapter's text AND its checker's / repair verifier's report.

### Citations
- 166 cite keys, all in `bib/S2.bib`, no unused entry; every S2.bib entry is identical (whitespace-normalised) to
  the entry in at least one topic-chapter .bib (script check). For every answer, each cited key occurs in the .bib of
  at least one chapter that the answer points to (script check): no miss.

### Against the source PDF or our raw data (the items that matter most for the talk)
Pollner 2026 (local arXiv copy): 2V0 from the reflection at the series resistor (p. 4); RS > 4500 Ohm (p. 2); ~50
periods "to avoid sample degradation" (p. 10); offsets 0.31/0.53/0.59/0.64 V give 4.4 / 9.6 / 28.8 / >>100 ns (p. 8 and
Fig. 5 caption); 1 pF restores oscillation at d = 1.5 mm (Fig. 4e, SI S3-S4); 75-100 MHz routine, 167 MHz relies on
fine interplay (p. 6/9). The 35 % / 50 % / 20 % statistics are not in the local preprint; X1b's checker confirmed them
in the published version (p. 9) and they were accepted on that basis.
Siglent SDG1000X data sheet: 16 kpts waveform length. Schmid 2026: V_set (V_reset) spread 1 % (2 %); the paper's own
words are "an order of magnitude increase" of the noise (S2's "factor 4 to almost 10" follows W4's checked figure
reading, which is the safer number to say). Kepic 2026: 4 C hysteresis, IMT below 60 C. Park 2013: 65.0 +- 0.1 C.
Posa 2021: 49 +- 7 C, 56/43 C, oxygen vacancies/V3+. Molnar 2026: output spikes 13 ms later because of the low-pass
filter; 99 -> 98 % with the extra failures from a partial set of the Ta2O5 device. Torok 2026: +3 % (467 -> 481 Hz) at
37 C, attributed to the decreased HRS; ~640 uW for 16 channels, ~40 uW amplifiers; C = 611 nF. Maher 2024 SI Table S1:
VTH/VTL 2.60/0.46 V (220 K) to 1.12/0.29 V (300 K), no oscillation at 320 K, the quoted reason for 220 K. Sharoni 2008:
exponent 2.45. Topalian 2015: thermal time constant > 1000 s. Kumar 2017: uniform with a current source, filament with
a voltage source.
Raw data (read only): V_set 2.896 / 2.797 / 2.775 / 2.673 V, current before the set 94.4 / 93.8 / 95.0 / 86.6 uA,
P_set 0.273 -> 0.231 mW (-15 %); reset at 0.668-0.674 mA and 201-202 uW in three loops; loop-1 two-level event at
1.878 V bias, 45 -> 33.0 kOhm, 41 -> 57 uA, back to 39.7 kOhm at 2.70 V drive, 2.2 s later; silent devices 0.17-0.20 mW
at 4 V, resistance drop 3-9 % depending on the zero-current offset (S2's "3 to 8 %" accepted). R2C5: 2.0 V entered = 4 V
on the device (report table), so 16 V^2/66 kOhm = 0.24 mW is right.

### Against the chapters and their checkers (all agree unless listed below)
W1 (window 3.7-7.0 V EMF, 1.85-3.5 V entered, 0.4-0.9 V / 8-18 mA spikes, 546 us / 29 periods, shunt 11-38 %, 14 %
jitter), C1 repair and its verifier (4.3 kOhm, 89 kHz, 3 V / 7.5 kOhm, 58 +- 4 kHz, 45-70 kHz, dlnT/dlnVset 3.3,
27 kHz / 4.5 V scenarios, ~100 kHz at 5 V), X1b (4.5 kOhm, LRS 0.6-0.7 V, 1.6x, 5-8 MHz, 75 MHz, 47.7 MHz, 13 ms,
640/40 uW), G2b and its check (beta 1.8, 7->16->30 kOhm, tau 90 ns, 13 shots, t0 100(10) ns, ratio 8.5/7.8, 12(3) %,
62.1(15)/54.5(8) kOhm, -15 %, 26.9(7) kOhm, 2.4/3.8 mW, 223(13)/~310 pJ, ~1 nJ, 19 % / 7 K / 36 K, 12(2) V, 10-16 V,
kernel 1 mV/V, 25-35 ns, 1 pF, 7.0/7.2 kOhm, 112(23) ns, 2.6(7) K/mW, 0.08(2)/mW), G1 repair (9.05(9) V, 0.164 mA,
26 shots within 2 %, 5.1-10.1 V, 10.2 V), B4 repair and verifier (13.9, 1.05/1.06/1.65 us, < 40 ns, 1.2-3.8 mW,
<= 0.2 us, Sood 36 us), B3 repair and verifier (0.9 vs 5.2 %, 10.5 %, 3.2(6) %, V_c > 15 V vs 7.9-9.6 V, "at least about
1.6 times weaker", 170-320 nm as own estimate), W2 (230.6(12) mV, -2.4(7) Ohm, 452 -> 133 Ohm, 2e-4 V^2/K, -300 Ohm,
1.32 mA), W3 (0.16 K/s, 28-30 s, minimum after the sensor maximum, 63.6 C minor loop, 1.4-1.5x, 50 K / 4 C / 16 K /
20 K), X2 (5.17(3), 23 Ohm, 2.3822, 5.04(9), 1.5 %, 1.4 sigma, +-3.4 K, 0.35 K, 60.4(21) C, 6.5(21) K, worst case still
below, +-0.01 us, 5 ns, 41 %, 30-40 / 50-60 ns), W4 (195 uV, 1.7e-2, 1.2 uV, factor 1.3-5, 3.4 %/K, 3 mK), B8 repair
(0.54 / 0.24 vs 0.19-0.20 mW, micrometre region), B2 repair (0.17-0.20 mW, 67-76 %), C5 repair, A3 repair (2.36e8 Na+,
3.8 pJ, 3.6e15/s, 1.3 pJ-3 nJ, 0.34 pJ), D2 repair (Huang Table 1, Fig. 4, 16-64 states). Our measurement statements
agree with LAB_CONTEXT.md and the 18 settled statements (oscillator range, 9 V delivered, 12-20 % fall, 2p2 data of
the supervisor, no R5C5 thermal time, no holding level, three thermal resistances, lag sign, +32 % half still there,
energies 3.85 / ~6 / 14-15 nJ, stack). S5 was rightly not used (its check appeared after the update).

### Corrected (minimal edits)
1. Top 15, relaxation answer: "the data do not show a level above which the device would stay on, as your 0.64 V
   trace does" attributed a holding level to Pollner's paper, which reports only a reset ">> 100 ns" at 0.64 V. Now:
   "...would stay on; in your paper the reset at a 0.64 V offset becomes much longer than 100 ns". "Because our chip
   heats a larger region" (2p2's time scale) -> "probably because the longer, higher-power pulse heats a larger region
   of 2p2".
2. Top 15, comparison with the RS-C oscillator: "our 50 to 65 kHz" -> "our leak-including 58 kHz" (settled #1).
   "Your fast devices have Vset < 2.5 V (about 35 % of them)" (ambiguous) -> "your fastest oscillators come from the
   devices with Vset < 2.5 V, about 35 % of them" (X1b / Pollner p. 9). "Caps f near 5 to 8 MHz" marked as read
   from his Fig. 2a (X1b, C1 check).
3. Top 15, Task 5 answer: the 0.4-0.9 V / 8-18 mA spike height is labelled "own model" (W1 check: rests on an LRS at
   mA currents never measured).
4. Thermal-resistance answer: \cite{kumar2013local} was attached to "we measured 0.19 to 0.20 mW"; moved to the
   statement it supports (averaged temperatures underestimate the switching temperature, as in B8). "2.6(7) K/mW ...
   which is why the 9 V pulse failed" over-attributed a 2p2 number: now "within a 133 ns pulse of device 2p2 ... a
   pulse heats far less per milliwatt than the DC sweep, one reason the 9 V pulse failed"; caution box likewise names
   device 2p2.
5. Constant-I_set answer: "the current before the set stayed near 0.094 mA" holds in three of four loops (raw: 87 uA
   in loop 4); said so.
6. Cochlear-encoder answer: "not tested in the paper" wrapped in \unverified{} as in X1b.
7. Pt-on-SiO2 answer: "an RS limit near 4.4 kOhm" (X1b's blend of two values) -> "4.3 kOhm against your 4.5 kOhm".

### Build and pages
check_chapter.sh S2 -> CHAPTER OK (42 pages). The one overfull line is the unchanged koomey2025electricity URL in the
bibliography (shared entry, see above). Pages 3, 4, 12, 16 and 21 (definitions table, top-15 answers, Pt-on-SiO2 answer,
thermal-resistance answer, applications) viewed as images: table and boxes intact, nothing sticks out.

### Still doubtful
- The 35 % / 50 % / 20 % statistics of Pollner rest on X1b's reading of the published version (not in the local
  preprint).
- Everything in the earlier list (holding level, 223 vs ~310 pJ, slow DC path of R5C5, parasitic origin, hot-spot size,
  own-model numbers of Task 5, the 45 kHz end possibly "no oscillation") stays as stated in the chapter.
