  {
    kind: "wide_figure", section: "Outlook",
    title: "Simulation: our oscillators could cut a graph, if they matched",
    fig: "exp_E1_maxcut_mismatch.png",
    takeaway: "Simulation, not measured: best cut in 799 of 800 runs; locking needs ≤ 5 % *V*_{set} mismatch",
    source: "Own simulation (ch. G3b), measured *V*_{set}, *V*_{reset}: phase model of Wang & Roychowdhury, LNCS 2019, 2nd‑harmonic injection; locking: circuit model, two R5C5 oscillators, *C* = 1 nF",
    notes: `[0:45]
Message: Simulated, eight of our oscillators solve a small Max-Cut, if devices match.
Labels: Left: amber = phase 0°, pink = 180°; solid = cut edge, dashed = uncut, green = cut. Right: dot locked, cross unlocked.
Numbers: cut 10 of 12 = best; 799 of 800 runs.
Result: Two oscillators lock up to 5 % mismatch, at Cc/C = 20 %. Orange = our 8 % fall, amber = 3 % s.d.
Caveat: Simulation with our thresholds, not measured. 8 % = drift of one device, like a mismatch.`,
  },
