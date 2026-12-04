# W2 independent check (25 Nov 2026)

## Build
check_chapter.sh W2: CHAPTER OK (12 pages). Built PDF viewed: table, boxes, figures intact.

## References (10 of 10 compared with doi2bib.py / --arxiv)
All ten entries (karpov2011, nandi2020, gibson2016, nandi2019, brown2023, goodwill2019, kumar2013, kumar2017, schmid2024, posa2023) match Crossref: title, first author, year, journal, volume, pages. arXiv ids quoted in the chapter (1101.5737, 1906.08980, 2009.00810, 1510.06694) point to the right papers. \source labels (authors, year, journal) agree with the entries. No entry replaced.

## Claims checked against the source (local PDF unless noted)
1. Brown: ~3 um hot channel (p.13); width 2.6(1) below / 1.7(1) um above 336.5 K (Table 1, p.15); (3.56 mA, 3.70 V) -> (3.40 mA, 2.39 V) (p.13); L=8, W=10 um, 100 nm film (Fig. 5 caption, Methods); interfacial G_th peak = main source of apparent hysteresis (p.5). CORRECTED: width is roughly constant through the NDR and narrows only abruptly at the forward threshold (p.14); chapter had it "narrowing into the NDR" in takeaway, synthesis, debates, table. The text calls the length 10 um once (source inconsistency, noted).
2. Goodwill: 107(1) kOhm and 3.9(1) kOhm loads, 2x2 um, 50 nm TaOx (p.2); tangent switching (p.3); FWHM 2.26 -> 0.84 um (p.4, simulated current density; ratio 2.69); VO2 sentence (p.4). CORRECTED: "no adjustable parameters" removed (SJEM scaled to simulation by one factor 1 V/nm); the 2.7 factor is simulated, validated against SJEM; added that for 10x10 um devices the snap is NOT at a tangency (p.5).
3. Kumar 2013: L,W = 16,8 um, 200 nm VO2 on 200 nm SiO2 (Fig. 1a); ON above ~1 mA; filament only in LRS, grows with current, disappears below I_OFF (p.3); max T just below heating / just above cooling T_IMT (p.4); Fig. 1b readings V_ON ~7.8 V, V_OFF ~4.2 V, I_OFF ~3.6 mA (looked at the figure); Fig. 2b: 0 up to ~6 mA, 22 um at 25 mA, ~0.9 um/mA above 10 mA (looked at the figure). ADDED caveat: the visible region (22 um) is wider than the 8 um electrodes, so it is a hot region with spread, not a strip between electrodes.
4. Karpov: R_max = R_L/2, I_h = 2V0/3R_L, V_h = V0/3, r ~ sqrt(I) (Eq. 12), V_h,inf = V0/3^(3/2) = V_h/sqrt3, "bulk material property" (abstract) all confirmed (pp.1-3).
5. Gibson: abstract read via OpenAlex: "results from a thermal feedback mechanism", leakage reducible by thermal isolation / larger activation energy, 221 citations - confirmed.
6. Nandi 2019: 10x10 um, NbO2.6 (S-type) and NbO1.92 (snap-back), R_S > R_NDR gives S, R_S < R_NDR snap-back, 350 Ohm shell, current bifurcation without permanent filament (pp.3-6) - confirmed.
7. Nandi 2020: 0.25 / 0.025 eV (abstract; these belong to a-VOx devices, as the chapter says "VOx"), 4 -> 25 um^2 turns S into snap-back (p.7), V_th^2 linear in T0 with intercept 340-350 K (p.8), hold voltages fall with temperature (p.7) - confirmed.
8. Kumar 2017: Rth 1.4e6 +- 0.2e6 K/W (T<T_MIT) to 1.9e6 +- 0.3e6 (T>T_MIT) (p.3); 2.0x2.5 um on SiN membrane; ~400 K PF and ~1000 K Mott NDR; uniform current ONLY with a current source, localised filament (hot spot >1200 K, ~100 nm channel) with a voltage source (pp.2, 5). ADDED this caveat in the source block, the synthesis box, the Q&A and "what not to claim": our DC drive is voltage-type, the condition under which that paper sees a filament.
9. Schmid: gap ~30 nm, Au/Ti, 40 nm VO2 on 180 nm V2O5 on sapphire, R_S = 380 Ohm, 1 Hz, R_HRS ~ 30 kOhm, LRS 10^2-10^3 Ohm, set/reset ~550/250 mV, "fine-tuned by the choice of R_S" (pp.2-3, 8); Fig. 1e looked at: V_Bias in the LRS ~0.2-0.3 V to 3 mA - confirmed.
10. Posa: R_S = 380 Ohm "to limit the power dissipation in the low resistance state"; Ti/Au on Si/SiO2; single metallic spot sentence (p.2). CORRECTED the quotation: source says "focuses the switching into a well-defined spot", chapter had a non-verbatim quote. kappa = 3.67 and 2.13 W/mK are NOT in the Posa main text (supplement/B8): stay \unverified.
11. Ridley 1963 "entropy production favours localisation whenever dV/dI<0": not in any source (Brown only says Ridley predicted localisation of current and heating; Goodwill calls minimum entropy production inconclusive). CORRECTED in "Why this matters".

## Lab link and arithmetic (redone)
Against LAB_CONTEXT and analysis/W2/run_output.txt: V_set 2.79(9) V, V_reset ~0.29-0.30 V, I before reset 0.67 mA, LRS bias 0.23-0.30 V, R_LRS 0.13-0.45 kOhm, T_IMT cooling 58.1 C, HRS R_th 60(6) K/mW: consistent. Recomputed: (3.10-0.231)/2.17k = 1.32 mA; (4-0.231)/2.17k = 1.74 mA; V0 window 3.72-7.01 V (10 kOhm), 3.23-3.46 V (4.7 kOhm), critical R_S 4.30 kOhm; kappa*rho = 0.2306^2/(8*32.2) = 2.07e-4 V^2/K; rho_eff = 5.6e-3 Ohm cm; rho from Kumar R0 = 40 Ohm*8um*200nm/16um = 4e-4 Ohm cm; V_h(Kumar rho) 0.06-0.10 V, ratio 2.4-3.8; h = 8 kappa t/L^2 = 1.6e9 W/m^2K; L-scaling 4 V*30nm/16um = 7.5 mV; theta = 160 and 80 K/mW (185/146 with 60 Ohm lead); hemisphere r = 467 nm; filament fraction 56.8/447 = 13 %, 56.8/133 = 43 %; V_h(T0) 195/147/72 mV; R_LRS 452 -> 133 = factor 3.4. All correct. Reset in 3 of 4 loops (cycle 2 reset at 0.964 mA, 0.248 V) matches the statement.

## Physics sense
Derivations of Eq. kohl, substrate-sunk and edge models re-derived: correct. The width-proportional-to-current picture is a model-dependent reading (strip vs cylinder, r ~ sqrt(I) for Karpov); chapter says so. Electrode-sunk ideal sink underestimates V_h by 2.4-4x; chapter admits it.

## Figures
kumar2013_fig2.png and schmid2024_fig1ef.png exist, legible, show what the captions say (axis labels slightly cut at the edge, still readable), have credit lines and CREDITS.json entries. W2_fig_lrs_model is the own plot (owncredit), legible, matches caption (378 points, fits, 56.8 Ohm).

## Remains doubtful
- Gibson 2016: abstract only; Posa kappa 3.67 / 2.13 W/mK unverified.
- All thermal quantities of our device (hot-spot T = cooling T_IMT, theta, hemisphere radius, strip widths) are inferences with an unknown lead resistance; the flat plateau itself disappears for a 60 Ohm lead.
- Brown 2023 states the channel length as both 8 and 10 um.
- Kumar 2013 Fig. 1b/2b numbers are readings of plots.
- Whether the Schmid pinned-voltage is the same mechanism as ours (set voltage 0.55 V vs our 2.79 V) is not shown.
