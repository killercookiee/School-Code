# G2a check (independent checker, 25 Nov 2026)

Chapter: `Research/sections/G2a_analysis_dc_thermal.tex` ("Our DC data re-analysed: is the set transition thermal?").
Final build: `check_chapter.sh G2a` -> 15 pages, CHAPTER OK, no overfull boxes.

## 1. Build
- Built OK at the start (14 pages). Fixed two overfull lines (E_a equation in Step 1 split over two lines; the
  sentence about the scripts) and an overfull table (Table "Predicted set voltage", now `\small`).

## 2. Scripts re-run from a clean shell
- `env -i ... run_all.sh` (g2a_01 to g2a_04): all ran. Every number in the text was found in the printed output
  (Ea 243.2, local Ea values, 292/261 meV, Rth 59.6 +- 2.5 +- 0.4 +- 3.9, T_amb 25.9, T_eff 44.3, 16.4 K, P_set 258 +- 18,
  theta_max 135, scaling table 0.92/2.07/5.22/7.44 % and worst deviations, 1 V check, PF slope 0.407, eps_r 1749,
  model C 3.15 V/139 uA/437 uW/52.3 C, model A rms 2.41-6.45 %, model B w 0.17/157/42, 222 uW, 2.69 V, profile,
  non-switching devices, LRS plateau, reset 201 uW, holding powers 540/239/205, V_set(T0) table, re-check table).
- The figure PNGs came out byte-identical to the versions before the check; arrhenius/lrs_vset/recheck JSON identical.

## 3. Independent re-derivation (own script, not the author's functions)
| Claim (place) | Own result | Verdict |
|---|---|---|
| Ea = 243 meV heating 28-42 C (takeaway 1, Step 1) | 243.2 +- 1.9 meV, n = 103; 254 meV without I0 | confirmed |
| Rth = 60 K/mW, T_amb 25.9 C, T_eff(set) 44.3 C (takeaway 2/3, Step 2) | 59.4 +- 2.2 K/mW, 25.96 C, 44.3 C, P_set 258 +- 18 uW | confirmed |
| theta_max = 135 K/mW | 134.8 | confirmed |
| LRS plateau 230.6 mV, dV/dI -2.4 Ohm, 378/223 points (Step 4) | 230.6 mV, s.d. 1.2 mV, -2.39 Ohm | confirmed; 1.2 mV is the s.d. of points, text now says so |
| reset 201 uW in three loops | 201.4, 202.1, 200.5 uW (cycle 2: 239) | confirmed |
| Model C runaway 3.15 V (Step 3) | 3.17 V, 139 uA, 440 uW, 52.5 C | confirmed |
| Pulse: 9 V, 1.6 mW (caution box) | factor 2 checked on R2C5 (2.0 V entered -> 2.01 V reference into 50 Ohm, so EMF = 2x); 8.98 V, 1.58 mW | confirmed |
| alpha = 2.2 +- 0.1 (Step 3 "Exponent") | single cycles 1.4-3.5 depending on the R0 window; +-0.2 % in R0 moves it by +-0.3-0.6 | **error bar not believable**, corrected |
| Vc > 79 V (takeaway 4, Step 3, table, QA) | lumped fit gives 1/Vc negative at 8 sigma -> misspecified model; offset-free quadratic test: Vc > 11/29/42 V (fit to 0.5/0.7/1.0 V), best 19 V below 0.5 V (2.4 sigma); fit-free from the 1 V drop: Vc > 15 V | **withdrawn**, replaced |
| Model B hot part reaches T_IMT at 2.69 V "within 4 % of the set" (Step 3, ourlab) | refit without the pre-set upturn: theta_hot unconstrained (80-250 K/mW within 20 % rms), crossing at 2.58 V | **not a prediction**, rewritten as consistency |
| tau > 25 us (caution box) | R "during" is a plateau average -> tau > 12 us, C > 0.2 nJ/K | corrected |

## 4. Statements about our measurement (LAB_CONTEXT.md, report main.tex)
- V_set 2.79 +- 0.09 V, V_reset 0.29 +- 0.03 V, 0.094/0.67 mA, 52.3/31 kOhm, LRS ranges, 4.3 kOhm, T_IMT 60.7/58.1 C,
  2.7 C hysteresis, 41.8 k/19.9 k, 54.3/71.5 kOhm, self-heating <= 10 uW (report l. 255): all agree.
- I0 = -0.33 uA: report l. 155 gives -0.36 uA from the SMD fits; the script uses -0.33 +- 0.05 (report's script
  make_figures.py l. 138). Offset-free fits of R5C5 give intercepts -0.25 to -0.36 uA: consistent.
- Pulse table (report l. 322): R5C5 51 +- 2 / 51.0 +- 0.4 / 9.0 V / 67 kOhm after. The 67 kOhm after the pulse was not
  mentioned in the chapter; added as an alternative explanation in the caution box.
- Report statement "averaged across the transition" (cycle 2) and the chapter's contradiction: confirmed by g2a_04.

## 5. References
All five entries checked with doi2bib.py (Crossref / arXiv): title, first author, year, journal match.
posa2023interplay (10.1021/acsanm.3c00150), schmid2024picosecond (10.1021/acsnano.4c03840), kalcheim2020non
(10.1038/s41467-020-16752-1), kumar2013local (10.1002/adma.201302046), pergament2016vanadium (arXiv 1601.06246).
Literature numbers checked against the PDFs in Research/papers:
- Posa p. 2-3: Ti/Au electrodes, triangular electrode, ~30 nm gap, VO2 30-50 nm on V2O5 (180 nm), Rs 380 Ohm,
  Egap 565 meV, Tc 66.22 C, 7.2 C hysteresis, V_set 1.71 V (first loop, room temperature), Iset ~40 uA: OK.
  p. 4-7: P_set extrapolates to ~80 C, alpha 0.9-1.07 in 0.05-0.4 V, Ec = Vc/99.5 nm, Rth tuned to V_set, deviations
  near switching not modelled: OK.
  Figure readings corrected: Fig. 3b Vc = 7.9-9.6 V at 30-50 C, 5.7 V at 62 C, ~2.7 V at 66 C (text said "about 3 V
  at 62 C": wrong). Fig. 2c/d: I_set ~39 uA, P_set ~67 uW at 30.4 C (text said ~60 uW) -> hot-spot (Tc-T0)/P_set
  ~540 K/mW (text said ~600). Fig. 3a zero-bias R (~70 k at 30.4 C, ~30 k at 56.1 C) gives Ea ~0.28 eV: confirms
  that 565 meV is 2 Ea (added).
- Schmid: sapphire, ~30 nm gap, R_HRS ~30 kOhm, LRS 1e2-1e3 Ohm, set/reset ~550/250 mV, R ~ exp(Eg/2kBT), 15 ps
  incubation, HRS within 600 ps: OK.
- Kalcheim: ~100 nm wires, kappa ~45 uW/K (VO2), "solely by Joule heating", V2O3 heats ~0.3 K, power 5-8 uW: OK.
- Kumar: Pt electrodes, L,W = 16, 8 um, ~1 K resolution, T_max just below/above heating/cooling IMT, quote OK.
- Pergament: critical-temperature model, Vth^2 linear to zero at Tt: OK.

## 6. Figures and PDF pages
All five own figures: axes labelled with units, legends readable, captions describe content, \owncredit present,
CREDITS.json present. Fig. 5 caption now says that two of the four curves pass through the measured point by
construction. All 15 built pages looked at as images: no broken tables or figures.

## What I changed
- Text: takeaways 3 and 4 and the LRS takeaway; Step 1 (Posa convention check); Step 3 "Exponent", "Zener-like term"
  (new fit-free and offset-free bounds), "What this teaches" (170-320 nm instead of ~0.9 um), model B paragraph,
  table of models, conclusion of Step 3; Table/figure caption of Step 5; Posa source block; literature table
  (Vc, P_set, hot-spot value); "Where we agree"; caution box (factor 2 verified, tau > 12 us, 67 kOhm after the
  pulse); ourlab talk bullet 2 and three new "what not to claim" bullets; Q&A 1-3.
- Scripts: g2a_02_thermometer.py gets a refit of model B below 0.8 P_set (lines marked "[checker]");
  new g2a_05_checks.py (offset-free field bound, fit-free bound, alpha sensitivity, pulse numbers) added to run_all.sh.
- Notes G2a.json: summary, key numbers and doubts updated.

## What remains doubtful
- Whether R5C5 has a weak field term (Vc ~ 20 V): the data below 0.5 V are too noisy; not excluded.
- The hot-spot size/temperature (theta_hot, w, 60-69 C) is not fixed by the data; only the need for a hot spot
  (factor ~1.9 over the mean rise) is.
- The "large effective length" of R5C5 rests on assuming Posa's E_c for our different film and electrodes.
- The caution-box inference (slow, large heated volume) combines two sessions and a device that changed.
- E_a = 243 meV and Rth rest on one R(T) run taken at twice the recommended ramp, sensor beside the chip.
- V_set(T0) slope -2.2 %/K is a prediction from models two of which are pinned to the single measured point.

## Second pass (after review)
- Holding power: re-anchored on theta_max = 135 K/mW (239 uW, 16 % above the measured 201 uW); the 205 uW of model B
  is labelled model-dependent in the takeaway, Step 4, the Fig. 4 caption and the talk bullet ("within about 20 %").
- Takeaway 2: "it is Joule heating" -> "it is mostly Joule heating" (a weak field term is allowed).
- G2a.json: stale exam answer (alpha 2.2), Posa figure readings in the doubts list, holding-power key number and the
  Fig. 5 caption updated.
- Further doubt: the offset-free bound Vc > 29 V holds only with the heating cubic fixed at the value fitted without
  a field term; with a free cubic the quadratic term is unconstrained. The model-free headline is Vc > 15 V.
