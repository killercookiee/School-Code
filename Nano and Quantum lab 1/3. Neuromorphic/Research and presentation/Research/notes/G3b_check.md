# G3b check (independent checker, 25 Nov 2026)

Chapter: `sections/G3b_simulation_coupled_oscillators.tex` (simulation chapter, Level 1 circuit + Level 2 phase model).
Final state: `check_chapter.sh G3b` -> CHAPTER OK, 12 pages. The brief allows 4-8 pages, or up to 10 for core topics, so this is over length. It does not block the build, and it was left as is.

## 1. Build
It built on the first try (11 pages). There were no overfull boxes and no undefined references. After the edits it builds to 12 pages.

## 2. Re-run of the scripts
I ran `analysis/G3b/run_all.py` from a clean shell (`env -i`, cwd /tmp, neuro_venv python): 394 s, exit 0. All six `results/*.json` are
byte-identical to the author's. Every number in the text was compared with the JSON and logs:
- l1_waveforms: T = 16.47 us, charge 15.68 + discharge 0.80, 19.37 / 14.98 us for R_HRS 31/52k, report formula 11.20 us,
  dlnT/dlnVset 3.32, K = 0.0758 (13 points). All OK.
- l1_coupling_type: C 0.2/0.5/1/2/5/10 % -> anti 1,3,1,8,10,10; R 2k in 10/10, 5k 5/5, 10-50k anti 10/10, 200k 6 anti/4 other;
  56.9 kHz at 10 %. All OK.
- l1_mismatch: **ERROR** in the text (Sec. "Does locking survive", p. 4-5): the locking ranges were shifted by one C_c row (the grid is
  1/2/5/10/20 %, the text listed 2/5/10/20 %). Corrected to <3.3 % at 1 %, 3.3-6.7 at 2 %, 6.7-10 at 5 %, 10-17 at 10 %, 17-24 at 20 %. The
  conclusion (a 3 % static Vset mismatch needs C_c/C >= 10 %) still holds. "Up to 0.8 cycles" was corrected to 0.75 (the largest phase of a
  locked state); 0.8+ occurs only in unlocked runs. The jitter numbers (82+-17, 65+-20, 52+-13, 35+-7 deg; 4/8, 8/8, 7/8, 8/8) are OK.
- l2_coloring: 193/7, 96.5 +- 1.3 %, 88.5 %, median width 46 deg, 6-node graph merged 200/200, h4 22 % / 1 %. All OK.
- l2_maxcut: p = 0.9988 at N=8 (799/800). **The text said 100 % / "every run"**: corrected to 99.9 % in the takeaways, the table, the
  literature table and "What to say". The other p values, ratios, TTS and the no-SHIL value 0.459 are OK. The table caption's "1-3 graphs with
  p=0 at N=64" was not computed by the script; I reworded it to the bound the data support (p_min = 0 and the median is finite, so 1 to 3).
- l2_memory: **ERROR**. "Both perfect up to 4 flips" is wrong: Hopfield is 0.995 at 4 flips. Corrected to 3 flips (4 for the oscillators).
  "Advantage 2-3 standard errors" is overstated: the unpaired z is 1.7 at 8 flips and 2.1 at 10 flips. Rewritten, with the caveat that the
  inputs are not like for like (phase noise, noise schedule).
- The QA "60 kHz circuit, 64 nodes: 0.5 s" is wrong: 5e4 cycles / 60.5 kHz = 0.83 s. Corrected to 0.8 s.

## 3. Independent re-derivation (own code in the scratchpad, not the author's functions)
- Analytic period, by hand and with my own piecewise-exponential code: T = 16.47 us (60.7 kHz); 19.37 / 14.98 us for 31 / 52 kOhm;
  dlnT/dlnVset = 3.32 (1.55 at V0 = 6 V, so the "larger V0 helps" remark is right). OK.
- Power: <v> = 1.881 V, I = 0.212 mA, P_supply = 0.848 mW = P_device 0.346 + P_RS 0.502 mW (energy balance closes), 13.96 nJ per cycle,
  65 x 13 uW. OK.
- Peak discharge current in the model: Vset/R_LRS = 9.3 mA, which is five times the largest current we measured (1.7 mA). This was not stated
  in the chapter; I added it to the assumptions and to "What not to claim" (vii).
- Two capacitively coupled oscillators (my own RK4, 2 ns step, instantaneous switching): anti-phase in 4/4 starts, 58.8 kHz (author 58.6). OK.
- Resistive coupling (vectorised RK4, 4 ns step, no tau_sw, 8 starts per value): in-phase 8/8 at 2k, 2/8 at 5k, anti-phase 8/8 at 10/20/50k.
  This reproduces the author's pattern, so the result does not come from the integrator or from tau_sw.
- Manual's 6-node graph, repulsive Kuramoto (my RK4, no noise, 500 starts): nodes 1 and 6 merge in 500/500, sum cos = -3.00, and the Jacobian
  has no positive eigenvalue. The stability argument in the text is correct.
- Pattern overlaps -0.12 / 0.04 / 0.04. OK.
- Factor-of-two check: there is no 50-ohm element in this chapter (DC circuit), so it does not apply. The units in Eq. 1.2 are consistent.
- Assumptions with no support in the data: R_HRS is a constant 40k (the data span 31-52k; the chapter shows the resulting range); R_LRS is ohmic
  (the measured LRS is a voltage clamp); tau_sw = 20 ns is assumed; the reset is instantaneous, although the supervisor's data show 0.1-1 us
  relaxation, comparable to the 0.8 us discharge (I added this); K = 0.08 comes from one run, and its +-30 % is a guess (now said so). The
  schedule claims "fixed before the results were seen" and "not tuned" cannot be verified; I reworded them to what the code shows.

## 4. Statements about our measurement (LAB_CONTEXT.md, Lab Report/main.tex)
Vset 2.79+-0.09, Vreset 0.29+-0.03, HRS 52->31k, R_LRS 0.13-0.45k, 1.7 mA max, Vset 2.896/2.797/2.775/2.673 (falling monotonically; report
table, App.), the Task-5 design (RS 10k, 1 nF, 4 V, about 100 kHz, 11 us formula, "neglects HRS current" at report l.497-499), RS > 4.3k,
relaxation 0.1-1 us, 1 of 5 devices switched, no oscillator measured: all match. The manual's Fig. I.3.4 caption does say "South Africa" (page 6);
its Ref. 6 is Maher 2024. I checked the manual's graph edges against the figure image (11 edges, as in the script) and found Maher's Fig. 3
South-America graph isomorphic to it, so the "same graph" claim holds. I added a note that the 71.5k HRS after the thermal cycle gives 72 kHz.

## 5. References (doi2bib on all 6 entries)
maher2024cmos, schmid2024picosecond, dutta2021ising, parihar2017vertex, wang2019oim, posa2023interplay: every DOI resolves, and title, first
author, year and journal match. I checked the quoted numbers in the local PDFs:
- Maher: 1 % C_c (p.3), 30.0 deg (p.4), 10 cycles colouring (Fig.3), 15 cycles and >42 % for 9 nodes (p.7), 13 uW and <1 us (p.8). OK.
  **Wrong cite**: "resistors give positive J [maher]". Maher does not say this; I re-cited it to Dutta (ferromagnetic, positive J).
  **Wrong cite**: "C_c lowers frequency, as noted by Parihar 2017". Parihar 2017 does not say it. Maher says it, citing Parihar 2014; re-cited.
  The QA's "capacitive coupling does not shift DC points, which is why experiments use it [maher]": Maher's stated reason is non-dissipative
  power exchange. Rewritten.
- Dutta (preprint): 40 kOhm in-phase, 30 % -> 96 % with >600 cycles, 1.3e7 solutions/s/W, quantum annealer comparison, 99 % TTS definition. OK.
  "500-87 MHz for 100 nodes" was reworded to the source (about 500 MHz small, 87 MHz at 100 nodes). **Important omission**: Dutta's pair
  measurements ran with second-harmonic injection on (C_SHIL 20 pF, phases 40/220 deg). Added as the evident difference from our free-running
  model.
- Wang: Eqs. 9-10 and K ~ 0.02 are OK. **The G-set size is 800-3000, not 800-2000**: corrected, and marked as simulation.
- Schmid: 15 ps incubation, a few fJ, 100s of ps relaxation. OK. Posa: ~30 nm gap, Joule plus field. OK.

## 6. Figures and PDF pages
All six figures and all 12 built pages were viewed. Fixed:
- coupling_type: the legend overlapped the data points at 200 kOhm. I moved it below the panels and replaced the 10^0/10^1 axis labels with
  plain ticks.
- locking_mismatch: the log y-axis showed only 10^0 and 10^1. It now has ticks 1/2/5/10/20. The panel title implied a filter; it now says the
  labels count slip-free runs.
After rerunning both scripts their JSON outputs are still byte-identical. The other figures are legible and have units. Every figure has an
`\owncredit` line.

## Still doubtful (do not rely on these in the exam)
- Every number is from an idealised model (ohmic LRS, constant HRS, instantaneous reset, no thermal crosstalk); none is measured.
- The resistive-coupling "anti-phase" result: it is robust within the model, but the model omits SHIL and the transistor load that Dutta had.
- K = 0.08 rad/cycle from one fit. Every cycle count, TTS and second scales with 1/K, and the +-30 % is a guess.
- The model discharge current (~9 mA) is far above anything the device carried. R5C5's real oscillator behaviour is untested.
- The memory "advantage" (1.7-2.1 s.e., non-identical inputs).
- The 13-country border list is from general geography (marked unverified). The "laptop solves 64-node Max-Cut in under a second" remark is
  marked unverified.

## Doubts raised in proofreading

- "Estimate worth showing": 4 V x 0.21 mA = 0.84-0.85 mW; x 16.5 us = 14 nJ drawn from the supply (consistent with the confirmed 14-15 nJ from the supply; capacitor energy 3.85 nJ is a different quantity); 0.85 mW / 13 uW = 65, "about 60 times" acceptable. Not an error, unchanged.
- Takeaway "1.5 times the 11 us" (16.5/11.2 = 1.47) and G3a 53 kHz vs G3b 61 kHz: different assumptions (R_HRS 34 kOhm + 100 pF cable in G3a, 40 kOhm without cable here), both within the confirmed 45-70 kHz. Added one clause after "The circuit simulation gives 60.5 kHz" naming G3a s 53 kHz and why.
- "Likely questions" 0.8 s at 60 kHz (5e4 cycles) vs table 0.5 s at 100 kHz: 5e4/60 kHz = 0.83 s, 5e4/100 kHz = 0.5 s. Consistent, unchanged.
- (G3a caption factor 1.3-2 vs 0.66) see G3a_check.md.
