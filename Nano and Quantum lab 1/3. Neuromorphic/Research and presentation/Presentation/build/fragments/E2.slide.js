  {
    kind: "wide_figure", section: "Outlook",
    title: "Simulated: our switch spikes, rate‑codes and classifies",
    fig: "exp_E2_neuron_sim.png",
    figCaption: "**Simulation with our measured thresholds, not measured** · R5C5 with *C* = 1 nF across it · right: 40 neurons, mean ± SD of 10 seeds",
    takeaway: "Suits event‑driven edge sensing, small classifiers · ≥ 3.85 nJ per spike (capacitor, 1 nF)",
    source: "Own simulation, study file ch. G3c: measured leak of R5C5, *V*_{set} = 2.79 V, *V*_{reset} = 0.29 V, *I*_{hold} = 0.67 mA, instant switching · 10 %: device spread in Yi et al. [4]",
    notes: `[0:45]
Message: Simulated, not measured, from our thresholds: switch plus 1 nF spikes.
Axes: Left, rate (kHz) against input (mA). Right, accuracy (%), two-moons task.
Labels: Green: model rate, grows with input. Blue band: silent below 92 µA. Orange: latched above 0.67 mA. Dot: 207 kHz max.
Graph: Grey: no neurons, 88 %. Green: 40 neurons, 97 to 98 %. Amber: 10 % spread. Bars: SD.
Meaning: Edge sensing, coincidence detection, small classifiers.
Caveat: ≥ 3.85 nJ per spike (capacitor). Our 3 % is mostly drift, assumed random.`,
  },
