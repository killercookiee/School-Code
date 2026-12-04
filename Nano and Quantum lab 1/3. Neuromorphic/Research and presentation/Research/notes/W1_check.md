# W1 check (independent)
Build: check_chapter.sh W1 -> CHAPTER OK (11 pages). Pages 1, 8, 9 viewed: no broken tables or overflow.

## References (7 research entries run through doi2bib.py, compared field by field)
pollner2026vo, yi2018biological, maher2024cmos, posa2023interplay, schmid2024picosecond, bohaichuk2019fast, kim2010electrical (uncited in text, entry correct): all identical to Crossref (title, first author, year, journal, volume, pages). Instrument manuals (Siglent, OWON, BME manual) have no DOI and were checked against the local PDFs.

## Claims checked against the source (page = PDF page)
- Pollner: RS>4500 ohm self-oscillation (p2); 406 kHz Fig 1c (p2); gap 30-60 nm, 50 nm VO2, Al2O3, 60 nm Au + 5 nm Ti (p2, p9); 0.25 m cable "severe frequency limitation", 50 ohm input "completely disable" (p3); "2V0" remark and "price" (p4); sim parameters 22k/28k/180/5 V/2.4/0.45 (p3); ~50 periods, "avoid sample degradation", 33210A, RTO1024 1 GHz 10 GS/s (p10).
- Yi SI Fig. 3: RL 10 kOhm, Vdc 3 V, 370 ohm, 50 ohm scope channel, 2 ns sample interval (SI p4); two 10 Mohm probes (SI p14).
- Bohaichuk: 50 ohm scope in series, 93 fJ, FWHM 14 ns, 300 nm (p7); 0.6 mV discretisation, few mV noise (SI p19); Keithley 4200 (SI p17).
- Maher Fig 1d: 220 K, RS 50k, CL 11.27 nF, VDD 5 V (p2); up to nine oscillators (p1).
- Posa: RS 380 ohm, Vset 1.71 V, Iset ~40 uA, Vset linear in T, both polarities (p3-4).
- Schmid: 20 ps, <1.7 V, 15 ps incubation, few fJ (abstract p1), 600 ps recovery (p8).
- Siglent datasheet: 150 MSa/s, 14 bit, 16 kpts, 20 Vpp HiZ, "divided by 2 for 50 ohm", 50 ohm output, 200 mA, DC +-10/+-5 V, jitter 6.7 ns, burst 1-1e6 cycles. OWON: 100 MHz, 500 MS/s dual, 40M, 1 Mohm/15 pF, 300 Vrms, 1 mV/div, 50 ohm only on other models.
- Manual pp. 24-25 (Task 5 text, burst, pre-pulse, 50 ohm shunt on OSC CH1, C = 1 nF) agrees with the chapter.
- Lab numbers (Vset 2.79, Vreset 0.29, I 0.09/0.67 mA, LRS 0.13-0.45 kOhm, drift 2.90->2.67, 9 V at 4.5 V entered) agree with LAB_CONTEXT.

## Arithmetic redone (all correct except one rounding)
Window edges 2.79+10.05*0.092=3.71 V; upper 0.32+10.05*0.67=7.05 V (text said 7.06, corrected); peak (2.79-0.23)/140=18.3 mA -> 0.91 V; tau 154 ns; Q=1.1 nF*2.47 V=2.7 nC; capacitor energy 3.85 nJ; 559 samples/period, 16384 samples=546 us = 29 periods; period error 0.04 %; jitter error 14 %; 38 mV = 0.76 mA*50; node charges toward 3.0 V through 7.6 kOhm; f(C) scaling 104/54/26 kHz; 5-27x current ratio; 5.4e4 events/s.

## Changed
1. Pollner: text said a high-impedance scope "limits the frequency to a few MHz"; the source gives no such number (only a "severe frequency limitation" in a simulation; 9 MHz is the previous record). Reworded in Findings and in the Q&A.
2. Maher: "converge within tens of cycles" -> "within 15 to 25 oscillation cycles" (p5, p9).
3. Upper window edge 7.06 -> 7.05 V.
4. CREDITS.json: added entries for the three own figures.

## Still doubtful (do not rely on)
- Everything labelled "own model" (54 kHz, 0.4-0.9 V, 110 ns, nJ numbers, window, 190 kHz variant) rests on the G3c quasi-static model with assumed Cp = 0.1 nF, LRS at 8-18 mA (never measured), I_hold = 0.96 mA of loop 2 (not re-verified), no thermal memory. Treat as an estimate, not a prediction to 10 %.
- awg_load_ohm=50 and the factor 2 rest on own file headers and on CH2 being read into 50 ohm; not independently re-read here. Pollner's 2V0 supports the physics.
- Manual Fig. I.3.3d values (0.7-1.4 V, ~1 mA, 3 periods in 0.4 ms) read from a figure, not checked.
- Posa: negative polarity is slightly lower (Thomson effect); "same characteristic in both polarities" is approximate.
- Bohaichuk 93 fJ is the energy into the 50 ohm scope only; the chapter says so.
