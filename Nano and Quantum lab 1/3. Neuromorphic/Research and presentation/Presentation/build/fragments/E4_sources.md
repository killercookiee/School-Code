# E4 "Four measurements on this chip would test our open points": where every number comes from

Figure: `Presentation/assets/exp_E4_pset_vs_stage.png`, script `Presentation/build/figures/exp_E4.py` (prints the
derived numbers). Canvas 5.4 x 4.95 in at 240 px/in (1296 x 1188 px), the figure box of a `rows` slide with
`figW: 5.4` and no takeaway, so it is shown at 100 %.

## Figure and row 1 (I(V) loops at 3 or 4 stage temperatures)
| Number / claim | Source |
|---|---|
| measured P_set = 0.26 ± 0.02 mW (drawn: 0.258 ± 0.018 mW) | `_settled.md` row 10; chapter G2a, "The set point" (P_set = 258(18) µW, four loops) and table of Step 6 |
| measured point drawn at T_stage = 25.9 °C ("26 °C: fit intercept" in the source line) | G2a, Step 5 table caption (T0 = 25.9 °C) and S1 Sec. "Open point 3" (intercept 25.9(5) °C of the R_th fit). Room temperature of 5 Nov was not recorded: `_settled.md` row 8 |
| T_IMT = 61 °C (drawn at 60.7 °C) | `_settled.md` row 12 (60.7 °C heating, quote 61 ± 1 °C) |
| purely thermal set: P_set = (T_IMT − T0)/θ_max, falls linearly to 0 at T_IMT | G2a, Step 5, Eq. for P_set(T0) ("critical temperature" model, `pergament2016vanadium`); S1 "What would decide it" |
| θ_max = 34.8 K / 0.258 mW = 135 K/mW, slope −7.4 µW/K | G2a Step 5: dP_set/dT0 = −1/θ_max = −7.4 µW/K; S1: 135 K/mW; `_settled.md` row 7(b) (130 to 144 K/mW) |
| purple line: linear, through our point, zero 14 K above the transition (74.7 °C), slope −5.3 µW/K (script output) | the group's device: P_set falls linearly and extrapolates to zero near 80 °C instead of T_c = 66.2 °C, i.e. 14 K higher: `posa2023interplay` (Pósa et al. 2023, [6]), Fig. 2b/2d, figure reading; G2a Step 5 (table row "Linear law of Pósa et al., zero at T_IMT + 14 K") and the sentence "the published device extrapolates 14 K higher"; S1 Open point 3; NUMBERS.md row "20 (notes)". Applying the law to R5C5 is our model (G2a table), not a measurement. The group reads the 14 K as an electronic contribution, but its conclusion leaves "temperature-dependent thermal transport or non-linear conduction" open (`_settled.md` row 9; NUMBERS.md). That is why the slide asks "purely thermal?" and does not say "field" |
| at 50 °C: 0.08 mW (thermal) or 0.13 mW (group's law) | computed in `exp_E4.py`: 0.258 × (60.7 − 50)/34.8 = 0.0793 mW; 0.258 × (74.7 − 50)/48.8 = 0.1306 mW. 50 °C was chosen rather than 55 °C because the difference is less sensitive to the ±2 K absolute scale of our thermometer (X2; `_settled.md` row 12). Difference 0.05 mW against the ±0.02 mW loop scatter |
| (not on the slide; for questions) V_set falls by about −60 ± 10 mV/K (−2.2 %/K) for either mechanism, so V_set alone does not decide | G2a Step 5 table ("Adopted −60 ± 10 mV/K"); S1; backup notes of "Below 0.8 P_set ..." (PROMOTED_BACKUP_NOTES.md) |

## Row 2 (Task 5, as in the lab manual)
| Number / claim | Source |
|---|---|
| enter 2.0 V (EMF 4 V, generator set to a 50 Ω load) | `_settled.md` row 2; W1 (awg_load_ohm=50, checked on CH2); `pollner2026vo` p. 4 (2V0) |
| ≈ 55 kHz, between 40 and 70 kHz, model | `_settled.md` row 1 ("about 55 kHz, somewhere between 40 and 70 kHz"); W1 (54 kHz with 0.1 nF of cable, 40 to 64 kHz over the V_set drift; `Research/simulations/W1/w1_task5_trace.out`); deck slides 19 and 20 |
| faster at 2.25–2.5 V entered | deck slide 20 ("The oscillator design in numbers"), table note and notes: model 72 to 95 kHz at E = 4.4 to 5.0 V (2.2 to 2.5 V entered); same notes: "start at 2.25 to 2.5 volts entered" |
| a drift within the burst tests "no thermal memory" | `_settled.md` row 1 (weakest assumption: no thermal memory; mean power about 0.3 mW, heat path not short against the period; device may warm during a burst, frequency may drift); row 5 (heat path of R5C5 > about 5 to 12 µs); deck slide 20 notes ("The test is the first against the last period of a burst") |

## Row 3 (pulse series on R5C5 up to the generator limit)
| Number / claim | Source |
|---|---|
| limit ≈ 10 V on the device (5 V entered into 50 Ω) | G2b ("the generator (20 V peak to peak open circuit according to the manual) reaches at most about 10 V on a high-resistance device", our inference from the manual); S1 Open point 4 ("amplitude series up to the generator limit (5 V into 50 Ω, 10 V on the device)", `siglent2017sdg1000x`); `notes/G2b.json` |
| 2p2 set at 4 to 5 mW (credited in the source line: supervisor's data, Zs. Pollner) | `_settled.md` row 3 (3.8 to 4.7 mW; no set at 2.3 to 2.9 mW); supervisor's data, device 2p2, 22 Oct 2026 (`_settled.md` row 18) |
| R5C5 needs 10 to 16 V on the device | G2b "What would have been needed": four ways of scaling from 2p2 give 10.1, 10.9, 13.0 (same power 3.8 mW) and 16 V; `notes/G2b.json` ("10-16 V on the device") |
| expected outcome: the pulsed threshold if it lies at the low end of the scaling, otherwise longer pulses are needed | G2b (the highest setting "might just have reached the lowest estimate"; slow route needs more than 1 µs at 1.5 mW); S1 and G2b "What would decide it": amplitude series plus a pulse-length series |

## Row 4 (two oscillators coupled by a capacitor C_c)
| Number / claim | Source |
|---|---|
| identical oscillators lock in anti-phase for C_c ≥ 5 % of C; 10 % detuned ones need C_c/C ≥ 10 % (simulation) | G3b (`notes/G3b.json`): "capacitive coupling: anti-phase 8/10 at Cc/C = 2 %, 10/10 at ≥ 5 %" (own: `l1_coupling_type.py`, results/l1_coupling_type.json); idealised model, not measured; "locking range (detuning) vs Cc/C: 10-17 % at 10 %" (own: `l1_mismatch.py`, results/l1_mismatch.json). A 10 % detuning is what the 3 % V_set spread gives (dlnT/dlnVset = 3.3, G3b). Caveat: on this chip only R5C5 is known to switch in DC (the four others did not up to 4 V; 2p2 has no DC loop), so a pair first needs a second switching device |
| the first step to a network | deck slide "Coupled oscillators settle into phases that encode the answer" (`maher2024cmos`, [5]); G3b |

## Notes
All numbers in the notes repeat the figure and the rows above (0.26 mW, 61 °C, 14 K, 0.08 / 0.13 mW at 50 °C, 2.0 V,
about 55 kHz, 10 V). Word count of the note without "[0:45]": 89 words, within 90 (120 words per minute). Graph line: orange dot 0.08 mW at 50 °C = what a purely thermal set predicts; purple 0.13 mW = the group's law ("more than heat": field or temperature-dependent heat transport, `_settled.md` row 9).
