// deck_spec.js : content of the talk "Neuromorphic electronics: VO2 nanogap memristors" (storyline version 2, review round 2 and the finishing pass)
// One object per slide; the look lives in build_deck.js; the format is described in DECK_API.md.
// Every outside number on a slide is listed in NUMBERS.md; what the critics asked and what was done: QA_LOG.md.
//
// Speaker notes (26 Nov 2026): labelled points, not a script. Line 1 "[m:ss]" = time budget of the slide; then one
// "Label: text" per line (Message, Set-up, Picture, Axes, Labels, Graph, Numbers, Result, Meaning, Caveat, Whose data,
// Next; 3 to 7 lines). 120 words per minute, labels counted: a note holds at most two words per second of its budget.
// "[pause] " starts the first point of a slide that opens a new part. Order (26 Nov): 28 main slides (Outlook 21 to 26:
// coupled oscillators, neuron and Ising machines, then the four expansion slides E1 to E4), summary 27, closing 28,
// backup 29 to 34. The comments "(was N)" give the slide number before today's reordering.
// Backup notes: "[backup]", the question(s) the slide answers, a "Short answer:" to say first, then the material.
// Markup reminder: a colour span {hot:...} must not contain a subscript or superscript ("}" ends the span).
// Non-breaking spaces (U+00A0) are typed directly between a number and its unit in titles, heads and takeaways.

const OWN = "Own measurement";
const SUP = "supervisor's data (Zs. Pollner), device 2p2, same chip and set-up, 22 Oct 2026; own evaluation";
const SUP_SHORT = "supervisor's data (Zs. Pollner), device 2p2, 22 Oct 2026; own evaluation";

const main = [
  // ------------------------------------------------------------------ 1 (was 1)
  {
    kind: "title", section: "Motivation",
    title: "Neuromorphic electronics: VO₂ nanogap memristors",
    subtitle: "A volatile vanadium dioxide (VO₂) switch as the firing element of an artificial neuron",
    linesSize: 14, linesY: 5.2,
    lines: [
      "**Phi Nguyen Ba**",
      "Lab partner: Mariana Uribe Unigarro · measurement pair 11",
      "Nanotechnology and Quantum Applications special laboratory 1",
      "Budapest University of Technology and Economics (BME),",
      "Faculty of Natural Sciences",
      "26 November 2026",
    ],
    fig: "photo_setup_labeled.png",
    figCredit: "Own photo: our set-up",
    notes: `[0:25]
Message: Good evening. I am Phi Nguyen Ba; with my lab partner, Mariana Uribe Unigarro, I measured VO2 memristors: tiny switches like the firing part of a neuron.
Picture: Our bench: power supply, waveform generator, microscope, oscilloscope, needle probes on the chip.
Next: Why would anyone want such a device?`,
  },
  // ------------------------------------------------------------------ 2 (was 2)
  {
    kind: "wide_figure", section: "Motivation",
    title: "Computers move data; brains compute where they store",
    fig: "von_neumann_vs_neuromorphic.png",
    cardW: 3.2, cardH: 1.5,
    cards: [
      { value: "415 TWh", label: "data centres in 2024: 1.5 % of the world's electricity", color: "ink" },
      { value: "≈ 200 ×", label: "energy: one off-chip (DRAM) memory access against one multiply-add", color: "ink" },
      { value: "≈ 20 W", label: "the human brain, with 86 billion neurons", color: "ink" },
    ],
    source: "IEA, Energy and AI (2025) · Sze et al., Proc. IEEE 105, 2295 (2017) · Mehonic and Kenyon, Nature 604, 255 (2022) · Azevedo et al., J. Comp. Neurol. 513, 532 (2009)",
    notes: `[1:05]
Message: A computer moves data between memory and processor; that can cost more energy than the computing itself.
Picture: Left: processor computes, memory stores, a narrow bus between them. Orange squares = data shuttled back and forth.
Labels: Right: blue circles = neurons, they sum and fire. Orange lines = synapses, they store a weight. Computing and storing in the same place.
Numbers: Middle card: one off-chip (DRAM) memory access costs about 200 times one multiply-add. Top card: data centres in 2024, 415 TWh, 1.5 % of the world's electricity. Bottom card: the brain, about 20 W, 86 billion neurons.
Meaning: Neuromorphic electronics copies the brain's idea in hardware.
Next: Which devices does such hardware need?`,
  },
  // ------------------------------------------------------------------ 3 (was 3)
  {
    kind: "wide_figure", section: "Motivation",
    title: "A neural network needs two devices: one stores, one fires",
    fig: "synapse_vs_neuron_iv.png",
    takeaway: "Our VO₂ device is the second kind, {hot:volatile}: it has a set voltage *V*_{set} and a reset voltage *V*_{reset}",
    source: "Sketches, not data: own drawing after the lab manual · Aguirre 2024 [1], Liu 2023 [2], Huang 2024 [3]: course references, listed on the last slide",
    notes: `[0:50]
Message: A hardware neural network needs two kinds of device: one stores, one fires.
Axes: Sketches, not data: I against V.
Labels: Blue = HRS, high resistance. Orange = LRS, low resistance. Dotted arrows = set and reset. Grey = states in between.
Graph: Left, non-volatile: set at +V, reset at −V; at V = 0 both states stable: a synapse, stores a weight. Right, volatile: set at V_set, falls back by itself at the smaller V_reset; only the HRS is stable. Faint loop = opposite polarity.
Result: Threshold and reset, like a neuron: our VO2 device.
Next: The plan.`,
  },
  // ------------------------------------------------------------------ 4 (was 4)
  {
    kind: "contents", section: "Motivation",
    title: "Contents",
    active: -1,
    items: [
      { head: "Motivation and background", text: "Why new hardware, and why VO₂ switches" },
      { head: "Task 1: the DC set-up", text: "*I*(*V*) test on a reference resistor" },
      { head: "Task 2: *I*(*V*) loops of the devices", text: "Set and reset voltage; which devices switch" },
      { head: "Task 3: *R*(*T*)", text: "Transition temperature; the device as its own thermometer" },
      { head: "Task 4: pulses", text: "Set-up and its test, set time, recovery" },
      { head: "Task 5: the oscillator", text: "Predicted from our loop (not measured)" },
      { head: "Outlook and summary", text: "Coupled oscillators, simulations, quantum link, next steps" },
    ],
    fig: "three_families.png", figX: 6.95,
    source: "Own drawing: three families of neuromorphic hardware; a volatile VO₂ switch serves the two marked ones · CMOS: standard silicon transistor technology",
    notes: `[0:30]
Message: After the material, the talk follows the five tasks of the lab.
Picture: Three families of neuromorphic hardware. "this lab" marks the two a volatile switch serves: spiking neurons and oscillator computing. Left: non-volatile crossbars = the synapses.
Next: The material; then Tasks 1 to 5: DC set-up, loops, R(T), pulses, the predicted oscillator; outlook, summary.`,
  },
  // ------------------------------------------------------------------ 5 (was 5)
  {
    kind: "figure_text", section: "Background",
    title: "VO₂ turns from an insulator into a metal near 67 °C",
    fig: "vo2_transition.png", figW: 6.5,
    fontSize: 20, gap: 18,
    points: [
      { head: "Below: {cold:insulator}", text: "V–V pairs and electron repulsion open a gap of about 0.6 eV" },
      { head: "Above: {hot:metal}", text: "evenly spaced V chain, delocalised electrons" },
      { head: "First-order transition", text: "lattice and electrons change together; resistance jump of about 10^{3} in thin films, with hysteresis" },
    ],
    takeaway: "Insulator–metal transition (IMT): a resistance switch driven by the temperature",
    source: "Own drawing · bulk transition 340 K ≈ 67 °C: Pouget, C. R. Phys. 22, 37 (2021) · gap: Biermann et al., Phys. Rev. Lett. 94, 026404 (2005) · thin films: Pósa et al. 2023 [6]",
    notes: `[0:55]
[pause] Message: VO2 turns from an insulator into a metal above about 67 °C.
Picture: Top left, cold: V atoms in tilted pairs, electrons localised; pairing and electron repulsion open a gap of about 0.6 eV. Top right, hot: evenly spaced V chain, electrons delocalised: a metal.
Axes: Bottom sketch: resistance, log scale, against temperature.
Labels: Orange = heating, blue = cooling; double arrow = several orders of magnitude.
Graph: At the transition the resistance jumps; heating and cooling differ: hysteresis. First order: lattice and electrons change together.
Numbers: Bulk 340 K, about 67 °C. Thin films: a jump of about 1000 times.
Next: Trigger it with a voltage.`,
  },
  // ------------------------------------------------------------------ 6 (was 6)
  {
    kind: "figure_text", section: "Background", side: "left",
    title: "In a 30 nm gap the current heats the VO₂ to its transition",
    fig: "device_nanogap.png", figW: 6.8,
    fontSize: 20, gap: 18,
    points: [
      { head: "Two electrodes, gap ≈ 30 nm", text: "Pt on Ti, on a VO₂ film 50 nm thick" },
      { head: "The current heats the gap", text: "mainly self-heating (lab manual); in the group's published devices the electric field also lowers the resistance" },
      { head: "{hot:Volatile}", text: "the orange volume is metallic only while the current heats it" },
    ],
    takeaway: "{cold:High resistance state (HRS)} at low voltage · {hot:low resistance state (LRS)} while the gap is hot",
    source: "Own drawing (schematic); layer stack as in the lab manual, Fig. I.3.1b († not shown there) · mechanism: lab manual, p. 4; Pósa et al., ACS Appl. Nano Mater. 6, 9137 (2023)",
    notes: `[0:55]
Message: In a 30 nm gap the current heats a small VO2 volume until it turns metallic.
Picture: Top view: two Pt electrodes facing across the gap. Cross-section: Pt 60 nm on Ti 5 nm, VO2 film 50 nm, SiO2, substrate (dagger: not shown in the manual).
Labels: Blue = insulating VO2. Orange = the heated active volume, metallic.
Result: Low voltage: insulating gap, HRS. More voltage: the current heats the orange volume, a metallic path forms: LRS. Power drops: it cools, insulating again: volatile.
Caveat: Manual: mainly self-heating. In the group's published devices the electric field contributes as well.
Next: How we measured: Task 1.`,
  },
  // ------------------------------------------------------------------ 7 (was 7)
  {
    kind: "figure_text", section: "Task 1",
    title: "Task 1 · DC set-up: two voltage readings give bias and current",
    fig: "circuit_dc.png", figW: 6.3,
    textFig: { file: "photo_chip_labeled.png", h: 2.35 },
    fontSize: 16, gap: 8,
    points: [
      { head: "A 5 × 5 array of devices on the chip", text: "needle probes on the pads of R5C5 (row 5, column 5)" },
      { head: "Series resistor *R*_{S} = 2.170 ± 0.005 kΩ", text: "limits the current; the two inputs give *V*_{bias} and *I*" },
      { head: "Test on a 4.7 kΩ resistor: 5.17 ± 0.01 kΩ", text: "multimeter through the needles: 5.20 ± 0.05 kΩ; 10 % above nominal (open)" },
    ],
    source: "Own photos (resistor: taken during the probe test of Task 4) and own drawing after the lab manual (Fig. III.1.2) · AO0: analogue output; AI0, AI1: analogue inputs of the data acquisition card · one point per 150 ms",
    notes: `[1:10]
[pause] Message: Task 1, the DC set-up: device in series with a known resistor; two voltage readings give bias and current.
Picture: Chip photo: 5 × 5 array of devices (dashed box). Two needle probes on the pads of R5C5, row 5, column 5 (orange).
Set-up: NI myDAQ. AO0 steps the drive voltage, AI0 reads it, AI1 reads the voltage on R_S = 2.170 ± 0.005 kΩ. At most 2 mA, 16 bit, one point per 150 ms.
Labels: Right box: V_bias = V_AI0 − V_AI1; I = V_AI1 / R_S.
Numbers: Test on the SMD resistor in the small photo, marking 4701 = 4.70 kΩ nominal: 5.17 ± 0.01 kΩ. Multimeter through the needles: 5.20 ± 0.05 kΩ. 10 % above nominal: cause open.
Result: Set-up and multimeter agree: exact, but slow.
Next: Now the devices.`,
  },
  // ------------------------------------------------------------------ 8 (was 8)
  {
    kind: "figure_text", section: "Task 2",
    title: "Task 2 · The device switches on at 2.8 V and off at 0.3 V",
    fig: "iv_loop_r5c5.png", figW: 6.6,
    cardH: 1.05, fontSize: 16, gap: 8,
    cards: [
      { value: "2.79 ± 0.09 V", label: "set voltage *V*_{set}: here the device switches on", color: "hot" },
      { value: "0.29 ± 0.03 V", label: "reset voltage *V*_{reset}: here it falls back", color: "cold" },
    ],
    points: [
      { head: "The jump follows the load line", text: "*I* = (*V*_{drive} − *V*_{bias}) / *R*_{S}; *V*_{drive}: source voltage" },
      { head: "LRS: the bias stays at 0.23–0.30 V", text: "while the current changes by a factor of 2.5" },
      { head: "Volatile", text: "back to the HRS without reversing the bias" },
    ],
    source: OWN + ", device R5C5, 5 Nov 2026 · plot: loop 1 of 4 · cards: mean ± s.d. of four loops (*V*_{set} fell from 2.90 to 2.67 V: backup 33) · drive steps 0.05 and 0.02 V",
    notes: `[1:20]
[pause] Message: Task 2: R5C5 switches on at about 2.8 V and off at about 0.3 V.
Axes: Current I in mA against the bias on the device, V_bias in V. Loop 1 of 4.
Labels: Blue = HRS, orange = LRS. Orange dot = set, 2.90 V in this loop. Blue dot = reset. Dashed lines = load lines of R_S = 2.17 kΩ. Arrows = sweep direction.
Graph: Start at 0 on blue. At the orange dot the bias collapses; the current jumps above 1 mA along the load line. LRS almost vertical: bias 0.23 to 0.30 V while the current changes 2.5 times. Going down, it holds until the blue dot, then falls back.
Numbers: Cards, mean ± s.d. of 4 loops: V_set 2.79 ± 0.09 V, V_reset 0.29 ± 0.03 V. V_set fell from 2.90 to 2.67 V (backup).
Result: Back to the HRS without reversing the voltage: volatile.
Next: Not every device did this.`,
  },
  // ------------------------------------------------------------------ 9 (was 9)
  {
    kind: "figure_text", section: "Task 2", side: "left",
    title: "Task 2 · Only the lowest-resistance device switched below 4 V",
    fig: "iv_five_devices.png", figW: 6.6,
    cardH: 1.05, fontSize: 16,
    cards: [
      { value: "0.26 ± 0.02 mW", label: "power *P*_{set} = *V*_{bias} · *I* in R5C5 just before the set", color: "hot" },
      { value: "≤ 0.20 mW", label: "reached by the four other devices at the 4 V limit", color: "cold" },
    ],
    points: [
      { head: "R5C5: 52.3 ± 0.4 kΩ (5 Nov), visibly the cleanest", text: "our supervisor's choice; the other four: 83–91 kΩ" },
      { head: "A first hint of heat", text: "R5C5 also warmed most per milliwatt; the others four to eight times less (our estimate)" },
    ],
    source: OWN + ", five devices of the same chip, 5 Nov 2026 · resistances: slope of *I*(*V*_{bias}) at low voltage",
    notes: `[0:40]
Message: Of five devices, only R5C5, the lowest resistance, switched below our 4 V limit.
Axes: Up-sweeps: current, log scale, against V_bias.
Labels: Blue = R5C5, 52.3 ± 0.4 kΩ; orange dot = its set at 2.9 V, loop 1. Grey = R1C1, R1C2, R1C3, R3C2, 83 to 91 kΩ: no switching.
Numbers: R5C5 before the set: 0.26 ± 0.02 mW. The others: at most 0.20 mW.
Meaning: A first hint that heat matters.
Next: Task 3: the temperature.`,
  },
  // ------------------------------------------------------------------ 10 (was 10)
  {
    kind: "figure_text", section: "Task 3",
    title: "Task 3 · The resistance falls about a thousandfold at 61 °C",
    fig: "rt_r5c5.png", figW: 6.6,
    textFig: { file: "stage_peltier.png", h: 1.36 },
    cardH: 1.0,
    cards: [
      { value: "61 ± 1 °C", label: "transition on heating, *T*_{IMT}: where *R* crosses 1 kΩ", color: "hot" },
      { value: "58 ± 1 °C", label: "on cooling; hysteresis 2.7 ± 0.4 K", color: "cold" },
    ],
    takeaway: "About 5 K (± 2 K) below the group's nanogap device on heating, equal within error on cooling",
    source: OWN + ", R5C5, 12 Nov 2026 (one run, ≈ 5 K/min) · ±1 °C: reproducibility; absolute scale ±2 K more (thermometer) · bulk: Pouget 2021 (slide 5) · group: Pósa 2023 [6]",
    notes: `[1:30]
[pause] Message: Task 3: on heating, the resistance of R5C5 falls about a thousandfold at 61 °C.
Set-up: Peltier stage heats the chip; PT-1000 sensor beside it. One run, about 5 K/min.
Axes: Resistance, log scale, against the stage temperature in °C.
Labels: Orange circles = heating, blue squares = cooling. Black diamond = DC check before; open diamond = after. Dotted line = 1 kΩ, our definition; dots = crossings. Black arrow = 54 kΩ to 60 Ω. Green dashed = bulk, 340 K, about 67 °C.
Graph: From the black diamond along orange: slow fall, like a semiconductor; then within about 4 degrees to 60 Ω: a metal. Back along blue.
Numbers: 61 ± 1 °C heating, 58 ± 1 °C cooling, hysteresis 2.7 ± 0.4 K. ± 1 = reproducibility; absolute scale about 2 K more. One run; afterwards R a third higher.
Next: Now R tells us the temperature. First: how does 61 °C compare with published values?`,
  },
  // ------------------------------------------------------------------ 11 (was 24)
  {
    kind: "two_figures", section: "Task 3", split: 0.5, capH: 0.78,
    title: "Task 3 · The transition in context, and the activation energy",
    figs: [
      { file: "timt_in_context.png", head: "Our loop next to published transition temperatures", caption: "Ours, 61 / 58 °C, lies inside the published spread: about 6 ± 2 K below bulk (± 1 °C reproducibility; absolute scale ± 2 K more)" },
      { file: "rt_arrhenius.png", head: "Insulating branch: *R* ∝ exp(*E*_{a} / *k*_{B}*T*)", caption: "Activation energy *E*_{a} ≈ 0.24–0.26 eV near room temperature (rising towards the transition): about half of the 0.6 eV gap" },
    ],
    source: "Own data (R5C5, 12 Nov 2026); *k*_{B}: Boltzmann constant · Pouget, C. R. Phys. 22, 37 (2021) · Park et al., Nature 500, 431 (2013) · Pósa 2023 [6]; Pósa et al., Nanomaterials 11, 212 (2021)",
    notes: `[0:40]
Message: Ours lies inside the published spread.
Labels: Left: green dashed = bulk 340 K; dotted = stress-free crystal, 65.0 °C; arrows = group's nanogap device, oxidised films; orange/blue = ours.
Graph: Right: ln R against 1/T; blue cooling, orange heating; green = Arrhenius fits.
Numbers: 6 ± 2 K below bulk. Ea 0.24 to 0.26 eV near room temperature: half the 0.6 eV gap.
Caveat: Film or calibration offset: one run cannot tell.
Next: The curve as a thermometer.`,
  },
  // ------------------------------------------------------------------ 12 (was 11)
  {
    kind: "figure_text", section: "Task 3", side: "left",
    title: "Tasks 2 + 3 · A thermal set would need a hot spot",
    fig: "thermometer_teff_power.png", figW: 6.6,
    cardH: 1.2,
    cards: [
      { value: "60 ± 6 K/mW", label: "thermal resistance *R*_{th}: mean heating per power", color: "ink", size: 28 },
      { value: "44 ± 1 °C", label: "*T*_{eff} at the set: a resistance-weighted mean; other calibrations give 38 to 44 °C", color: "hot", size: 28 },
      { value: "0.201 ± 0.001 mW", label: "at the reset, 3 of 4 loops (a hot spot at 58 °C needs 0.24 ± 0.02 mW)", color: "cold", size: 28 },
    ],
    takeaway: "Only 44 °C on average at the set: the {hot:hot spot} is inferred, a field contribution not excluded",
    source: "Own analysis: four loops (5 Nov) read with our *R*(*T*) curve (12 Nov); ±: scatter of the loops · method: Pósa 2023 [6] · hot spot imaged: Kumar et al., Adv. Mater. 25, 6128 (2013)",
    notes: `[1:40]
Message: The device is its own thermometer; a thermal set would need a hot spot.
Axes: Effective temperature T_eff in °C (each resistance of the loops of 5 Nov read with the R(T) curve of 12 Nov) against dissipated power P = V_bias · I, in µW.
Labels: Blue circles = four loops. Green line = mean heating. Grey band = set. Black dot = 44 ± 1 °C at the set. Orange dotted = T_IMT, 61 °C; arrow = 16 to 23 K below. Orange dashed = 1.9 times the mean rise: 35 K, not 18 K; inferred.
Graph: A straight line: the bending of I(V) is mostly Joule heating. A resistance is a weighted mean; a thermal switch is decided at the hottest point.
Numbers: R_th 60 ± 6 K/mW. 44 ± 1 °C = loop scatter; other calibrations 38 to 44 °C. Reset: 0.201 ± 0.001 mW in 3 of 4 loops; a hot spot at 58 °C needs 0.24 ± 0.02 mW: consistent.
Caveat: Hot spot inferred, not imaged; a field contribution not excluded, the group found one.
Next: Does the bending follow the power or the voltage?`,
  },
  // ------------------------------------------------------------------ 13 (was 20)
  {
    kind: "wide_figure", section: "Task 3",
    title: "Tasks 2 + 3 · Below 0.8 *P*_{set} the non-linearity follows the power",
    fig: "mechanism_power_vs_voltage.png",
    takeaway: "A field term exp(−*V*/*V*_{c}) needs a characteristic voltage *V*_{c} > 15 V (published device: 8–10 V)",
    source: "Own analysis of the HRS branches of cycles 1–3 (R5C5, 5 Nov 2026); *R*_{0}: low-bias resistance of each cycle · published device: Pósa et al. 2023 [6], Figs. 2b and 3b (read from the plots)",
    notes: `[0:40]
Message: Below 0.8 P_set the resistance follows the power, not the voltage: mostly heating.
Axes: −ln(R/R0), drop from the low-bias R0. Left: power, µW; right: voltage, V.
Graph: Left: on the green line up to the dotted 0.8 P_set, rms 0.9 %; beyond, faster: hot spot or field? Right: 5.2 %. Dashed: Vc = 9 V, too steep.
Numbers: Ours needs Vc > 15 V; published 8 to 10 V.
Caveat: A weaker field term not excluded.
Next: Task 4.`,
  },
  // ------------------------------------------------------------------ 14 (was 12)
  {
    kind: "wide_figure", section: "Task 4",
    title: "Task 4 · Pulsed set-up: the transmitted pulse gives *R*(*t*)",
    fig: "circuit_pulsed.png",
    takeaway: "A resistor in a 50 Ω line lets a part of the pulse through: the larger *R*, the smaller the part",
    source: "Own drawing after the lab manual (Fig. III.4.1a, Eqs. III.4.1–2) · *V*_{in}: reference pulse · *V*_{trans}: transmitted pulse · *R*(*t*): raw samples on slide 16, 50 ns average on slide 17",
    notes: `[1:00]
[pause] Message: Task 4: a pulse through the device; the transmitted part gives R(t).
Set-up: The generator sends the same pulse into two 50 Ω lines. Lower, CH2: straight to the scope, the reference V_in (green). Upper, CH1: through the needle probes and the device, V_trans.
Labels: Generator time step 33 ns; scope 1 point = 10 ns. Shields joined by a wire; 50 Ω at the scope.
Graph: Formula at the bottom: V_in / V_trans gives R(t). Z0 = 50 Ω; η = 0.98 ± 0.01, throughput of the probes.
Result: The larger R, the smaller the transmitted part. One point per 10 ns: faster we cannot resolve.
Next: Can we trust it?`,
  },
  // ------------------------------------------------------------------ 15 (was 13)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · On a resistor, pulsed and DC agree to 2.5 %",
    figs: [
      { file: "pulse_sequence.png", head: "Three pulses per shot: read, switch, read again", caption: "Defined here for the result slides: delay, set time and *t*_{50}, the time to recover half-way in log *R*" },
      { file: "pulse_smd_resistance.png", head: "Check on a reference resistor (nominal 4.7 kΩ)", caption: "Pulsed 5.04 ± 0.09 kΩ, DC 5.17 ± 0.01 kΩ: 2.5 % apart, within the uncertainty; +7 % and +10 % above the nominal value (open). A static check at 5 kΩ: in the HRS (50 kΩ) the pulsed error is about 10 %." },
    ],
    source: "Left: own drawing after the lab manual (Fig. III.4.1b–d) · right: own measurements on the SMD (surface-mount) reference resistor, 5 and 12 Nov 2026",
    notes: `[1:05]
Message: Three pulses per shot; on a resistor, pulsed and DC agree to 2.5 %.
Picture: Left, top: read 0.4 V, programming pulse 4.5 V for 333 ns, read 0.25 V. Entered: the device sees about twice.
Labels: Left, bottom (sketch): blue = HRS, orange = LRS. Delay, then set time. t50: half-way back in log R (open circle).
Axes: Right: R in kΩ against time in µs.
Graph: Grey circles: scope range 4 V, ±40 % scatter. Black squares: 80 mV range, ±2 %. Green line: DC value.
Numbers: Pulsed 5.04 ± 0.09 kΩ, DC 5.17 ± 0.01 kΩ: within the uncertainty. 7 % and 10 % above nominal 4.7 kΩ: open.
Caveat: Static check at 5 kΩ; in the HRS, 50 kΩ, about 10 %.
Next: the devices.`,
  },
  // ------------------------------------------------------------------ 16 (was 14)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · Short pulses need more power: no set at 1.6 mW (R5C5), set at 4 to 5 mW (device 2p2)",
    figs: [
      { file: "pulse_r5c5_no_switch.png", head: "Our device R5C5: 1.5–1.6 mW for 333 ns (one shot)", caption: "No switch. During the pulse *R* ≈ 51 to 55 kΩ (green: a constant 51 kΩ): 12 to 20 % below the 62 kΩ of longer low-voltage readings (backup 30)." },
      { file: "relax_2p2_set.png", head: "Device 2p2 (supervisor's data): 133 ns pulses", caption: "5 V entered, 3.8–4.7 mW: here *R* halves within one 10 ns sample after 30 ns on the flat top (15 shots: delay 37 ± 5 ns, s.d.; halving in 1–3 samples). 4 V, 2.3–2.9 mW: no switch." },
    ],
    source: "Left: own data, 12 Nov 2026 · right: " + SUP + " · powers *V*²/*R*: ranges over our evaluations",
    notes: `[1:35]
Message: Short pulses need much more power than DC: R5C5 no set at 1.6 mW; device 2p2 set at 4 to 5 mW.
Labels: Left: one shot on R5C5, V_trans in mV against time in µs. Black = measured; green dashed = constant 51 kΩ. Edge spikes: not used.
Graph: Entered 4.5 V; generator set for 50 Ω, so the device sees about 9 V for 333 ns, 1.5 to 1.6 mW. Black follows green: R 51 to 55 kΩ, 12 to 20 % below the 62 kΩ of longer readings: no switch.
Whose data: Right: Zsigmond Pollner's data, device 2p2, same chip and set-up, 22 Oct 2026; our evaluation.
Axes: Right: R of 2p2 in kΩ against time on the plateau in ns.
Labels: Grey circles: 4 V entered, about 8 V, 2.3 to 2.9 mW: no switch. Orange squares: 5 V entered, about 10 V, 3.8 to 4.7 mW: set.
Numbers: Waits about 30 ns; 15 shots: 37 ± 5 ns. Then 22 to 11 kΩ in one 10 ns sample; halving in 1 to 3 samples: set ≤ 30 ns, only bounded.
Next: after the pulse?`,
  },
  // ------------------------------------------------------------------ 17 (was 15)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · Device 2p2 recovers in 0.1–1 µs; a readout slows it",
    figs: [
      { file: "relax_2p2_recovery.png", head: "Device 2p2 (supervisor's data): back to the HRS", caption: "*t*_{50} = 0.12 ± 0.03 µs at 0.6–0.95 V entered readout (8 shots; about 2× on the device), ≈ 1.0 ± 0.2 µs at 2.0 V (one shot: 1.05 µs). Our reading: the readout heats, so these are upper bounds." },
      { file: "time_scales_ladder.png", head: "Where these times stand", caption: "One point per 10 ns, *R*(*t*) averaged over 50 ns: the recovery is just resolved, the set only bounded. In the group's devices, too, a readout offset slows the reset [8]." },
    ],
    source: "Left: " + SUP + " · right: set, HRS back: Schmid 2024 [7]; reset: Pollner 2026 [8] (arXiv version)",
    notes: `[1:35]
Message: Device 2p2 is back in the HRS in 0.1 to 1 µs; a higher readout slows it.
Whose data: Zsigmond Pollner's, device 2p2, 22 Oct 2026; our evaluation.
Labels: Left: R in kΩ, log scale, against time after the pulse in ns; grey band = pulse. Colours = entered readout, blue 0.6 V to orange 2.0 V; the device sees about twice. Dots mark t50.
Graph: R dips, then climbs back to about 30 kΩ; not exponential: creeps, then jumps. Up to 0.95 V: t50 = 0.12 ± 0.03 µs (8 shots). At 2.0 V: about 1.0 ± 0.2 µs (one shot, 1.05 µs).
Meaning: The readout keeps the filament warm: upper bounds, not the device alone. Pollner et al.: a readout offset slows the reset from ns to beyond 100 ns.
Picture: Right: one log time axis. Top, 2p2: delay 37 ± 5 ns, set ≤ 30 ns (orange arrow), recovery bar. Bottom, the group: set 15 to 30 ps, HRS back within 600 ps. Shaded = faster than one point: recovery just resolved, set only bounded.
Next: R5C5 next to the group's devices.`,
  },
  // ------------------------------------------------------------------ 18 (was 28)
  {
    kind: "table", section: "Task 4",
    title: "Tasks 2–4 · R5C5 next to the group's published nanogap devices",
    fontSize: 16, rowH: 0.54,
    colW: [0.34, 0.3, 0.36],
    rows: [
      ["Quantity", "This work (R5C5)", "Published 30 nm gap devices"],
      ["Set voltage at room temperature", "2.79 ± 0.09 V", "1.71 V (2023; 1.7 to 3.5 V for gaps of 20 to 40 nm); ≈ 0.55 V (2024)"],
      ["Current, power just before the set", "0.092 mA, 0.26 ± 0.02 mW", "about 40 µA, about 65 µW (2023)"],
      ["Reset voltage", "0.29 ± 0.03 V", "about 0.25 V (2024)"],
      ["Field term exp(−*V* / *V*_{c}) in the HRS", "weaker: *V*_{c} > 15 V", "*V*_{c} = 8–10 V (2023)"],
      ["Transition, heating / cooling", "61 ± 1 / 58 ± 1 °C", "66.2 / 59.0 °C (2023)"],
      ["Set time, HRS recovery (our set-up: device 2p2)", "≤ 30 ns; 0.1–1 µs under a readout of 0.6 to 2 V (entered)", "15–30 ps; within 600 ps, weak probe (2024)"],
    ],
    takeaway: "4× the set power, a weaker field term: a longer current path? One hypothesis among several",
    source: "2023: Pósa et al. [6], partly read from its figures · 2024: Schmid et al. [7] · their electrodes Ti/Au (2023: on VO₂/V₂O₅); ours Pt/Ti on VO₂ on SiO₂, as the group's 2026 noise devices",
    notes: `[0:40]
Message: Against the group's 30 nm devices (right column), R5C5 needs 4× the set power; weaker field term.
Numbers: Set 2.79 ± 0.09 V against 1.71 V; 1.7 to 3.5 V for 20 to 40 nm gaps: not unusual. 0.26 mW against about 65 µW. Vc > 15 V against 8 to 10 V.
Meaning: A longer current path? Series resistance or another film looks the same.
Caveat: No image of our gap; last row is 2p2.
Next: Task 5.`,
  },
  // ------------------------------------------------------------------ 19 (was 16)
  {
    kind: "two_figures", section: "Task 5", split: 0.5, capH: 0.78,
    title: "Task 5 · Our loop predicts an oscillator near 55 kHz (model)",
    figs: [
      { file: "circuit_task5_manual.png", head: "Task 5 as the lab manual prescribes it", caption: "Needs *R*_{S} > 4.3 ± 0.2 kΩ (the group's devices: > 4.5 kΩ [8]) and an electromotive force (EMF) *E* of 3.7 to 7.0 V: enter *V*_{e} = 2.0 V (with margin: up to 2.5 V); 4 V would probably latch the LRS." },
      { file: "task5_predicted_trace.png", head: "Predicted CH1 trace (model, not measured)", caption: "2.0 V entered, 10 kΩ, 1 nF: ≈ 54 kHz with 0.1 nF of cable, 59 kHz without; between 40 and 70 kHz over the drift of *V*_{set}; slower or none if the slow heat path matters. The report's 90 kHz left out the leak." },
    ],
    source: "Own model from our loop (assumes DC thresholds on the µs scale, no thermal memory) · circuit, burst and 50 Ω shunt: lab manual, Fig. III.5.1 · short bursts, *R*_{S} limit: Pollner 2026 [8]",
    notes: `[1:40]
[pause] Message: Task 5: our measured loop predicts an oscillator near 55 kHz; we had no time to build it.
Set-up: Left, the manual's circuit: one burst through RS = 10 kΩ; C = 1 nF to ground; dashed Cp = cable. Device R5C5, then 50 Ω on the T-piece. CH1 = 50 Ω × I_dev: device current only. C charges to V_set, the device discharges it to V_reset, again.
Numbers: Needs RS > 4.3 ± 0.2 kΩ; I take 10. Enter 2.0 V: generator set for 50 Ω, so E = 4 V, window 3.7 to 7.0 V.
Labels: Right, model, not measured. Top, orange: CH1 spikes 0.4 to 0.9 V. Arrow: period 18.6 µs. Bottom, blue zoom: leak current up to the green dashed line, 4.4 mV (87 µA), then the set.
Result: 54 kHz with 0.1 nF of cable, 59 without; 40 to 70 kHz over the drift of V_set. The report's 90 kHz left out the leak.
Caveat: No heat memory assumed, but our slow heat path is above 5 to 12 µs, close to the period: lower frequency, or none at 4 V. Start at about 2.3 V entered.
Next: The design in numbers.`,
  },
  // ------------------------------------------------------------------ 20 (was 27)
  {
    kind: "table", section: "Task 5",
    title: "Task 5 · The oscillator design in numbers",
    fig: "loadline_design.png", figW: 5.4, fontSize: 14,
    colW: [0.2, 0.34, 0.46],
    rows: [
      ["*R*_{S} (kΩ)", "EMF window (V)", "At 2.0 V entered"],
      ["2.17", "none", "stable point in the LRS"],
      ["4.7", "3.2 to 3.5", "stable point in the LRS"],
      ["10", "3.7 to 7.0", "oscillates: the design value"],
      ["22", "4.8 to 15", "stable point in the HRS"],
    ],
    note: "*E* (EMF) = 2 × the entered amplitude. Oscillates if *V*_{set} + *I*_{set}*R*_{S} < *E* < *V*_{reset} + *I*_{reset}*R*_{S}. Entering 4 V (*E* = 8 V): probably latched in the LRS.",
    noteY: 4.1, noteSize: 14,
    takeaway: "Oscillation needs *R*_{S} > 4.3 ± 0.2 kΩ; *E* = 4 V is only 0.1–0.3 V above the onset: enter 2.25–2.5 V",
    source: "Own model from the loop of R5C5 (*I*_{set} = 0.092 mA, *I*_{reset} = 0.67 mA) · circuit, burst, 50 Ω shunt: lab manual, Fig. III.5.1, pp. 24–25 · short bursts, *R*_{S} > 4.5 kΩ: Pollner 2026 [8]",
    notes: `[0:40]
Message: Oscillation needs RS > 4.3 ± 0.2 kΩ; only 10 kΩ oscillates.
Graph: Our loop: blue HRS, orange LRS. Load lines from 4 V: dotted 2.17 kΩ, stable in the LRS (grey dot); pink dashed 22 kΩ, stable in the HRS (pink dot); green 10 kΩ, no stable point. Arrows: its cycle.
Numbers: E = 4 V is only 0.1 to 0.3 V above onset: enter 2.25 to 2.5 V. 4 V entered would probably latch.
Next: Couple them.`,
  },
  // ------------------------------------------------------------------ 21 (was 17)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Coupled oscillators settle into phases that encode the answer",
    fig: "oscillator_to_computer.png",
    takeaway: "Coupled VO₂ oscillators coloured maps (3–6 nodes) and solved Max-Cut (4–9 nodes) [5]",
    source: "Own drawing (sketches) · *C*_{c}: coupling capacitor · Max-Cut: split a graph in two, cutting the most edges · [5] Maher et al. 2024: Max-Cut with injection locking; device at 220 K",
    notes: `[0:40]
[pause] Message: Coupled oscillators compute: their phases settle into a pattern that encodes the answer.
Picture: Left to right: our switch; one oscillator; two joined by a capacitor Cc lock half a period apart. In a network, neighbours push phases apart: each phase is a colour (dial), so the phases colour the graph.
Result: Maher et al., up to 9 oscillators: coloured maps (3 to 6) and Max-Cut (4 to 9).
Next: Neurons and Ising machines.`,
  },
  // ------------------------------------------------------------------ 22 (was 29)
  {
    kind: "wide_figure", section: "Outlook",
    title: "From our switch to a neuron and to Ising machines",
    fig: "neuron_analogy.png",
    takeaway: "One VO₂ device and a capacitor: integrate, fire, reset · 3.85 nJ stored per spike at 1 nF",
    source: "Own drawing (waveforms are sketches, not measured) · Yi et al. [4] (brain: ≈ 5.6 fJ per synaptic event) · Maher et al. [5] · Mohseni et al., Nat. Rev. Phys. 4, 363 (2022)",
    notes: `[0:50]
Message: One switch and a capacitor make a spiking neuron; coupled oscillators make an Ising machine.
Picture: Top, neuron; bottom, our circuit: 1 I_in charges C; 2 at 2.79 V the VO₂ discharges C; 3 at 0.29 V it resets. 3.85 nJ per spike at 1 nF.
Meaning: How a network computes: the wiring is the problem; the settling is the computation; the phases are the answer.
Result: Max-Cut needs injection locking at 2× the frequency: each phase 0 or half a period. That is an Ising machine.
Caveat: Small demonstrations; frequency spread.
Next: Our sample programs.`,
  },
  // ------------------------------------------------------------------ 23 (new, E1)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Simulation: our oscillators could cut a graph, if they matched",
    fig: "exp_E1_maxcut_mismatch.png",
    takeaway: "Simulation, not measured: best cut in 799 of 800 runs; locking needs ≤ 5 % *V*_{set} mismatch",
    source: "Own simulation (ch. G3b), measured *V*_{set}, *V*_{reset}: phase model of Wang & Roychowdhury, LNCS 2019, 2nd‑harmonic injection; locking: circuit model, two R5C5 oscillators, *C* = 1 nF",
    notes: `[0:45]
Message: Simulated, eight of our oscillators solve a small Max-Cut, if devices match.
Labels: Left: amber = phase 0°, pink = 180°; solid = cut edge, grey dashed = uncut, green dashed = the cut. Right: dot locked, cross unlocked.
Numbers: cut 10 of 12 = best; 799 of 800 runs.
Result: Two oscillators lock up to 5 % mismatch, at Cc/C = 20 %. Orange = our 8 % fall, amber = 3 % s.d.
Caveat: Not measured. 8 % = drift of one device, treated like a mismatch.`,
  },
  // ------------------------------------------------------------------ 24 (new, E2)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Simulated: our switch spikes, rate‑codes and classifies",
    fig: "exp_E2_neuron_sim.png",
    figCaption: "**Simulation with our measured thresholds, not measured** · R5C5, *C* = 1 nF · left: current‑source input · right: 40 neurons, mean ± SD, 10 seeds",
    takeaway: "Suits event‑driven edge sensing, small classifiers · 3.85 nJ per spike (capacitor, 1 nF)",
    source: "Own simulation, study file ch. G3c: measured leak of R5C5, *V*_{set} = 2.79 V, *V*_{reset} = 0.29 V, *I*_{hold} = 0.67 mA, instant switching · 10 %: device spread in Yi et al. [4]",
    notes: `[0:45]
Message: Simulated, not measured, from our thresholds: switch plus 1 nF spikes.
Axes: Left, rate (kHz) against input (mA). Right, accuracy (%), two-moons task.
Labels: Green: model rate, grows with input. Blue band: silent below 92 µA. Orange: latched above 0.67 mA. Dot: 207 kHz max.
Graph: Grey: no neurons, 88 %. Green: 40 neurons, 97 to 98 %. Amber: 10 % spread. Bars: SD.
Meaning: Edge sensing, coincidence detection, small classifiers.
Caveat: 3.85 nJ per spike (capacitor). Our 3 % is mostly drift, assumed random.`,
  },
  // ------------------------------------------------------------------ 25 (new, E3)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Our oscillators and quantum annealers share one Ising energy",
    fig: "exp_E3_ising_bridge.png",
    takeaway: "Shared: the energy function and the method · not shared: the device physics",
    source: "Own drawing · Mohseni, Nat. Rev. Phys. 4, 363 · [5] · King, Nature 617, 61 · Laydevant, Nat. Commun. 15, 3671 · Grimm, Nature 584, 205 · Mouny, IEEE TED 70, 1989",
    notes: `[0:45]
Message: oscillator networks and quantum machines minimise one Ising energy; the physics differs.
Picture: left to right: shared energy, different physics, meeting points.
Labels: H = Ising energy; amber up = spin +1, phase 0; blue down = spin −1, phase π; J_ij = coupling. Stripes: amber classical, pink quantum.
Graph: blue cards: annealer trained as a neural network, 88.8 %; Kerr cat qubit (quantum parametron); quantum reservoir; memristors at 4.2 K.
Caveat: grey text: no accepted quantum speed-up; no entanglement in VO₂.
Next: what to measure next.`,
  },
  // ------------------------------------------------------------------ 26 (new, E4)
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
    source: "Predictions, not measured · lines: own model through our point (5 Nov 2026; 26 °C: fit intercept) · pink: Pósa 2023 [6] · 2p2: supervisor's data (Zs. Pollner) · limit: manual",
    notes: `[0:45]
Message: four measurements on this chip test our open points.
Axes: set power (mW) against stage temperature (°C); model lines.
Labels: black diamond = measured, 0.26 ± 0.02 mW. Orange = purely thermal, zero at T_IMT, 61 °C (dotted). Pink dashed = group's 2023 law, 14 K higher.
Graph: at 50 °C, orange dot 0.08 mW = purely thermal; pink 0.13 mW = more than heat.
Result: Task 5 at 2.0 V entered: about 55 kHz, watch for drift. Pulses to 10 V. Coupled oscillators.
Next: to sum up.`,
  },
  // >>> EXPANSION SLIDES GO HERE (before the summary) <<<
  // ------------------------------------------------------------------ 27 (was 18)
  {
    kind: "summary", section: "Summary",
    title: "Summary: a volatile VO₂ threshold switch that heats itself",
    items: [
      { fig: "thumb_loop.png", fallback: "iv_loop_r5c5.png", head: "A volatile threshold switch", text: "on at 2.79 ± 0.09 V, off at 0.29 ± 0.03 V (mean of four loops)" },
      { fig: "thumb_rt.png", fallback: "rt_r5c5.png", head: "Transition at 61 ± 1 °C", text: "the resistance falls about 10^{3}-fold; 58 ± 1 °C on cooling" },
      { fig: "thumb_thermometer.png", fallback: "thermometer_teff_power.png", head: "A thermal set would need a hot spot", text: "Joule heating 60 ± 6 K/mW; mean only 44 ± 1 °C at the set" },
      { fig: "thumb_recovery.png", fallback: "relax_2p2_recovery.png", head: "Device 2p2 (supervisor's data)", text: "set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs (readout 0.6 to 2 V)" },
    ],
    takeaway: "Not measured: an oscillator near 55 kHz (model); networks need matched devices (simulation)",
    source: "Own measurements: R5C5 (one of five devices, one thermal cycle), 5 and 12 Nov 2026 · dynamics: " + SUP_SHORT,
    notes: `[1:00]
Message: A VO₂ switch has what a firing neuron needs: a threshold and a reset of its own.
Set-up: R5C5, one of five devices, one thermal cycle.
Numbers: Loop: on at 2.79 ± 0.09 V, off at 0.29 ± 0.03 V. Transition 61 ± 1 °C, R falls about 1000-fold. Heat: 60 ± 6 K/mW; mean only 44 ± 1 °C at the set: a thermal set would need a hot spot.
Whose data: Device 2p2, Zsigmond Pollner's data, our evaluation: set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs at readout 0.6 to 2 V.
Meaning: Outlook, not measured: an oscillator near 55 kHz (model); a network needs matched devices (simulation).`,
  },
  // ------------------------------------------------------------------ 28 (was 19)
  {
    kind: "closing", section: "Summary",
    title: "Thank you",
    leftHead: "Acknowledgements",
    left: [
      { head: "Mariana Uribe Unigarro", text: "lab partner: we did all the measurements together" },
      { head: "Zsigmond Pollner, supervisor of the measurement", text: "guidance at the set-up, which he developed, and the data set of 22 October 2026 (device 2p2) used for the relaxation analysis" },
      { head: "András Halbritter, Tímea Török", text: "concept, laboratory description, sample preparation and testing (as named in the lab manual)" },
      { head: "Nanosensors Laboratory, HUN-REN Centre for Energy Research", text: "made the VO₂ memristor samples (Institute of Technical Physics and Materials Science)" },
    ],
    rightHead: "References",
    refSize: 16, refGap: 7, leftSize: 17, leftGap: 12,
    right: [
      "[1] Aguirre et al., Nat. Commun. 15, 1974 (2024)",
      "[2] Liu et al., Adv. Mater. 35, 2205047 (2023)",
      "[3] Huang et al., Nat. Rev. Electr. Eng. 1, 286 (2024)",
      "[4] Yi et al., Nat. Commun. 9, 4661 (2018)",
      "[5] Maher et al., Nat. Commun. 15, 3334 (2024)",
      "[6] Pósa et al., ACS Appl. Nano Mater. 6, 9137 (2023)",
      "[7] Schmid et al., ACS Nano 18, 21966 (2024)",
      "[8] Pollner et al., Adv. Electron. Mater. 12, e00433 (2026)",
      "*[1]–[5]: the references of the course; [6]–[8]: the group's papers on these devices and on VO₂ oscillators. All other sources are given on the slide where they are used.*",
    ],
    notes: `[0:25]
Message: Thanks to Mariana Uribe Unigarro, my lab partner.
Whose data: Zsigmond Pollner: guidance at his set-up, and the data of device 2p2.
Set-up: András Halbritter, Tímea Török; Nanosensors Laboratory: the samples.
Next: Thank you; questions welcome.`,
  },
];

// ====================================================================== backup slides (for the discussion)
const backup = [
  // ------------------------------------------------------------------ backup 29 (was 21)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: in the LRS a metallic filament widens with the current",
    fig: "lrs_filament.png",
    takeaway: "Reset at 0.201 ± 0.001 mW: close to the 0.24 ± 0.02 mW that hold a {hot:hot spot} at 58 °C",
    source: "Own analysis: all 378 LRS points of the four loops of R5C5 (5 Nov 2026) · filament imaged in larger devices: Kumar et al., Adv. Mater. 25, 6128 (2013)",
    notes: `[backup]
Answers the questions: why is the voltage constant in the low resistance state, what does that say about the switched volume, and what sets the reset?
Short answer: above 1.2 milliamperes the bias stays at 231 millivolts while the current grows: we read this as a metallic filament that widens with the current; such filaments were imaged in larger devices. It collapses at 0.20 milliwatts in three of four loops, close to what keeps a hot spot at the cooling transition.
The left panel shows the bias in the low resistance state against the current. Above 1.2 milliamperes the bias stays at 231 millivolts, with a differential resistance of minus 2.4 plus or minus 0.7 ohms, so practically zero. More current does not raise the voltage: the conductance grows in proportion to the current, which means that the metallic channel gets wider. A simple argument gives this: if the heat loss scales with the same width as the conductance, for example a thin-film filament that loses its heat into the substrate under it, the balance of heating and loss fixes the voltage and leaves the width free. Thermal imaging of much larger devices by Kumar and co-workers showed such a filament directly. Towards the reset the voltage rises to 0.30 volts, and then the filament collapses abruptly, at 0.67 milliamperes and 0.201 milliwatts in three of the four loops. The right panel compares this power with two estimates: keeping the whole heated zone at the cooling transition would need 0.54 milliwatts, keeping only the hot spot there needs 0.24 plus or minus 0.02. This number is not fitted to the reset: it is the rise to the cooling transition, divided by the heating per milliwatt that a thermal set needs at the set power. The measured value is within 20 percent of the hot-spot estimate and far from the other. A lead resistance of up to 60 ohms cannot be separated in our two-wire measurement. It would mean that up to 0.1 volts of the plateau is not on the device, so the device voltage would even fall slightly with the current.`,
  },
  // ------------------------------------------------------------------ backup 30 (was 22)
  {
    kind: "figure_text", section: "Backup",
    title: "Backup: pulse powers, and why R5C5 did not switch",
    fig: "pulse_power_ladder.png", figW: 6.2,
    fontSize: 16, gap: 6,
    points: [
      { head: "Device 2p2 (supervisor's data), 133 ns pulses", text: "≈ 8 V, 2.3–2.9 mW: no switch; ≈ 10 V, 3.8–4.7 mW: set after 37 ± 5 ns on the flat top (78 ± 3 ns from 10 % of the edge)" },
      { head: "R5C5 at ≈ 9 V, 1.5–1.6 mW (one shot)", text: "no switch, but *R* was 12–20 % lower during the pulse than in longer low-voltage readings (the report says no change)" },
      { head: "DC against a pulse", text: "per milliwatt, DC lowers *R* about 20 times more: the heat path that sets R5C5 in DC is slow (above 5–12 µs, inferred)" },
      { head: "What we know of device 2p2", text: "the file headers (chip 4, device 2p2, 22 Oct 2026) and a pulsed HRS of about 33 kΩ; no DC loop: scaling from 2p2 to R5C5 is an extrapolation" },
    ],
    takeaway: "Scaled from 2p2, R5C5 would have needed 10–16 V; we had 9 V and the generator ends at 10 V",
    source: "Own re-analysis of own data (R5C5, 12 Nov 2026) and of the supervisor's data set (device 2p2, 22 Oct 2026); the 12–20 %, the factor 20 and the 10–16 V are estimates of this re-analysis",
    notes: `[backup]
Answers the questions: why did 9 volts for 333 nanoseconds not switch a device that sets at 2.8 volts in DC, are you sure that 9 volts reached the device, and what do you know about device 2p2?
Short answer: our pulse put 1.5 to 1.6 milliwatts into R5C5. The only pulsed threshold we have on this chip, that of device 2p2, lies higher: no set below about 3 milliwatts. In DC the surroundings warm up as well, and that takes microseconds. The 9 volts follow from the generator's 50 ohm load setting; in that shot they were not measured.
The bars compare the powers. In DC, device R5C5 sets at 0.26 milliwatts, with 150 milliseconds per point. Our single pulse delivered 1.5 to 1.6 milliwatts for 333 nanoseconds and did not switch it. On the same chip, device 2p2 did not switch with about 8 volts, 2.3 to 2.9 milliwatts, and switched with about 10 volts, 3.8 to 4.7 milliwatts, after 37 plus or minus 5 nanoseconds on the flat top; the plus or minus is the spread of 15 shots. Counted as the group does, from ten percent of the rising edge, the incubation time is 78 plus or minus 3 nanoseconds. The powers are ranges because they depend on the evaluation: the high ends use the plain resistance on the pulse top, the low ends have a transient removed that follows every edge. That transient is a parasitic current of the chip, about one picofarad reached through tens of kilo-ohms; it biases every reading within about 150 nanoseconds of an edge, and this is why the spikes after the edges are not used for the resistance. The reference resistor, measured through the same needles, does not show it. So our pulse was below the power at which the other device also fails; this is a comparison across two devices. What I know about device 2p2 is the file header, chip 4, device 2p2, 22 October 2026, and its pulsed resistance of about 33 kilo-ohms. I have no DC loop of it, so every scaling from 2p2 to R5C5 is an extrapolation.
Here I have to correct our report. It says that the resistance of R5C5 did not change during the pulse. The comparison value there was the short pre-pulse, which sits on the transient after an edge. Against longer low-voltage readings of the same hour, 62 kilo-ohms, the resistance during the pulse was 54.5, a fall of 12 plus or minus 3 percent; an independent check of the raw data finds 12 to 20 percent. So the device did respond, like device 2p2, and stayed below threshold.
Why is DC so much easier? In DC every step lasts 150 milliseconds and the surroundings warm up as well: per milliwatt the resistance falls about 20 times more than within 333 nanoseconds. That slow heat path has a time constant above about 5 to 12 microseconds; two independent estimates give these bounds. This is an inference: the thermal time of R5C5 was not measured. Scaled from device 2p2, R5C5 would have needed 10 to 16 volts; this is an estimate. We had 9, and the generator's maximum, 5 volts entered into 50 ohms, gives about 10 volts on a high-resistance device.
Why 9 volts: the program sets the generator to a 50 ohm load, so the entered 4.5 volts is the voltage into a matched load. A device far above 100 ohms is almost an open end and sees twice that, times R over R plus 100 ohms. The reference channel clipped in this shot, so the 9 volts were not measured there: the measured channels alone bound the voltage to 5.1 to 10.1 volts. On unclipped shots the reference reads the entered value: 2.0 volts entered gave 2.01 volts on 50 ohms.
Energy: device 2p2 had absorbed about 220 picojoules when it set, against about 5 femtojoules in the group's picosecond experiment, because we heat a much larger volume; the 8 volt pulse delivered about 300 picojoules and did not switch, so the power decides, not the energy. We also pulsed a sixth device, R2C5, which had not been heated in the temperature run: 2.0 volts entered, about 4 volts on the device, for 667 nanoseconds. It did not switch either.`,
  },
  // ------------------------------------------------------------------ backup 31 (was 23)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: why the recovery slows down at a higher readout",
    fig: "relax_2p2_recovery_wide.png",
    takeaway: "As *R* rises the readout power *V*²/*R* falls, so the cooling speeds up: a slow start and a fast end",
    source: "Data: our supervisor, device 2p2, 22 Oct 2026; evaluation: own · levels: entered; about 2× on the device (2.0 V ≈ 4 V) · *R*(*t*): 50 ns average · same trend: Pollner 2026 [8] (arXiv)",
    notes: `[backup]
Answers the questions: why is the relaxation not exponential, why is it slower at a higher readout voltage, and what voltage is really on the device during the readout?
Short answer: the readout keeps heating the conducting region. As it shrinks, the resistance rises, the readout power falls and the cooling speeds up: a slow start and a fast end. So t fifty is not a property of the device alone; even the 0.12 microseconds at low readout is an upper bound.
The left panel shows the resistance after the pulse for six readout levels, the right panel the two recovery times, t fifty and t ninety, against the readout level. The levels are entered amplitudes; a device with a resistance far above 100 ohms sees about twice that. At 2.0 volts entered there are about 4 volts on a device of 7 to 10 kilo-ohms right after the pulse: about 2 milliwatts, the order of the 2.3 to 2.9 milliwatt pulse that did not set this device. At that level the readout is a second, weaker programming pulse, and the 1.05 microseconds measure heating against cooling, not a relaxation time. So our reading is that the readout keeps heating the filament. Even up to 0.95 volts entered it puts 0.2 to 0.5 milliwatts into the device, so I read the 0.12 microseconds as an upper bound; the group's value with a short weak probe is below 600 picoseconds. As the filament shrinks, the resistance rises and the power falls, and the cooling accelerates: slow at the start, fast at the end, which is why I give two recovery times and not one time constant. At 0.95 volts the recovery takes 0.12 microseconds, close to our resolution of 50 nanoseconds. In our re-analysis we tried a law: if the recovery rate, one over t fifty, is extrapolated linearly in the readout power, it reaches zero near 2.1 volts entered, 4.2 volts on the device. That law is an assumption, not a result: only the two highest levels carry the curvature, each from one shot, and a law without a holding level fits almost as well. The data do not show a level above which the device would stay on. The group reports the same trend for its oscillator devices: the reset time grows steeply with the voltage that stays on the device. The clean way to measure the relaxation is a pump-probe experiment with a short weak probe pulse, as in the 2024 paper. Each readout level above 0.95 volts was measured once, so these points carry no error bar.`,
  },
  // ------------------------------------------------------------------ backup 32 (was 25)
  {
    kind: "table", section: "Backup",
    title: "Backup: error budget of the pulsed resistance",
    fig: "pulse_probe_test.png", figW: 4.6, fontSize: 14,
    colW: [0.4, 0.13, 0.14, 0.14, 0.19],
    rows: [
      ["4.7 kΩ reference resistor", "Step (mV)", "Noise (mV)", "*V*_{trans} (mV)", "*R* (kΩ)"],
      ["Pulsed, scope range 4 V", "1.25", "1.9", "5.33", "4.5 ± 1.1"],
      ["Pulsed, scope range 80 mV", "0.025", "0.09", "4.78", "5.04 ± 0.09"],
      ["DC, slope of *I*(*V*_{bias})", "–", "–", "–", "5.17 ± 0.01"],
      ["Multimeter through the needles", "–", "–", "–", "5.20 ± 0.05"],
    ],
    note: "σ_{R} = (*R* + 2*Z*_{0}) · √[(σ_{trans} / *V*_{trans})² + (σ_{in} / *V*_{in})² + (σ_{η} / η)²]; σ_{trans}, σ_{in}: one digitisation step each; σ_{η}: of the throughput η = 0.98 ± 0.01 (figure; 0.96 for the supervisor's 2p2 data, as in our report). The formula gives ±1.1 kΩ (4 V range) and ±0.06 kΩ (80 mV range); the ±0.09 kΩ adds the gain of scope channel 1 on two vertical ranges (1.5 % each, data sheet) and the 50 Ω terminators. The ±40 % of slide 15 is the scatter of single points. In the HRS only 0.2 % of the pulse is transmitted: 0.4–0.8 mV, comparable to the zero offset.",
    noteY: 4.2,
    takeaway: "Pulsed and DC agree (1.4σ); the resistor reads 7 % (pulsed) to 10 % (DC) above nominal: open",
    source: "Own measurements, 5 and 12 Nov 2026; statistics over 180 points on the readout level · figure: both needles on one pad of the resistor",
    notes: `[backup]
Answers the questions: why does the 4.7 kilo-ohm resistor read 5.17, why do the pulsed and the DC value differ by 2.5 percent, and how exact is the pulsed method in the high resistance state?
Short answer: pulsed and DC differ by 2.5 percent; with the oscilloscope's gain on two ranges in the budget, that is 1.4 standard deviations. Why the resistor reads 7 to 10 percent above its nominal value we did not find; a four-wire reading with a calibrated meter would settle it. The check is static and at 5 kilo-ohms: at 50 kilo-ohms the method is good to about 10 percent.
The table lists the four measurements of the reference resistor. With the 4 volt range the transmitted signal was only four digitisation steps high; with the 80 millivolt range the step is fifty times smaller. The plus or minus 1.1 kilo-ohms of the first row is the error estimate from one digitisation step; the 40 percent on the methods slide is the scatter of the single points. The figure on the right is the throughput test with both needles on one pad: the transmitted pulse is a copy of the reference, 7 nanoseconds later, and the ratio is 0.98 plus or minus 0.01. For the supervisor's data set we used 0.96, as in our report. The pulsed value is 2.5 percent below the DC value. Our report gave it plus or minus 0.06 kilo-ohms, from the formula under the table, which made the gap look like two standard deviations. That estimate left out a term that the report itself names: the throughput was measured with channel one on another vertical range than the resistor, and the data sheet of the oscilloscope gives each range a gain accuracy of 1.5 percent. With this term, and the tolerance of the terminators, the pulsed value is 5.04 plus or minus 0.09 kilo-ohms, and the gap to DC is 1.4 standard deviations: explained by the budget. The DC value itself is good to about 0.03 kilo-ohms if the two inputs of the acquisition card differ in gain by their specified bound. The zero level matters too: without the zero correction we would get 5.19 kilo-ohms, and its agreement with DC would be a coincidence. Why does the resistor read above its nominal 4.7 kilo-ohms? The pulsed value is 7 percent above, the DC value and the multimeter 10 and 11 percent. But these two are not independent: the series resistor of the DC circuit and the needle reading come from the same handheld meter. A common scale error of that meter of about 3 percent would reconcile all three values; this is a hypothesis. Contacts do not explain it: with both needles on one pad the throughput allows at most about 2 ohms in series. So the resistor itself seems to be about 7 percent high; a four-wire reading with a calibrated meter would settle it. For a device of 51 kilo-ohms only two thousandths of the pulse are transmitted, 0.4 to 0.8 millivolts for the after-pulse and the pre-pulse, so the zero correction is essential there and the error is about ten percent.`,
  },
  // ------------------------------------------------------------------ backup 33 (was 26)
  {
    kind: "figure_text", section: "Backup",
    title: "Backup: the set voltage fell and the resistance rose with use",
    fig: "vset_vreset_loops.png", figW: 6.4,
    fontSize: 16, gap: 6,
    points: [
      { head: "Set voltage: 2.90 → 2.67 V over four loops", text: "monotonic, but *p* = 0.08 (rank test, four values); stage warming explains at most a third of the fall" },
      { head: "After one thermal cycle", text: "resistance at room temperature 54.3 ± 0.3 → 71.5 ± 0.5 kΩ (+32 %)" },
      { head: "In the pulsed session, 70–80 min later", text: "62 kΩ in long readouts before the pulse (51 kΩ in the short pre-pulse, on an edge spike), 67 ± 1 kΩ after: about half of the +32 % still there (likely, not proven)" },
      { head: "Noise before the set: not measured", text: "a DC point is a mean of 20 samples; *V*_{set} scatters by 0.9 % around its trend (the group's devices: ≈ 1 %)" },
    ],
    takeaway: "The film path changes with use (cause not identified): it needs more loops and a second cycle",
    source: "Own measurements, device R5C5, 5 and 12 Nov 2026 · cycle-to-cycle spread of Pt/Ti devices: Schmid et al., ACS Appl. Mater. Interfaces 18, 64202 (2026)",
    notes: `[backup]
Answers the questions: why did the set voltage fall from 2.90 to 2.67 volts, why did the device read 72 kilo-ohms after the thermal cycle and 67 after the pulse, is that ageing or damage, and did you see noise before the set?
Short answer: the set voltage fell by 8 percent over four loops. Four values cannot prove a drift, but the fall is about ten times the cycle-to-cycle spread that the group reports, so the device or its temperature changed. After the thermal cycle the resistance was a third higher, and the device still switched in the same way. The cause is not identified.
The upper panel shows the set voltage of the four loops with the mean and the standard deviation as a band; the lower panel shows the reset voltage. The set voltage falls from loop to loop. It looks like a drift, but four values cannot prove it: by chance, four values fall in order once in twelve tries. A slightly warmer stage explains only a part: our thermometer analysis gives a net warming of 0.4 kelvin over the four loops, which accounts for about a tenth of the fall, and at most a third if only the two warming steps are counted; the first step of 0.1 volts has no thermal counterpart. After one thermal cycle to 64 degrees the resistance at room temperature was 32 percent higher. In the pulsed session, 70 to 80 minutes later, we read about 62 kilo-ohms before the pulse, in longer low-voltage readouts, and 67 after it. The 51 kilo-ohms of our report is the short pre-pulse, which sits on the spike after an edge. So about half of the rise was probably still there; these readings rest on signals of 0.4 to 0.8 millivolts, where the zero level matters, so this is likely, not proven. The device still switched in DC in the same way, so I would not call it damage. The rise scaled with the film resistance, which points to the film path rather than to an added contact resistance; the cause is not identified. A rise of the resistance after the first thermal cycles has been reported for vanadium dioxide films, and the group has shown that the noise of such devices grows before the threshold, which limits how sharp a set voltage can be. For an array, the lesson is to cycle the devices first and to select them by resistance. Did we see the current noise rise before the set? No, and we could not have: every DC point is a mean of 20 samples, and the resolution of the acquisition card is far too coarse. Our only handle is the scatter of the set voltage around its trend, about 0.9 percent, which is the size of the cycle-to-cycle spread of about 1 percent that the group reports for its platinum on titanium devices. The 8 percent fall is about ten times that, so it is a change of the device or its temperature, and not noise. The measurement would be: step the voltage, record the raw current on each plateau, over tens of loops.`,
  },
  // ------------------------------------------------------------------ backup 34 (was 30)
  {
    kind: "table", section: "Backup",
    title: "Backup: what each ± means, and what it leaves out",
    fontSize: 14, rowH: 0.56,
    colW: [0.22, 0.17, 0.28, 0.33],
    rows: [
      ["Quantity", "On the slides", "The ± is", "Not in it"],
      ["*V*_{set} of R5C5", "2.79 ± 0.09 V", "the standard deviation of four loops", "mostly a fall: 2.90 → 2.67 V (*p* = 0.08)"],
      ["*T*_{IMT}, heating / cooling", "61 ± 1 / 58 ± 1 °C", "the reproducibility of the evaluation (one run)", "absolute scale: about ± 2 K more (thermometer chain)"],
      ["*T*_{eff} at the set", "44 ± 1 °C", "the scatter of four loops", "calibration: 38–44 °C, so 16–23 K below *T*_{IMT}"],
      ["*R*_{th}, mean heating", "60 ± 6 K/mW", "loops 2.5, fit range 3.9, slope of *R*(*T*) 5 %", "one *R*(*T*) run, a week after the loops"],
      ["Pulsed *R* of the resistor", "5.04 ± 0.09 kΩ", "systematic: scope gain, η, terminators", "at 50 kΩ (HRS) the error is about 10 %"],
      ["Delay before the set (2p2)", "37 ± 5 ns", "the spread of 15 shots, from the start of the flat top", "78 ± 3 ns from 10 % of the edge; set time only bounded (≤ 30 ns)"],
    ],
    takeaway: "Our ± are mostly scatter: the systematic terms beside them are larger, and are named here",
    source: "Own data and analysis: R5C5, 5 and 12 Nov 2026; device 2p2: supervisor's data (Zs. Pollner), 22 Oct 2026 · pulse powers are given as ranges, without a ± (backup 30)",
    notes: `[backup]
Answers the questions: what does each plus or minus on your slides mean, what is the real uncertainty of the 44 degrees at the set, does the set need a hot spot at all, and what would you measure next?
Short answer: almost all of my plus or minus values are the scatter between repeated readings. The systematic terms are larger, and the table names them: the trend in the set voltage, the thermometer chain, the calibration of the device as its own thermometer, and the choice of evaluation for the pulses.
Row by row. The set voltage: 0.09 volts is the standard deviation of four loops, but the four values fall in order, so it is mostly a trend, and with four values the standard deviation is itself uncertain by about 40 percent. The transition temperature: plus or minus 1 is the reproducibility of the evaluation in one run; the thermometer chain, a platinum sensor beside the chip read by the multimeter of the acquisition card, adds about 2 kelvin on the absolute scale. The 44 degrees at the set: plus or minus 1 is the scatter of the four loops. The calibration is a second, larger term: the curve of 12 November reads loops of 5 November, the device changed in between, and the other calibrations we tried all read lower, down to 38 degrees. So I would write 44 degrees, plus or minus 1 statistical, minus 6 systematic. The mean then stays 16 to 23 kelvin below the transition in every reading, and the hot spot is a conditional statement: if the set is thermal, the hottest point needs about 1.9 times the mean rise. A field-assisted trigger would not need it. How hot and how large such a spot would be, our data cannot say: that needs a spatial model or an image, and one device at one stage temperature fixes neither. The thermal resistance does not move with a constant offset, because the fit leaves the intercept free; its plus or minus 6 holds 2.5 from the loops, 3.9 from the fit range and 5 percent for the slope of the R(T) curve. The pulsed resistance: 0.09 kilo-ohms is a systematic budget, dominated by the gain of the oscilloscope on two ranges; it was checked at 5 kilo-ohms, and at 50 kilo-ohms the error is about 10 percent. The delay of device 2p2: plus or minus 5 nanoseconds is the spread of 15 shots, counted from the start of the flat top; from 10 percent of the edge, the group's definition, it is 78 plus or minus 3. The pulse powers carry no plus or minus at all: they are ranges over the evaluations.
What would remove most of this, and what I would measure next: first, the R(T) curve and the loops in one session on one needle landing, with the loops at three or four stage temperatures; that also gives the set power against the temperature, the test of the mechanism. Second, fifty loops at one step size, to separate a drift from scatter. Third, a check of the platinum sensor against a calibrated thermometer. Fourth, in the pulsed set-up, a reference channel that does not clip, a longer pre-pulse and an amplitude series up to the limit of the generator. And Task 5.`,
  },
];

module.exports = {
  meta: {
    title: "Neuromorphic electronics: VO2 nanogap memristors",
    author: "Phi Nguyen Ba",
    subject: "Nanotechnology and Quantum Applications special laboratory 1, BME, 26 November 2026",
  },
  sections: ["Motivation", "Background", "Task 1", "Task 2", "Task 3", "Task 4", "Task 5", "Outlook", "Summary"],
  slides: main.concat(backup),
};
