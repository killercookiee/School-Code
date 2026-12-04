# X1 independent check (25 Nov 2026)

## Build
check_chapter.sh X1: CHAPTER OK (15 pages in the standalone build; no overfull tables or empty boxes seen on the page images).

## References (doi2bib.py re-run on all 4 DOIs)
posa2021rational (10.3390/nano11010212), posa2023interplay (10.1021/acsanm.3c00150), schmid2024picosecond (10.1021/acsnano.4c03840), schmid2026voltage (10.1021/acsami.6c11498): title, authors, year, journal, volume, pages all identical to the .bib entries. No entry changed. The \source{} labels match. The local PDFs are the right papers (Posa 2021 MDPI, Posa 2023 ACS layout, Schmid 2024 = arXiv:2403.13530v1, Schmid 2026 = arXiv:2606.01872v1 with ESI). The lab manual cites Posa 2023 as its Ref. 4 and takes Fig. I.3.1a from it (confirmed in the manual).

## Claims checked against the PDF text (about 40; all those not listed under "changed" agree)
Posa 2021: V 104+-4 nm on 1.3 um SiO2 (Methods p.2); 400 C, 3.0-3.5 h window, R30/R100 = 44-68, Tc = 49+-7 C (abstract); Tc 56/43 C by min of dlogR/dT, hysteresis 10-13 C (p.3); four films over seven months, 55-57/43-45 C (p.4); Ea 128-177 kJ/mol, expansion 2.06+-0.18 vs 2.18 (p.5); ellipsometry Tc 61/50 C, (n,k) = (2.62,0.47)/(2.16,3.04), V2O5 on top of VO2, t_a ~ d^2 above ~60 nm (pp.6-7); Fig. 1a looked at: 70 kOhm to 1 kOhm.
Posa 2023: Tc 66.22 C, 7.2 C hysteresis, ratio >600, Egap 565 meV (p.3, Fig. 1e); Vset 1.71 V, Rs 380 Ohm, 10^4-10^5 cycles (p.3); Iset ~40 uA, Pset zero at ~80 C (p.4, Fig. 2, image checked, Pset ~66 uW at 30 C); alpha 0.9-1.07, d_eff 99.5 nm "three times the actual gap" (pp.5,7); 100+-4 nm V, 400 C, 4.5 h, 0.1 mbar, 1 um SiO2, tVO2 30-50 nm, V2O5 180+-10 nm, Ti 10/Au 50 (Methods); kappa values, 3x5x0.28 um3, 7 % (Methods 4.4); Fig. 6a re-read from the page image (Vset 1.7-3.5 V for 20-40 nm, up to 4.8 V).
Schmid 2024: 20 ps, <1.7 V, 15 ps, 600 ps (abstract); 30 kOhm, 550/250 mV, Rs 380 Ohm (p.3); 1.3 V pulse, C = 2 fF, 60 GHz (pp.3-4); 100 ns readout offset, 60 % amplitude -> one decade in R_LRS, threshold at V_in ~1 V (p.4-5); ~5 fJ at t_inc, ~4 fJ capacitive, ~1 fJ Joule (p.6); 2D network 20-40 ps vs 15-30 ps (p.8); 1.2 V / 0.2 V pump-probe, 72-617 ps (Fig. 5, image checked); Methods (480 um Al2O3, 40/180 nm, 4 um ground gap, 10 MOhm, 100/256 GSa/s, 65/113 GHz); Fig. 1a labels Au 60/Ti 5 vs Methods 10/50 confirmed.
Schmid 2026: Pt 50 nm/Ti 10 nm, 40/180 nm (Methods); gap 30-40 nm, 40 nm in Fig. 1a; Vset ~1.2 V, Vreset ~0.2 V (drive); R changes 0.37 vs DeltaI/I 3.24 (HRS), 25 and 14 (LRS); Tc 338 K, 15 K steps; exponents -0.82/-12 and 0.59/1.65; 3 ns / 2 us / 100 us readout (Fig. 4); threshold spread 1 %/2 % (main), 0.7 %/1.6 % (ESI S7-S8, 80 cycles, 1050 Ohm); ESI Table 1 (all values); Vreset = 325 mV; Eq. 4 sign; Fig. 1d image checked.
Lab arithmetic redone: 9 V / 2.79 V = 3.2; 1.6 mW / 0.27 mW = 5.9; 60 K/mW x 1.6 mW = 96 K; (66.2-30.4)/0.066 mW = 540 K/mW (ratio to 140 = 3.9); 0.27 mW x 0.1 us = 27 pJ, / 5 fJ = 5400; 52 -> 31 kOhm = 40 %; 54 k / 60 = 900; 2.79/1.2 = 2.3; 2.90 -> 2.67 V = -8 %; 1.71 V / 40 uA = 43 kOhm. Eg = 2 x 0.24 = 0.48 eV; the 565 meV of Posa 2023 is consistent with an Arrhenius slope of 0.28 eV read off Fig. 1e inset.

## Changed
1. Takeaway 5 and Fig. 1.5 caption: "noise rises by an order of magnitude" was too strong for the HRS. The paper's own numbers: DeltaI/I rises by 3.24 times its zero-bias value (a factor ~4.2; Fig. 1d: 2e-4 to 7e-4) in the HRS and ~25 times in the LRS. Fixed; the paper's wording is quoted.
2. Takeaway 6: "universal" softened (three devices only); the mechanism sentence (voltage that keeps a hot channel at Tc) is not in the papers, now \unverified{}.
3. Map table row 2: "gaps 60-75 nm need 3.7-4.8 V" was not what Fig. 6a shows (some 50-60 nm devices switch near 2 V); now "about 70-75 nm need 4.5-4.8 V, read from the plot".
4. Map table row 4 and 9 V paragraph: "not a matter of pulse length" overreached. The 2024 threshold is for 20 ps pulses; pulses of 100-1000 ns are not tested in these papers. Reworded.
5. Fig. 1.3 caption: the Pset zero crossing at 80 C is not "the first argument for a field effect"; the authors say either temperature-dependent thermal parameters or non-linear conduction. Reworded.
6. Q&A on capacitance: "2 fF has an impedance far above R_HRS" was wrong at 60 GHz (|Z| = 1.3 kOhm < 30 kOhm). Now: 80 kOhm at 1 GHz, 1.3 kOhm at 60 GHz, which is why the paper says the capacitive part limits R(t) inside the 20 ps pulse.
7. Fig. 3(d) of Schmid 2024: t_inc at 1.0 V is ~27 ps (image), not 30 ps; energy axis of Fig. 3f ~5-150 fJ, not 1-100. Also in notes/X1.json.
8. Table (Schmid 2026 column): R_HRS "~10^4 (read)" -> ~3e4 Ohm (read from Fig. 1d).
9. Eg of our device: 2 x 0.24 = 0.48 eV (was 0.49); agreement with 460 meV "within 5 %" (was 7 %).
10. Posa 2023 alpha colour remark: it is the Methods text that swaps the names, the caption only lists alpha values. Corrected.
11. Delay row of the Schmid 2024 comparison ("delay grows steeply near threshold") is not in the source: wrapped in \unverified{}.
12. Synthesis table: Schmid 2026 recovery "<100 us" -> "100 us wait used" (a wait chosen to be safe, not a measured recovery time).

## Doubtful, do not rely on
- Schmid 2024 and 2026 were read as arXiv v1. 2024 key numbers were compared with the published text by the author of the chapter; the 2026 published version (ACS AMI) was not compared, numbers may differ slightly.
- Everything "read from a plot" (70 kOhm, 66 uW, 4.8 V, 1.7-3.5 V): readings from the images agree within the plot resolution, but are not printed in the papers.
- The V-shaped-electrode hot-spot picture is the authors' simulation, not an image; the need for a hot spot 2-3x hotter than average (G2a) is an inference.
- The substrate and layer stack of our chip (V2O5 under-layer, SiO2 vs sapphire) is not documented; the table cells "SiO2 (manual)" carry that doubt.
- The 30 ns delay of device 2p2 as "time for the hot spot to reach Tc" is an interpretation, not tested.
- 2p2 recovery t50 = 0.12 us vs "600 ps" of Schmid 2024 use different definitions (half-recovery vs full return within the resolution), so the factor 200 is only indicative.
- Pt/Ti 60/5 nm electrodes of our chip come from the manual drawing and LAB_CONTEXT, not from a measurement.
