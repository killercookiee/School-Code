# Critic's review: oscillator_waveform_sim (25 Nov 2026)

Figure: `Presentation/assets/oscillator_waveform_sim.png` / `.pdf` (half, 6.2 x 4.6 in, 300 dpi).
Script: `Presentation/build/figures/figs_requested_oscillator.py`. Checker reports read: G3a, G3b, G3c.

## Verdict: fixed (small faults only; physics and numbers hold)

## Numbers re-derived independently
My own code (quadrature T_charge = C * integral dV / ((V0 - V)/R_S - I_leak(V)) over the raw up-branches with a
+-50 mV running median, analytic LRS discharge), not the script's integrator:
| quantity | figure / script | own | 
|---|---|---|
| T, f at C = 1.0 nF | 16.52 us, 60.5 kHz | 16.43 us, 60.9 kHz |
| T, f at C = 1.1 nF (drawn) | 18.16 us, 55.1 kHz | 18.07 us, 55.3 kHz |
| discharge time (1.1 nF) | 0.44 us | 0.436 us |
| model peak current | 29.2 mA | 29.2 mA |
| r_on, V_H | 87 Ohm, 0.228 V | 87.5 Ohm, 0.228 V |
| V_set, V_reset (mean of 4) | 2.79, 0.29 V | 2.785, 0.287 V (per loop 2.896/2.797/2.775/2.673; 0.302/0.300/0.248/0.297, same as G3c check) |
| report formula | 11.2 us | 11.17 us |
| largest measured current | 1.7 mA | 1.737 mA (loop 1) |

Against the checkers: G3a check confirms 53 kHz (1.1 nF, thermal model) and a 43-63 kHz drift range; G3b check
confirms 16.47 us / 60.7 kHz; G3c check confirms 59.5-60 kHz and warns that the 45 kHz end at V_set = 2.90 V depends on
extrapolating the leak. This script uses loop 1's own measured branch up to its own V_set (no extrapolation) and gets
46 / 42 kHz, so the drift range 42-70 kHz in ASSETS is consistent with both checks. Nothing withdrawn by a checker
appears in the figure (no "almost all energy in the device", no thermal-runaway claim, peak current flagged as a model
output against the measured 1.7 mA).

## Faults found and fixed (script edited, rebuilt, PNG re-read)
1. Annotation "T ≈ 17–18 µs" did not match "f ≈ 55–61 kHz" (1/17 us = 59 kHz; 16.52 us was rounded up). Now
   "T ≈ 16.5–18.2 µs, f ≈ 55–61 kHz"; label right-aligned at the axis edge so it no longer runs past the plot.
2. Lower axis said only "Current, I (mA)": now "Device current, I (mA)" (the request asks for the current through the device).
3. Dotted line label "measured up to 1.7 mA" was ambiguous and the 1.7 was hard-coded: now "we measured up to 1.7 mA",
   value computed from the raw loops (1.737 mA), also in the ASSETS note.
4. V_0 had an italic subscript 0: now upright.
5. ASSETS "f annotated" string updated to T = 16.5-18.2 us.

## Remaining caveats (not faults of the figure)
- C_p = 0.1 nF "cable" is assumed (from G3a), not measured; the annotated range covers both 1.0 and 1.1 nF.
- G3a's thermal model (53 kHz) sits 2 kHz below the annotated range; noted in ASSETS.
- The 29 mA spike is a model output far above anything measured (dotted line shows that); instantaneous switching assumed.

## Deck text must change to match
- Request/slide text "period ≈ 18 µs, f ≈ 55 kHz (45–65 kHz)" -> "T ≈ 16.5–18 µs, f ≈ 55–61 kHz (about 42–70 kHz over
  the V_set drift)". The 45–65 kHz range does not match the computed drift range (42–70 kHz; G3a check 43–63, G3c 45–70).
- Lab report estimate: 11.2 us, about 89 kHz (neglects the HRS current), not "about 100 kHz" if a number is given.
