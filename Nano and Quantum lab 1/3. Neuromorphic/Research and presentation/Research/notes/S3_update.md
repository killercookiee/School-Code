# S3 update (25 Nov 2026): numbers, formulas, glossary after W1-W4, X1, X1b, X2 and the repairs

Build: `check_chapter.sh S3` -> CHAPTER OK, 37 pages (was 24). The only remaining notes are the 47 cross-chapter `\ref{ch:..}`, which resolve in the full build, and the old BibTeX warning about the empty year of `tisbaa275rtd`. I fixed two wide equations. I looked at pages 1, 4-8, 10, 14, 15, 17, 18 and 22 as images: the tables break cleanly and nothing sticks out.

Sources read: X2 (chapter and check), W1-W4 (notes and checks), X1 and X1b (notes and checks), the C1, B8, G1 and A3 repairs (B2, B3, B4, C5 and D2 for their key results), the G2b check, `_consistency.md`, LAB_CONTEXT (including the 10:50 addendum) and `notes/_settled.md`. Wherever they differ, `_settled.md` is followed.

S5 was not used, because `notes/S5_check.md` does not exist. The existing cat-qubit glossary row comes from F6 and is unchanged.

## Added: numbers table (new groups)
- **Task 5 on the bench (W1, C1 repair).** Each value comes with what it assumes:
  - Consolidated frequency: 58 kHz (s.d. 3.9 kHz over 7 models), range 45-70 kHz. The dominant term is V_set (dlnT/dlnVset = 3.3). 100 kHz needs V0 of about 5 V. Two scenarios fall outside the range: 27 kHz with slow cooling, or no oscillation below 4.5 V with a thermal-runaway set.
  - Amplitude: enter 2.0 V for V0 = 4 V (awg_load_ohm=50, so the EMF is 2 V_e). Window: 3.7-7.0 V EMF, i.e. 1.85-3.5 V entered. Entering 4 V either latches the device or gives about 190 kHz. A safer start is 2.25-2.5 V entered.
  - Spikes: every 18.6 us (54 kHz with a 0.1 nF cable, 59 kHz without; 40-64 kHz over the drift). They peak at 0.4-0.9 V (8-18 mA) with a FWHM of 110-280 ns. Between spikes the leak shows 0.3-4.4 mV.
  - Per spike: Q of about 2.9 nC (C_tot dV = 2.7 nC). Energy:
    - 3.9 nJ in C;
    - 3.1 nJ in the device and 1.3 nJ in the shunt;
    - 15 nJ per period from the generator;
    - the settled values without the shunt are about 6 nJ (device) and 14-15 nJ (supply).
  - Burst: 16 k points, i.e. 546 us or about 29 periods. Pollner runs about 50 periods. The scope records hold 760 points.
- **Uncertainty budgets (X2).** Where the budget differs from the report, both values are given and the one to quote is named:
  - SMD DC: 5.17 +- 0.03 kOhm (report +-0.01). Dominant terms: gain mismatch and the RS reading.
  - SMD pulsed: 5.04 +- 0.09 kOhm (report +-0.06). Dominant term: CH1 gain on two ranges. The DC-pulsed gap is 1.4 sigma, not 2.
  - V_set: quote the s.d. of 0.09 V. The SE is 0.05 V and the 95 % interval is +-0.15 V. The drift is suggestive (p = 0.08).
  - V_reset: 0.30 V (one loop 0.25 V).
  - T_IMT: X2 gives 60.4 +- 2.1 C, dominated by the DMM accuracy. Quote the settled form: 61 +- 1 / 58 +- 1 C, plus about 2 K on the absolute scale.
  - Other quantities:
    - Below bulk: 6.5 +- 2.1 K (worst case about 1 K).
    - Hysteresis: 2.7 +- 0.4 K.
    - On/off ratio: about 900.
    - t50: quote 0.12 +- 0.03 us (spread, settled); the mean is known to +-0.01 us. At 2.0 V: about 1.0 +- 0.2 us.
    - Delay: 30-60 ns.
    - Set within 10 ns: first halving only.
- **Voltage on R5C5 during the pulse (G1 repair, settled #3).** 9.0 +- 0.1 V, with hard bounds 5.1-10.1 V. The CH1 upper bound is 10.2 V. Current and power: 0.164 mA, 1.5 mW.
- **Thermal resistance by definition (B8 repair, settled #7).** Each item is labelled as a measurement, an inference or a fit:
  - Measured mean: 60 +- 6 K/mW (other chapters give 53 and 56).
  - Hot spot: 130-144 K/mW (135 +- 9 per loop), about 1.9 times hotter than the mean.
  - Model fits: 83 and 184 K/mW. Two-temperature fit: 157 K/mW. Filament: 160 / 80 K/mW (W2).
  - The reset at 0.19-0.20 mW matches the hot-spot holding power of 0.24 mW.
  - Size: hot core 0.3-1.2 um.
  - Thermal time of R5C5: not measured. The DC path is slower than 5-12 us (settled #5).
  - The only pulsed threshold measured on this chip is 2p2's: no set at 2.3-2.9 mW, set at 3.8-4.5 mW.
- **Holding voltage and filament (W2).**
  - Holding voltage 230.6 +- 1.2 mV, while R_LRS falls 452 -> 133 Ohm and the power rises 201 -> 400 uW.
  - Holding current 0.671 mA at 201 uW. Window 3.72-7.01 V; it opens at RS > 4.30 kOhm.
  - The LRS current is set by the circuit.
  - kappa*rho = 2.07e-4 V^2/K. rho_eff = 5.6e-3 Ohm cm is effective only: the film rho predicts 0.06-0.10 V.
  - The channel is 13 -> 43 % of the metallic cross-section.
  - The reset is not a tangency and not Karpov's R_L/2.
  - Literature readings: Schmid Fig. 1e, Kumar Fig. 2b, Brown.
- **R(T) loop (W3).**
  - Widths: 2.6 / 2.7 / 3.2 K. The ramp turned at 63.6 C.
  - Against Posa: 7.2 K stated, 7.5 K digitised. Cooling branches agree within 0.9 K; our heating branch is 5.7 K lower.
  - Lag: a sensor that lags narrows the loop, by 0.162 K per second of lag (settled: about 0.17). 28-30 s of lag would be needed. Top-turn delay 7 +- 1 s; stage response 64 s.
  - After the cycle: factor 1.41-1.53, +32 %. About half of the rise was still there 70-80 min later (settled #14; the W3 wording "gone after 70 min" was not used).
  - Literature: Ramirez FORC, Paul 16 / 9 K, Kepic 4 C, Sharoni 2.45, Vardi 15 %.
- **Noise (W4).**
  - Group figure of merit: about 1e-4 (2e-4 / 4e-5) over 100 Hz-50 kHz.
  - Precursor rise: about 4x (Fig. 1d), about 6x (Fig. 2), close to 10 only at the lowest temperature. Precursor level 8e-4 / 1e-3.
  - Intrinsic spread: 1 % / 2 % in the main text, 0.7 / 1.6 % in the ESI.
  - Topalian: exponents -+2.6, Hooge 1.3e-4 / 3.8e-2. NbO2: RTN of about 4 orders. Band: less than 3x over 7 decades.
  - Our floor: 195 uV, giving a resolution of 1.7e-2 at 0.3 V and 1.0-1.3e-3 near V_set. That is about 170x too coarse for 1e-4 and 1.3-5x above the precursor.
  - The loop-1 two-level event: one event; a contact artefact is possible.
- **The group's device papers (X1), with figure or page:**
  - Posa 2021: recipe and Tc numbers.
  - Posa 2023: stack, P_set about 66 uW (Fig. 2), zero near 80 C, d_eff 99.5 nm, V_set against gap (Fig. 6a).
  - Schmid 2024: 2 fF, 60 GHz, 5 fJ (Fig. 3e), 600 ps (Fig. 5).
  - Schmid 2026: Pt/Ti stack, V_set about 1.2 V, ESI fit parameters, readout times.
- **The group's circuit papers (X1b):**
  - Pollner: film, RS > 4.5 kOhm, 406 kHz, 167 MHz (previous record 9-11 MHz), 103 MHz rise and fall times, statistics over >50 devices and endurance, and the Fig. 2a simulation parameters.
  - Molnar 2026: firing stage, 99 / 98 %.
  - Torok 2026: 15 kOhm / 611 nF, 467 / 481 Hz, 100-800 Hz, 640 uW. Its R, C and V_in do not close with Fig. 3d (X1b's inference).
- **Energy per spike (A3 repair).** The old single "brain energy per spike" row is replaced by three definitions:
  - A, action potential: 3.8 pJ electrical, 8 pJ (10-32 pJ) in ATP.
  - B, synaptic event: 13 fJ per vesicle, 3 fJ per arriving spike.
  - C, whole brain: 5.6 fJ, of the same size as B.
  - A further row sorts the VO2 device energies by definition.

## Added: formulas
- Oscillation window with the bench convention E = 2 V_e and the 50 Ohm source and shunt: 3.71-7.05 V EMF, i.e. 1.85-3.5 V entered. Also the W2 numbers 3.72-7.01 V; the window inverts at 2.17 kOhm and opens at 4.30 kOhm. A thermal-runaway set moves the lower edge.
- Period with the HRS leak: V_inf = 3.02 V, the sensitivity dlnT/dlnVset = 3.3 (+-4 % of V_set gives +-14 % in f), the cable term f proportional to 1/(C+C_p), and the consolidated 58 kHz.
- Charge per spike: Q = C_tot(V_set - V_reset), with Q and E_sh read from the CH1 integral and tau_dis = (r_LRS + R_sh)C_tot. Validity: the manual's topology and enough sampling.
- Constant-voltage filament: the heat balance gives V_h = const, R_LRS proportional to 1/I, and the electrode-sunk limit dT_max = V^2/(8 kappa rho). The edge-loss curve is included, with validity (lead resistance, strip vs cylinder).
- Sensor lag: T_d - T_s = dT/dt tau, and the apparent width and midpoint (W3's own derivation, sign stated).
- Noise ratio dI/I, S_I/I^2 = S_R/R^2, the Hooge law, the volume form and the Lorentzian (RTN). Validity: ohmic steady-state noise; percolation; single fluctuators.
- GUM: u_c, Type A s/sqrt(n), Type B a/sqrt(3), u(s)/s = [2(n-1)]^-1/2, and how a common gain and RS cancel in a ratio (factor 1.42). The T_IMT example is included.

## Added: glossary
- New terms: holding voltage / holding current, readout offset, entered amplitude / EMF, burst, shunt (50 Ohm), parasitic edge response, major / minor loop, FORC, sensor lag, avalanche.
- New group "Uncertainty and noise": standard / combined uncertainty, Type A / B, s.d. vs standard error, coverage (interval), spectral density / 1/f, noise ratio, Hooge parameter, random telegraph noise, precursor noise.
- Updated terms: filament (constriction and imaging) and incubation time (its definitions: Schmid 10 % -> 15 kOhm, 15-30 ps; 2p2 78 / 35 / 30-60 ns).

## Changed in existing rows and text (consistency with _consistency.md, the G2a/G2b/G3a-c checks and _settled.md)
- G2b now has its check, so the daggers are removed and the how-to-use paragraph is reworded. The 2p2 rows now carry:
  - the energy before the set: 223 +- 13 pJ corrected, about 310 pJ raw;
  - the no-set pulse: 304 pJ (323 pJ raw);
  - the wording "energy alone is not the criterion";
  - t0 = 100 +- 10 ns (was +-5), with "a holding level V_h is not established";
  - the first halving within one sample;
  - the R5C5 pulse: 62.1 -> 54.5 kOhm, 12-20 % lower in the raw data, 9.0 +- 0.1 V, 0.164 mA.
- Schmid 2024 row:
  - 1.7 V is the incident amplitude; the threshold is about 1 V incident, about 2 V on the device;
  - incubation 15-30 ps (p. 8) and about 27 -> 15 ps (Fig. 3d).
  - The G2b checker had changed this to "down to 15 ps" only. The PDF p. 8 does state "15 ps < t_inc < 30 ps", so both are noted in the caution box.
- Pollner row "reset with a readout offset": all four offsets and the 1-vs-10-pulse values.
- Reset voltage: 0.30 V for three loops (settled). Set voltage: the four loop values, the 8 % fall, p = 0.08, and the 1 % intrinsic spread (settled #15).
- Non-switching devices: at most 0.20 mW at 4 V (settled #10, B2 repair). The temperature before the set is 16-23 K below T_IMT in any reading (settled #8).
- Thermal-resistance rows: 135 +- 9 and 129-144 K/mW (was 135 and 130-155).
- The takeaways were rewritten for:
  - the thermal resistance, energy ladder and time ladder (A3 definitions; t50 0.12 +- 0.03 us of 2p2; the R5C5 thermal time was not measured);
  - two new bullets: Task 5 on the bench, and the uncertainties to quote.
- Caution box:
  - 2p2: independent 76.4 +- 3.1 ns and the energy definitions;
  - R5C5 pulse: the settled wording;
  - thermal resistance: all definitions, plus the pulse conflict with 0.1 us;
  - new bullets: uncertainties, the Schmid incubation range and voltage convention, the lag sign (B1 and G1 wrong, B2 right), the noise-rise wording;
  - electrode metal: the V2O5 under-layer is unknown;
  - Maher: the 220 K headline runs and the room-temperature thresholds 1.12 / 0.29 V (C5 repair).
- Oscillator row: the consolidated 58 kHz added. The 55-60 kHz and 45-70 kHz agree with _consistency.md and _settled.md.

## Bib
I copied 18 entries unchanged from W1-W4, X1b (torok), X2, A3 and B6 (molnar2026neural) into bib/S3.bib: jcgm2008gum, topalian2015resistance, balogh20211, santa2019universal, kumar2025noise, ramirez2009first, paul2026multi, sharoni2008multiple, vardi2017rampreversal, karpov2011thermodynamics, brown2023electrothermal, goodwill2019spontaneous, molnar2026neural, torok2026memristor, lezmy2021optimising, sengupta2010action, schneider2018ultralow, bme2026neuromorphic.

## Doubts left open
- Every Task-5 number is a model prediction, and the spike height is uncertain by 2x.
- The repair reports (C1, B8, G1, A3) have no independent check of their own; their numbers were taken as written.
- X2 (60 +- 2 C) and the settled list (61 +- 1 C plus about 2 K absolute) word T_IMT differently. The chapter gives both and recommends the settled form.
- The W3 statement "+32 % gone after about 70 min" contradicts settled #14; the settled version is used.
- notes/S3.json now has an `update_25nov` block (key numbers, copied bib keys, doubts).
