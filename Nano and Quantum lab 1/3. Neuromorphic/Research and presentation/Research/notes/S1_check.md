# S1 check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/S1_open_points_answered.tex` (synthesis of the seven open points).
Final build: `check_chapter.sh S1` -> CHAPTER OK, 16 pages, no overfull boxes. The only `??` are the 23 cross-chapter
`\ref{ch:..}`, which resolve in the full build. The page with Table S1:tab:summary (p. 2) and pages 3 and 12 were
viewed after the edits: the table is intact, with no overflow.
Note: while this check was running, another agent (consistent with the 10:25 correction) rewrote the
"Chip identity" bullet to give the manual's Fig. I.3.1b stack (Pt 60 nm / Ti 5 nm, gap about 30 nm, VO2 50 nm, SiO2).
I checked that bullet against the manual crop (`_workstation/manual_fig_I31_device_stack.png`). It is correct, and I
left it as it is.

## 1. References
- All 33 `\cite` keys exist in `bib/S1.bib`. Each entry is byte-identical to the entry in at least one topic-chapter
  .bib (script comparison). `tisbaa275rtd` has an empty year, which gives a BibTeX warning; it was copied that way.
- `muraoka2002metal` has no local PDF. Its 341 K is backed by `cao2009strain` (p. 3-4, "T_C0 = 341 K"), which is cited
  beside it.
- Every key matches its statement (checked in the PDF where one exists; zimmers2013role and delvalle2019subthreshold
  are abstract-only and the chapter says so).

## 2. The statements checked in the source PDFs (papers.py text / pymupdf grep)
1. Posa 2023: Tc = 66.22 C; cooling 7.2 C lower; "slightly shifted to a lower value"; P_set extrapolates to ~80 C;
   alpha 0.9-1.07 at 0.05-0.4 V; "stable electrical switching could be induced in all cases"; Vset rises with gap and
   varies more between substrates. Fig. 6a was viewed as an image: ~1.7 V (red, ~30 nm) to ~4.8 V (~75 nm), 1.7-3.5 V for
   20-40 nm. OK.
2. Posa 2021: 55-57 / 43-45 C (p. 4), 49 +- 7 C; causes non-stoichiometry, SiO2 stress, small grains (p. 3); grains
   100-200 nm (p. 5). OK.
3. Park 2013: 65.0 +- 0.1 C; chain-axis change alpha_M1R = 0.0098 (about 1 %). OK.
4. Wei 2009: 65.7 +- 0.2 C. Park and Wei are both from Cobden's group (author lists p. 1), so "one group" is OK.
5. Pouget 2021: 340 K; Cao 2009: 341 K. OK.
6. NI myDAQ: 2 kOhm range 0.8 % + 3 Ohm (Table 7). The arithmetic gives 12.9 Ohm / 3.85 Ohm/K = 3.3 K. OK.
7. Kumar 2013: "could grossly underestimate the switching temperature". OK.
8. Kalcheim 2020: VO2 wire switches "solely by Joule heating"; V2O3 switches after Delta T = 0.3 K. **But** the abstract
   says non-thermal switching occurs in both materials, controlled by defects (irradiation). The wording was corrected.
9. Schmid 2024: 600 ps recovery with a 20 ps, 0.2 V probe, chosen "to minimize the impact of the readout pulse in
   maintaining the LRS"; switching onset at V_In ~ 1 V; DC set/reset ~550/250 mV. OK.
10. Pollner 2026: reset 4.4 / 9.6 / 28.8 / ">>100 ns" at 0.31/0.53/0.59/0.64 V; 54.4 ns with amplitude; RS > 4500 Ohm;
    406 kHz, 167 MHz; ~50 periods per run; "practically results in a 2V0 DC voltage". OK. "(stuck on)" was not in the
    source and was replaced by the paper's ">>100 ns".
11. Schmid 2026: Vset (Vreset) variation 1 % (2 %); order-of-magnitude noise increase near threshold, which "sets a lower
    bound"; 3 ns readout "short in relation to the thermal time constant"; 100 us at 50 mV between shots. OK.
12. Maher 2024 SI table: VTL/VTH 0.46/2.60 V at 220 K and 0.29/1.12 V at 300 K. Main text: up to nine oscillators. OK.
13. Siglent SDG1000X datasheet: max amplitude +-10 V (20 Vpp, HiZ); "divided by 2 when applied to a 50 Ohm load". So the
    limit of 5 V into 50 Ohm, ~10 V on a high-R device, is sourced. The G2b checker had no source for it; this datasheet
    in S1.bib is one.
14. Bohaichuk 2019: 17 ns and 0.24 ms decay constants; CNT device with ~1000x smaller heated volume shows "nearly
    negligible transient dynamics". OK.
15. Samizadeh Nikoo 2022: first t_inc ~1.4 us, 10x shorter after a 10 ms rest. Csontos 2023: resolves R <~ 20 kOhm.
    Carapezzi 2023: 41.7 kHz (5 nF) to 221.4 kHz (500 pF), thermal time 2.23e-7 s. Yi 2018: 98-100 % of 576, CV 7-13 %.
    Chang 2019: bare film invalid after 15 days at 60 C / 90 %. Mani 2007: sapphire, base resistance rises with cycling,
    grain-size reduction is an interpretation. Bidoul 2024: 210 nm grains, two Gaussians (2.04/2.20 V), drift
    ~0.001 %/cycle. Cheng 2021: orientations change after each switch. Kepic 2026: 4 C loop, IMT below 60 C. Lopez 2002:
    up to 50 K. Gildor 2026: no memory at tau >= 500 ns. Rocco 2022: incubation diverges at threshold, stochastic.
    Sood 2021: delay law in SI Eq. S16 (via B4 and its checker). All OK.

## 3. Our measurement (LAB_CONTEXT.md, Lab Report main.tex, raw files)
All of these agree with the report and LAB_CONTEXT:
- V_set / V_reset; the four loop values and currents (report l. 448-451); 52.3(4) kOhm; <=0.20 mW at 4 V
- 54.3 / 71.5 kOhm (+32 %); T_IMT 60.7 / 58.1 C; 61.7 / 58.3 C steepest; the +-1 C quoted (l. 227)
- "self-heating is small ... at most 10 uW" (l. 255); 61/59 Ohm metallic; pulse table 51(2) / 51.0(4) / 9.0 / 67(1) kOhm
  (l. 322)
- "near 22 kOhm ... 30 ns ... 6 kOhm"; t50 values; "triggered mainly by this self-heating" (l. 55)
- 11 us and "order of 100 kHz", with the note that the estimate neglects the HRS current (l. 497-499)
- The manual's "primarily caused by self-heating" (Fig. I.3.1 page crop).

Own spot check of `task_3_r5c5_RT.txt`:
- Power at the 1 kOhm crossing: 8.8 uW. OK.
- Time above 50 C: 365 s (6 min). OK.
- Cooling/heating branch ratio: 1.43-1.56 for 30-50 C. S1 said 1.41-1.52.
- Ramp rates: heating 6.0 K/min. Cooling 3.5 K/min over 50-63 C (S1's stated window), 4.6-4.8 K/min over 50-60 or
  55-61 C. **S1's "4.4 K/min, 50-63 C" was not reproduced.**

## 4. Re-analysis and simulation chapters (G2a, G2b, G3a, G3b, G3c) against their checkers' reports
These are quoted as the checkers confirmed them:
- R_th 60(6) K/mW; T_eff 44.3(8) C; 135 K/mW; reset 201 uW; LRS 230.6 mV; the withdrawal of V_c > 79 V; V_c > 15 V
  model-free
- 12(3) % fall of R5C5 (raw 12-20 %); 2p2 at 2.3 / 3.8 mW; tau > 5 us (> 12 us G2a)
- t0 = 100(10) ns, V_h not shown by the data (chi2 12.2 vs 10.6)
- 53 / 52.4 kHz; 43-63 kHz over the drift; 27 kHz slow case; 6.4 nJ, two thirds; 61 Hz at 1 uF
- G3c's 45 kHz end may be "no oscillation"; G3b's 72 kHz after the thermal cycle.

Gaps that I corrected:
- The V_c > 29 V bound is conditional (G2a second pass). The caveat is added.
- The G3c caveat on the 45 kHz end is added to the defensible statement.
- "Energy per cycle": the device dissipates 6.4 nJ, and the supply delivers ~15 nJ (C1, G3a). S1 implied 6 nJ was the
  total cost.

## 5. What I changed (minimal edits)
1. Pulse power "1.5 mW" -> "1.5-1.6 mW" in takeaway 4, the table, the observation paragraph (with the reason: 51 vs
   54.5 kOhm) and the defensible statement. This agrees with `_consistency.md` (~1.6 mW) and with G2b (1.5 mW).
2. Oscillator "50-60 kHz" -> "55-60 kHz" in takeaway 6, the table and the statement, to match `_consistency.md`. Table:
   "seven estimates 51-62 kHz, consolidated 58 kHz" (C1). Energy: "~6 nJ in the device, ~15 nJ from the supply". The
   statement now says that at the highest V_set it may not oscillate. "Five calculations" -> "seven estimates".
3. Field term: the defensible statement's "at least two to three times weaker" was not supported by the model-free
   bound. 15 V against Posa's 7.9-9.6 V is only 1.6-1.9x in V_c. It was rewritten as the fit-free 1 V comparison
   (~10 % expected vs 3 % seen). The >29 V bound is marked conditional.
4. Ramp rates: corrected as listed in section 3. Lag arithmetic: 0.16-0.18 tau. The lag that turns a 7.2 C loop into
   2.7 C becomes about 25-28 s (was 26 s). The conclusion is unchanged.
5. V_set drift: "warming explains at most a quarter" -> about a tenth (net +0.4 K, -24 mV) to at most about a third
   (warming steps +1.1 K, -66 to -77 mV). Changed in takeaway 7, the body and the statement. "At constant set current"
   -> "nearly constant" (0.086 vs 0.094 mA).
6. The hour-later residue: "pulsed method, good to about 5 %" had no source and was removed. The text now gives G1's
   ~12 % (noise scaling at 51 kOhm) and the 2.5 % SMD offset, and calls the residue likely, not proven. Takeaway 7 and
   the statement are softened.
7. Kalcheim wording, as listed in section 2 (non-thermal switching in both materials with defects; VO2 only at higher
   doses).
8. Posa 2023 "no forming step" -> "no forming step is described (triangular sweeps of gradually increasing amplitude)".
   Statement: "operated without electroforming" (Yi 2018 is the explicit forming-free source).
9. "Hot spot 1.9 times the mean": now said to be the ratio of rises 34.8 / 18.4 K, not 135/60 (which is 2.25).
10. Pollner "(stuck on)" -> ">>100 ns".
11. Entering 4 V gives 8 V latch-up: qualified as holding for I_reset = 0.67 mA (three loops), not for 0.96 mA (one
    loop) (C1).
12. Branch ratio: "1.41-1.52" -> "about 1.4-1.55"; series-resistance comparison "1.40-1.68" -> "about 1.4-1.65" (own
    interpolation).
13. `notes/S1.json`: the same values were updated in `summary` and `problems`. These were the ramp rates, the 25-28 s
    lag, 1.5-1.6 mW, 55-60 kHz, "a tenth to at most a third", the ratio of about 1.4-1.55, the hour-later residue now
    marked uncertain, and the Maher 300 K row now verified. No other field was changed.

## 6. Checked and left unchanged (correct)
- Lag sign. S1 says a sensor trailing the chip narrows the loop, and that B1 and G1 have the sign reversed. This was
  settled by physics, not by a source. A trailing sensor reads low on heating and high on cooling, so the apparent loop
  narrows. S1 is right; B1 l. 156 and G1 l. 231 say lag widens the loop. B1 and G1 were not edited (not my files).
- Arithmetic checked:
  - sqrt(0.27 mW x 85 kOhm) = 4.8 V
  - slopes 12-25 %, 4-8x
  - 5.5 / 0.9 / 3.2 C against Posa
  - 5.6-8.5 K against crystal values
  - 129-144 K/mW
  - 2e-3 transmission
  - 0.5 nJ
  - 90 K and 200 K heating estimates
  - Thevenin 3.08 V / 7.7 kOhm
  - 89 kHz -> factor 1.5-1.7
  - -50 of -102 mV, -99 mV
  - rank-test p = 2/24
  - 3.3 % s.d. of the four V_set
  - the second relaxation law giving ~3 us at 2.2 V (b = ln(10.5)/16)
- No statement needed `\unverified{}`. Where a number could not be confirmed it was removed or softened instead.

## 7. What stays doubtful
- The range 55-60 kHz follows `_consistency.md`. G3a's own model (checker-confirmed) gives 52-53 kHz with 0.1 nF cable
  capacitance. Both are within the 45-70 kHz drift band; quote ~60 kHz, model, not measured.
- Whether about half of the 32 % rise remained after an hour depends on the uncertainty of the pulsed method at
  60 kOhm, which is not settled (2.5 % statistical in G2b, ~12 % by G1's scaling).
- 1.5 vs 1.6 mW for the R5C5 pulse depends on which resistance during the pulse is used; both are below 2p2's 2.3 mW.
- The figure readings (Posa Fig. 3a/3b/6a) remain readings.
- Muraoka 2002 was not read (no PDF); its 341 K is backed by Cao 2009.
- The hot spot, the field term near threshold and the cause of the V_set drift remain inferences from one device, as
  the chapter says.
- B1 and G1 still state the lag sign the wrong way round; the full build will show S1 contradicting them, and S1 says so.
