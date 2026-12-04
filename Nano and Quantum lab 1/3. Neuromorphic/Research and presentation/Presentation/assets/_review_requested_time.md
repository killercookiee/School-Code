# Critic's review: time_scales_ladder.png, pulse_power_ladder.png (25 Nov 2026)

Code: `Presentation/build/figures/figs_requested_dynamics.py` (rebuilt; ASSETS.json entries re-merged).
Sources opened: B4_check.md, B6_check.md, G2a_check.md, G2b.json (no G2b_check.md yet), schmid2024picosecond.pdf
(p.1, p.7 Fig. 5 caption, p.8), pollner2026vo.pdf (Fig. 5 caption, p.8), raw files of task_4 and teacher data/lab2.

## time_scales_ladder.png: fixed (one wording fault)
Layout: no overlap or clipping, all text >= 13 pt, the two lanes are readable, Hot = set, Cold = reset/recovery.
Axis "Time, t" carries its units on the tick labels (10 ps ... 10 us); acceptable for a log ladder.

Numbers re-derived:
- Delay on the pulse top (15 distinct 5 V shots; 11_56_25 is a byte-identical copy of 11_56_14, confirmed by hash):
  my own script gives 39 +- 3 ns (plateau = CH2 > 0.9 max), the figure 37 +- 5 ns (CH2 > 0.97 max); every shot is
  30 or 40 ns, so the value is set by the 10 ns sampling. G2b (unchecked) gives 35 +- 6 ns. Consistent; kept.
- Set: with the figure's definition R halves in 1-3 samples (11_56_52 needs 3: 22.3 -> 16.6 -> 11.4 -> 9.5 kOhm
  against a half of 10.8 kOhm), with mine in 1-2. "<= 30 ns" is the conservative bound; kept.
- t50 0.12 +- 0.03 us (0.025 computed) and 1.05 us at 2.0 V: same code as relax_2p2_recovery, reproduced by G2b.
- Schmid 2024: "15 ps < t_inc < 30 ps" (p.8), 20 ps pulses (p.1), "recovered within 600 ps" with a 20 ps 0.2 V
  read-out pulse (Fig. 5c caption, p.7), gap ~30 nm: all correct, agree with B4/B6 checks.
- Pollner 2026: 4.4 ns (0.31 V, green), 9.6 ns (0.53 V, blue), 28.8 ns (0.59 V, yellow), >> 100 ns (0.64 V, red),
  gap 30-60 nm: correct.

Fixed: the label said "reset with 0.31-0.59 V left on the device". The paper (Fig. 5 caption) calls these
"readout voltage offsets" of the drive pulse; they are not a measured voltage on the device. Now: "reset with a
0.31-0.59 V readout offset: 4.4-29 ns". ASSETS "shows" changed the same way.

## pulse_power_ladder.png: fixed (bracket wording, footnote on the systematic)
Layout: no overlap, all text >= 13 pt, 6.2 x 4.6 in after the crop. Hot = sets, Slate = no switch.

Numbers re-derived with my own script from the raw files:
- R5C5 pulse: CH2 clipped at 2.565 V, reconstructed 4.5 V; CH1 plateau ~8.5 mV, eta 0.98 -> R ~ 51-52 kOhm,
  V = 8.98 V, P = 1.56 mW (figure 1.58 +- 0.04). Matches G2a check (8.98 V, 1.58 mW).
- 2p2 4 V (11_49_46): plateau R 20-24 kOhm with CH2 clipped at 3.88 V; corrected for the clip ~23.5 kOhm,
  V = 7.97 V, P = 2.7 mW (figure 2.7 +- 0.2).
- 2p2 5 V, R before the drop, 15 shots: 4.77 +- 0.15 mW with my window, 4.72 +- 0.14 with the figure's (4.7 +- 0.1).
- DC 0.26 +- 0.02 mW = G2a / LAB_CONTEXT four-loop value. Ratio 1.58/0.26 = 6.2 -> "6 x".
No checker report for G2b exists yet; the entry keeps "verified": "own recomputation, chapter check pending".

Fixed:
1. Bracket "DC needs 6 times less power" was misleading: the pulse at 6x the DC set power did NOT set, so 6 is a
   lower limit. Now "6 x DC set power, still no set: slow heat paths help".
2. Footnote: the edge transient (parasitic current of the chip, G2b) is not removed and lowers R on a 133-333 ns
   pulse (the 4 V shot's R still rises from 20 to 24 kOhm along the top), so the drawn powers are upper estimates.
   The G2b kernel-fit values are 1.5 / 2.4 / 3.8 mW (listed in the ASSETS entry). The message (R5C5 pulse < the
   power at which 2p2 stays off) holds with either set.

## Numbers the deck text must match
- Delay before the 2p2 set: 37 +- 5 ns (not "30 ns" / "30 +- 10 ns").
- 2p2 set: "R halves within 1-3 samples, <= 30 ns" (not "within one 10 ns sample", true only for some shots).
- Pulse powers: 2p2 at 8 V 2.7 mW and at 10 V 4.7 mW (not 2.9 / 4.5 mW from the single-shot 22 kOhm, as in B4);
  R5C5 1.6 mW; "6 times the DC set power without switching" (not "DC needs 6 times less power").
- Pollner offsets: "readout offset 0.31-0.64 V", not "voltage left on the device".
