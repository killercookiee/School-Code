  {
    kind: "rows", section: "Outlook",
    title: "Four measurements on this chip would test our open points",
    fig: "exp_E4_pset_vs_stage.png", figW: 5.4,
    headW: 0.37, headSize: 16, fontSize: 15,
    items: [
      { head: "*I*(*V*) loops at 3 or 4 stage temperatures", text: "Is the set purely thermal? Then *P*_{set} reaches 0 at *T*_{IMT} (right, model); at 50 °C: 0.08 or 0.13 mW", color: "hot" },
      { head: "Task 5, as in the lab manual", text: "Enter 2.0 V: ≈ 55 kHz (40 to 70 kHz, model); faster at 2.25–2.5 V. A drift within the burst tests “no thermal memory”", color: "ink" },
      { head: "Pulse series on R5C5 up to the generator limit", text: "Limit ≈ 10 V on the device; scaled from 2p2 (set at 4 to 5 mW), R5C5 needs 10 to 16 V: its threshold, or longer pulses", color: "ink" },
      { head: "Two oscillators, coupled by a capacitor *C*_{c}", text: "Simulation: identical ones lock in anti‑phase for *C*_{c} ≥ 5 % of the oscillator’s *C*; 10 % detuned ones need 10 %", color: "green" },
    ],
    source: "Predictions, not measured · lines: own model through our point (5 Nov 2026; 26 °C: fit intercept) · purple: Pósa 2023 [6] · 2p2: supervisor's data (Zs. Pollner) · limit: manual",
    notes: `[0:45]
Message: four measurements on this chip would test our open points.
Axes: set power in mW against stage temperature in °C; model lines.
Labels: black diamond = measured, 0.26 ± 0.02 mW. Orange = purely thermal, zero at 61 °C, dotted line. Purple dashed = group's 2023 law, zero 14 K higher.
Graph: at 50 °C, orange dot 0.08 mW = purely thermal; purple 0.13 mW = more than heat.
Result: Task 5 at 2.0 V entered: about 55 kHz, watch for drift. Pulses to 10 V. Coupled oscillators.`,
  },
