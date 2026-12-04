Note (coordinator, 25 Nov): the device stack IS documented in the manual's Fig. I.3.1b; see _consistency.md

# B3 independent check (25 Nov 2026)

## Build
check_chapter.sh B3 : CHAPTER OK (13 pages; longer than the 4-10 page guide, not shortened as instructed).

## References (14 .bib entries)
All 14 re-fetched with doi2bib.py (13 DOIs + arXiv:1601.06246): title, first author, year, journal, volume, pages identical to the entries. All \source{} labels match their entries. No entry removed.

## Claims checked against the source (local PDF text or abstract)
- Posa 2023 (PDF): Ti/Au 10/50 nm, gap ~30 nm, 100 nm V oxidised 400 C 4.5 h (p.2, Methods); V2O5 180+-10 nm, VO2 30-50 nm (p.2-3); Tc 66.22 C, hysteresis 7.2 C, ratio >600, Egap 565 meV (p.3); Rs 380 ohm, 0.2 s sweep at 1 s, Vset 1.71 V, 1e4-1e5 cycles (p.3); 30.4-66 C range, Iset ~40 uA, Pset linear, zero at ~80 C (p.4, Fig.2); field >0.5 MV/cm (p.4); alpha 0.9-1.07 (p.5); d_eff 99.5 nm (p.5,7); kappa_VO2 3.5/6 W/mK (Methods); combined model fits 30.41-56.06 C (Fig.4 caption); Vset rises with gap 15-75 nm (p.3). The Methods/Fig.6 swap of alpha=2 and 0.5 between Poole-Frenkel and phonon-assisted tunnelling is real (main text p.5 vs Methods 4.2).
- Posa Fig.2d: Pset ~65 uW at 30 C and zero near 80 C read off the figure image; Fig.4c: R 61 -> ~42 kOhm at 1.5 V, tip 58.2 C (figure image).
- Kalcheim 2020 (PDF): kappa ~45 uW/K (VO2), 21-24 (V2O3); dT 0.3 K; 5-8 uW independent of T0; 21 uW/K needed; 5.2 V, 1.5 MV/m, 6 uW at 105 K; Zener 70-400 MV/m, fields <3 MV/m; Ga irradiation; nanowires 85-100 nm.
- Kumar 2013 (PDF): L,W = 16,8 um, T_IMT 340 K, >1 mA, V_ON falls monotonically, 1 K / 2 um IR resolution, up to 45 K jump, 15 K drop, STXM 30 nm, "grossly underestimate", Pt electrodes.
- Rischau 2024 (PDF): 5-10x power (p.3), k 46.06 and 0.54 W/mK, 120 nm, 6.6 um, rho ratio ~3000/~1000, 2 ms pulses, no ion migration (p.1).
- Pergament 2016 (PDF): critical-temperature model, IR confirmation, Mott criterion 0.25, nc ~3e18 cm-3, mu 0.5, fields >1e5 V/cm below 200 K.
- Kim 2004 (PDF): 0.018 % holes, micro-Raman without structural transition.
- Goodwill 2019 (PDF): TiN/TaOx/TiN, no adjustable parameters, multivalued I-V, 0.1-1 us.
- Pofelski 2026 (PDF): 4.54 nm/ns, MHz-GHz, kHz to GHz, nuclei beneath electrodes.
- Abstracts only (OpenAlex / arXiv / search): Zimmers 2013, Li 2016 (six decades incubation, "no evidence of electronic effects"), del Valle 2021, del Valle 2019 (50-150 ns, ms), Brockman 2014 (150 ps), Kisiel 2025 (preprint + OpenAlex abstract). All agree with the text.

## Arithmetic redone (lab data and script re-run)
Rth = 33.7 K / 0.262 mW = 1.29e5 K/W; 1/45 uW/K = 2.2e4; (66-30)/65 uW = 5.5e5; 262/65 = 4.0, 2.79/1.71 = 1.63; Ea = 0.293 eV (script), 2Ea = 0.59; dlnR/dT = 0.0335 /K, 5 % -> 1.5 K; 128.6 K/mW; LRS 0.29 V x 0.67 mA = 0.19 mW; RLRS 0.13-0.45 kOhm; Teq 44.1 C / 43.2 C; first-loop jumps 45 -> 33 -> 23 -> 40 kOhm, Teq 52 C; fields 93 and 28 MV/m. All agree with LAB_CONTEXT.md.

## Changed
1. Open point (i): "Posa fields of order 0.3 MV/cm" was wrong. Posa Fig.3b gives Ec = Vc/99.5 nm of about 0.8-1.0 MV/cm at room temperature, ~0.3 MV/cm only near 62 C (read off plot). Now stated so; this puts Posa's fitted field inside Kalcheim's Zener range (70-400 MV/m), so the contrast is with Kalcheim's much lower switching fields, not with Posa's.
2. ourlab box: "51 K/mW" slope replaced by 53 K/mW (linear fit of the data, 0.05-0.2 mW; the slope depends on the range, whole sweep average is 67).
3. Takeaway 5: "A hot spot ... explains this" softened to "can explain this" (we did not image our device; the ourlab box already says field cannot be excluded).

## Figures
All four files exist, are legible and match captions (Posa Fig.2, Fig.4; Kalcheim Fig.2; own plot). CREDITS.json has all entries; Posa and Kalcheim licence CC BY confirmed (OpenAlex / PDF). Built pages 1 and 8 viewed: no broken table or margin overflow.

## Still doubtful
- Rth values are "effective" lumped numbers (R5C5 vs Posa vs nanowire); different geometries, order of magnitude only.
- Posa Pset (65 uW) and field numbers are read off plots.
- Zimmers, Li, del Valle 2019/2021, Brockman, Kisiel rest on abstracts only.
- Our T_eq argument mixes R(T) and I(V) taken a week apart with a sensor beside the chip; the LRS "filament widens" explanation is the chapter's own deduction.
- Rischau: abstract says switching time shorter on mica, body says comparable; the chapter follows the body.

## Verification of the repair (independent verifier, 25 Nov 2026)

Scope: the passages listed in `B3_repair.md` (subsection B3:ourdata, table B3:tab:field, the talk formulation,
takeaway 7, "What is agreed", open point (i), Posa source block "Trust", ourlab point 3, talk sentence, Q1, new Q2,
B3.json). Gap entry in `_gaps.json` (B3: quote G2a's test and limits, respectful wording, check the alpha swap): covered.

### Confirmed against the source (posa2023interplay PDF, papers.py text / rendered page 4)
- alpha convention: p. 5 "Poole-Frenkel ... alpha = 0.5, phonon assisted tunneling ... alpha = 2, Zener ... alpha = 1";
  Methods 4.2 (p. 8) "alpha = 2 (Poole-Frenkel conduction), alpha = 0.5 (phonon assisted tunneling)": the swap is real
  and is a swap of names only (the Fig. 6 caption plots ln(-ln(R/R0)) vs ln V and gives the same line values 2/1/0.5/0).
- Methods 4.2: alpha nearly zero below 100 mV, unity at higher bias, deviation above 400 mV "due to the increased Joule
  heating", and the "sensitive to preparation method and the material aspects" quote: verbatim.
- alpha 0.9-1.07 in 0.05-0.4 V (p. 5); deviations "only right before the switching events", Ec "presumably reduces
  locally at the higher temperature part" (p. 6): OK.
- Fig. 3b (rendered): Vc about 9.1, 9.6, 7.9, 8.8, 7.9 V at 30-51 C, 7.3 V at 56 C, 5.7 V at 62 C, 2.7 V at 66 C;
  Ec = Vc/99.5 nm -> 0.79-0.96, 0.57, 0.27 MV/cm. Open point (i) as corrected is right.
- Fig. 3a (rendered): 30.41 C trace starts just below 70 kOhm and ends near 43 kOhm at about 1.7 V -> ratio about 0.6: OK.
- Ti/Au on VO2 over V2O5: OK (also LAB_CONTEXT block of 25 Nov). doi2bib on 10.1021/acsanm.3c00150 reproduces the entry
  exactly; no new bib entries in the repair.

### Our data, recomputed from the raw file (own script, task_2_switch_sweep_r5c5_3cyc.txt, I0 = -0.33 uA)
- Drop of R at 1.0 V relative to R0 (mean of points 0.25-0.35 V, about 0.31 V): 3.06 / 3.48 / 2.97 % (cycles 1-3),
  mean 3.2 % -> "3.2(6) %" OK.
- R_set/R0: 0.569 / 0.560 / 0.612 -> 0.58 OK. P_set 263 / 264 / 232 uW, consistent with 258 +- 18 uW (4 loops).
- Scaling test, own selection (V > 0.25 V, P < 0.8 P_set, 384 points): rms 0.98 % (P), 2.13 % (V^2), 5.27 % (V),
  7.40 % (sqrt V): ranking and values reproduce G2a's 0.9/2.1/5.2/7.4 % (420 points, slightly different cut).
- Arithmetic: 1-e^(-1/9) = 10.5 %, 1-e^(-0.7/9) = 7.5 %, 0.7/-ln(0.956) = 15.6 V, 15 V/90 MV/m = 167 nm,
  29 V/90 MV/m = 322 nm, (60.7-25.9)/0.258 = 134.9 K/mW: OK.
- Offset-free bounds 11/29/42 V, 19 V at 2.4 sigma, withdrawal of 79 V: match G2a text and G2a_check.md.

### Corrected (minimal edits)
1. "At least two to three times weaker" (What is agreed, What this does and does not say, talk formulation, one
   sentence for the talk, Q1, B3.json summary) overstated the robust bound: Vc > 15 V fit-free against 7.9-9.6 V is a
   factor of at least 15/9.6 = 1.6 to 15/7.9 = 1.9. A factor of about 3-3.7 follows only from the offset-free 29 V
   bound, which G2a_check.md ("second pass") says holds only with the heating cubic fixed; its model-free headline is
   > 15 V. Text now says "at least 1.6-1.9" and gives the 3-3.7 with its condition. Q1 also said "at most ... weaker"
   (wrong direction): now "at least".
2. "135 K/mW, 1.9 times the mean 60 K/mW" was arithmetically wrong (135/60 = 2.25). G2a's 1.9 is the ratio of
   temperature RISES at the set, 34.8 K / 18.4 K. Rewritten so; B3.json key number corrected the same way.
3. "Boundary resistance tuned so that the hottest point reaches Tc at the measured Vset": the paper does not state that
   criterion; p. 6 says Rth "was set to obtain the same set voltage as in the measurement". Replaced by that quote plus
   the observation that the temperature maximum sits at the electrode tip (Fig. 4b).
4. Small wording: the Fig. 6 caption calls alpha = 0 "linear I(V) characteristics" (the word Ohmic is only in Methods);
   the > 400 mV Joule-heating remark refers to the two Fig. 6 devices, now said; ourlab point 3 now names both
   differences between 129 and 135 K/mW (ambient 25.9 vs 27 C AND P_set 0.258 vs 0.262 mW).

### Cross-chapter inconsistency (not my file, not edited)
- G2a (takeaway area, Step 3 conclusion "two to three times weaker", comparison text near l. 614, "what not to claim"
  near l. 662) carries the same "two to three times weaker" overstatement. Decided by G2a_check.md itself (model-free
  headline Vc > 15 V): the defensible statement is "at least 1.6-1.9 times weaker". G2a should be aligned.

### Build and pages
check_chapter.sh B3 -> CHAPTER OK, 15 pages. Pages 9 (subsection B3:ourdata) and 10 (table B3:tab:field, talk
formulation, ourlab start) viewed as images: table and text render correctly; the old 4.7 pt overfull box remains.

### Still doubtful
- The hot spot is inferred, not imaged; Posa's P_set 65 uW and Fig. 3 values remain plot readings.
- Whether the offset-free 29 V bound should be quoted at all (model-dependent); the chapter now labels it so.
- "Pt/Ti electrodes" for our chip comes from LAB_CONTEXT/manual; the published stack (Ti/Au over V2O5) differs, and the
  actual stack of chip VO2_Sp_150804_chip4 is undocumented.
