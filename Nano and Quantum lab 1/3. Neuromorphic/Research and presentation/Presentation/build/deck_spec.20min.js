// deck_spec.js : content of the talk "Neuromorphic electronics: VO2 nanogap memristors" (storyline version 2, review round 2 and the finishing pass)
// One object per slide; the look lives in build_deck.js; the format is described in DECK_API.md.
// Every outside number on a slide is listed in NUMBERS.md; what the critics asked and what was done: QA_LOG.md.
//
// Speaker notes (26 Nov 2026): labelled points, not a script. Line 1 "[m:ss]" = time budget of the slide; then one
// "Label: text" per line (Message, Set-up, Picture, Axes, Labels, Graph, Numbers, Result, Meaning, Caveat, Whose data,
// Next; 3 to 7 lines). 120 words per minute, labels counted: a note holds at most two words per second of its budget.
// "[pause] " starts the first point of a slide that opens a new part. Order (final edit, 26 Nov evening): 22 main
// slides, budgets 20:00 (Outlook 17 to 20: coupled oscillators, Max-Cut simulation, neuron simulation, four next
// measurements), summary 21, closing 22, backup 25 to 34. The six slides moved to backup (29 to 34) can be restored by
// setting their section and title back (deck_spec.before_final.js). Comments "(28-slide deck of 26 Nov: N)" give the
// slide number in the 28-slide version.
// Backup notes: "[backup]", the question(s) the slide answers, a "Short answer:" to say first, then the material.
// Markup reminder: a colour span {hot:...} must not contain a subscript or superscript ("}" ends the span).
// Non-breaking spaces (U+00A0) are typed directly between a number and its unit in titles, heads and takeaways.

const OWN = "Own measurement";
const SUP = "supervisor's data (Zs. Pollner), device 2p2, same chip and set-up, 22 Oct 2026; own evaluation";
const SUP_SHORT = "supervisor's data (Zs. Pollner), device 2p2, 22 Oct 2026; own evaluation";

const main = [
  // ------------------------------------------------------------------ 1 (28-slide deck of 26 Nov: 1)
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
  // ------------------------------------------------------------------ 2 (28-slide deck of 26 Nov: 2)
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
    notes: `[0:55]
Message: A computer moves data between memory and processor; that can cost more energy than the computing itself.
Picture: Left: processor computes, memory stores, a narrow bus between them. Orange squares on the bus = data shuttled back and forth.
Labels: Right: blue circles = neurons, they sum and fire. Orange lines = synapses, they store a weight.
Numbers: Top card: data centres 2024, 415 TWh, 1.5 % of the world's electricity. Middle: one DRAM access costs about 200 × one multiply-add. Bottom: brain, about 20 W, 86 billion neurons.
Meaning: Neuromorphic electronics: compute where you store.
Next: Which devices does that need?`,
  },
  // ------------------------------------------------------------------ 3 (28-slide deck of 26 Nov: 3)
  {
    kind: "wide_figure", section: "Motivation",
    title: "A neural network needs two devices: one stores, one fires",
    fig: "synapse_vs_neuron_iv.png",
    takeaway: "Our VO₂ device is the second kind, {hot:volatile}: it has a set voltage *V*_{set} and a reset voltage *V*_{reset}",
    source: "Sketches, not data: own drawing after the lab manual · Aguirre 2024 [1], Liu 2023 [2], Huang 2024 [3]: course references, listed on the last slide",
    notes: `[0:50]
Message: A hardware neural network needs 2 kinds of device: one stores, one fires.
Axes: Sketches, not data: current I against voltage V.
Labels: Blue = HRS, high resistance. Orange = LRS, low resistance. Dotted arrows = set and reset. Grey = states in between.
Graph: Left, non-volatile: set at +V, reset at −V; at V = 0 both states stable: a synapse, stores a weight. Right, volatile: set at V_set, falls back by itself at V_reset; only the HRS is stable. Faint loop = opposite polarity.
Result: Threshold and reset, like a neuron: our VO2 device.
Next: The plan.`,
  },
  // ------------------------------------------------------------------ 4 (28-slide deck of 26 Nov: 4)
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
      { head: "Outlook and summary", text: "Coupled oscillators, two simulations, next measurements" },
    ],
    fig: "three_families.png", figX: 6.95,
    source: "Own drawing: three families of neuromorphic hardware; a volatile VO₂ switch serves the two marked ones · CMOS: standard silicon transistor technology",
    notes: `[0:25]
Message: After the material, the talk follows the 5 tasks of the lab.
Picture: Right: 3 families of neuromorphic hardware. Orange "this lab" tags = the 2 that a volatile switch serves: spiking neurons and oscillator computing. Left, grey: crossbars = the synapses.
Next: First the material.`,
  },
  // ------------------------------------------------------------------ 5 (28-slide deck of 26 Nov: 5)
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
    notes: `[0:50]
[pause] Message: VO2 turns from an insulator into a metal above about 67 °C.
Picture: Top left, insulator: V atoms in tilted pairs, electrons localised; a gap of about 0.6 eV. Top right, metal: evenly spaced V chain, electrons delocalised.
Axes: Bottom sketch: resistance, log scale, against temperature.
Labels: Orange = heating, blue = cooling. Double arrow = several orders of magnitude.
Graph: At the transition R jumps; heating and cooling differ: hysteresis. First order: lattice and electrons change together.
Numbers: Bulk 340 K, about 67 °C. Thin films: a jump of about 1000 times.
Next: Trigger it with a current.`,
  },
  // ------------------------------------------------------------------ 6 (28-slide deck of 26 Nov: 6)
  {
    kind: "figure_text", section: "Background", side: "left",
    title: "In a 30 nm gap the current can heat the VO₂ to its transition",
    fig: "device_nanogap.png", figW: 6.8,
    fontSize: 20, gap: 18,
    points: [
      { head: "Two electrodes, gap ≈ 30 nm", text: "Pt on Ti, on a VO₂ film 50 nm thick" },
      { head: "The current heats the gap", text: "mainly self-heating (lab manual); in the group's published devices the electric field also lowers the resistance" },
      { head: "{hot:Volatile}", text: "the orange volume is metallic only while the current heats it" },
    ],
    takeaway: "{cold:High resistance state (HRS)} at low voltage · {hot:low resistance state (LRS)} while the gap is hot",
    source: "Own drawing (schematic); layer stack as in the lab manual, Fig. I.3.1b († not shown there) · mechanism: lab manual, p. 4; Pósa et al., ACS Appl. Nano Mater. 6, 9137 (2023)",
    notes: `[0:50]
Message: In a 30 nm gap the current can heat a small VO2 volume until it turns metallic.
Picture: Left, top view: 2 Pt electrodes across the gap. Right, cross-section: Pt 60 nm on Ti 5 nm, VO2 50 nm, SiO2, substrate (dagger: not in the manual).
Labels: Gold = Pt. Blue = insulating VO2. Orange = heated active volume, metallic.
Result: Low voltage: HRS. More voltage: the volume heats, a metallic path forms: LRS. Less power: it cools back: volatile.
Caveat: Manual: mainly self-heating. In the group's devices the field contributes too.
Next: How we measured: Task 1.`,
  },
  // ------------------------------------------------------------------ 7 (28-slide deck of 26 Nov: 7)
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
    notes: `[1:00]
[pause] Message: Task 1: device in series with a known resistor; 2 voltage readings give bias and current.
Set-up: NI myDAQ. AO0 steps the drive, AI0 reads it, AI1 reads the voltage on R_S = 2.170 ± 0.005 kΩ. At most 2 mA, 16 bit, one point per 150 ms.
Picture: Chip photo: 5 × 5 array (dashed box); 2 needle probes on R5C5, row 5, column 5 (orange).
Labels: Right box: V_bias = V_AI0 − V_AI1; I = V_AI1 / R_S.
Numbers: SMD test resistor, marking 4701 = 4.70 kΩ: 5.17 ± 0.01 kΩ. Multimeter through the needles: 5.20 ± 0.05 kΩ. 10 % above nominal: cause open.
Result: Agree within 0.03 kΩ: accurate, but slow.
Next: Now the devices.`,
  },
  // ------------------------------------------------------------------ 8 (28-slide deck of 26 Nov: 8)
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
    source: OWN + ", device R5C5, 5 Nov 2026 · plot: loop 1 of 4 · cards: mean ± s.d. of four loops (*V*_{set} fell from 2.90 to 2.67 V: backup 29) · drive steps 0.05 and 0.02 V",
    notes: `[1:05]
[pause] Message: Task 2: R5C5 switches on at about 2.8 V and off at about 0.3 V.
Axes: Current I in mA against the bias V_bias in V. Loop 1 of 4.
Labels: Blue = HRS, orange = LRS. Orange dot = set, 2.90 V in this loop; blue dot = reset. Dashed = load lines of R_S. Arrows = sweep.
Graph: At the orange dot the bias collapses; the current jumps along the load line. LRS: 0.23 to 0.30 V while I changes 2.5 times. Down: holds to the blue dot.
Numbers: Cards, mean ± s.d. of 4 loops: V_set 2.79 ± 0.09 V, V_reset 0.29 ± 0.03 V. V_set fell 2.90 to 2.67 V.
Result: Back to HRS without reversing V: volatile.
Next: Not every device did this.`,
  },
  // ------------------------------------------------------------------ 9 (28-slide deck of 26 Nov: 9)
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
Message: Of 5 devices, only R5C5, the lowest resistance, switched below 4 V.
Axes: Up-sweeps: current, log scale, against V_bias.
Labels: Blue = R5C5, 52.3 ± 0.4 kΩ. Orange dot = its set, 2.9 V; dashed line = jump to the LRS (top-left dot). Grey = 4 others, 83 to 91 kΩ: no switching.
Numbers: R5C5 at the set: 0.26 ± 0.02 mW. Others: at most 0.20 mW.
Meaning: A first hint: heat matters.
Next: Task 3, the temperature.`,
  },
  // ------------------------------------------------------------------ 10 (28-slide deck of 26 Nov: 10)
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
    notes: `[1:20]
[pause] Message: Task 3: on heating, R of R5C5 falls about a thousandfold at 61 °C.
Set-up: Peltier stage heats the chip; PT-1000 sensor beside it. One run, about 5 K/min.
Axes: Resistance, log scale, against stage temperature in °C.
Labels: Orange circles = heating, blue squares = cooling. Black diamond = DC check before; open diamond = after. Dotted = 1 kΩ, our definition; dots = crossings. Black arrow = 54 kΩ to 60 Ω. Green dashed = bulk, 340 K, about 67 °C.
Graph: From the black diamond along orange: slow fall, like a semiconductor; then within about 4 K down to 60 Ω: a metal. Back along blue.
Numbers: 61 ± 1 °C heating, 58 ± 1 °C cooling, hysteresis 2.7 ± 0.4 K. ± 1 = reproducibility; absolute scale about 2 K more. About 5 K below the group's device.
Next: Now R tells us the temperature.`,
  },
  // ------------------------------------------------------------------ 11 (28-slide deck of 26 Nov: 12)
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
    notes: `[1:25]
Message: The device is its own thermometer; a thermal set would need a hot spot.
Axes: Effective temperature T_eff in °C (loop resistances of 5 Nov read with the R(T) curve of 12 Nov) against power P = V_bias · I in µW.
Labels: Blue circles = 4 loops. Green line = mean heating. Grey band = set. Black dot = 44 ± 1 °C at the set. Orange dotted = T_IMT, 61 °C; arrow = 16 to 23 K below. Orange dashed = 1.9 × the mean rise: 35 K, not 18 K; inferred.
Graph: A straight line: the bending of I(V) is mostly Joule heating. R gives a weighted mean; a thermal switch is decided at the hottest point.
Numbers: R_th 60 ± 6 K/mW. Other calibrations: 38 to 44 °C. Reset 0.201 ± 0.001 mW; a hot spot at 58 °C needs 0.24 ± 0.02 mW: within 20 %.
Caveat: Hot spot inferred, not imaged; a field contribution not excluded.
Next: Task 4: pulses.`,
  },
  // ------------------------------------------------------------------ 12 (28-slide deck of 26 Nov: 14)
  {
    kind: "wide_figure", section: "Task 4",
    title: "Task 4 · Pulsed set-up: the transmitted pulse gives *R*(*t*)",
    fig: "circuit_pulsed.png",
    takeaway: "A resistor in a 50 Ω line lets a part of the pulse through: the larger *R*, the smaller the part",
    source: "Own drawing after the lab manual (Fig. III.4.1a, Eqs. III.4.1–2) · *V*_{in}: reference pulse · *V*_{trans}: transmitted pulse · *R*(*t*): raw samples on slide 14, 50 ns average on slide 15",
    notes: `[0:55]
[pause] Message: Task 4: a pulse through the device; the transmitted part gives R(t).
Set-up: The generator sends the same pulse into 2 lines of 50 Ω. Lower, CH2: straight to the scope, reference V_in (green). Upper, CH1: through needles and device, V_trans.
Picture: Formula at the bottom: V_in / V_trans gives R(t). Z0 = 50 Ω; η = 0.98 ± 0.01, throughput of the probes.
Labels: Generator time step 33 ns; scope 1 point = 10 ns. Shields joined by a wire; 50 Ω at the scope.
Result: Larger R, smaller transmitted part. Nothing faster than 10 ns is resolved.
Next: Can we trust it?`,
  },
  // ------------------------------------------------------------------ 13 (28-slide deck of 26 Nov: 15)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · On a resistor, pulsed and DC agree to 2.5 %",
    figs: [
      { file: "pulse_sequence.png", head: "Three pulses per shot: read, switch, read again", caption: "Defined here for the result slides: delay, set time and *t*_{50}, the time to recover half-way in log *R*" },
      { file: "pulse_smd_resistance.png", head: "Check on a reference resistor (nominal 4.7 kΩ)", caption: "Pulsed 5.04 ± 0.09 kΩ, DC 5.17 ± 0.01 kΩ: 2.5 % apart, within the uncertainty; +7 % and +10 % above the nominal value (open). A static check at 5 kΩ: in the HRS (50 kΩ) the pulsed error is about 10 %." },
    ],
    source: "Left: own drawing after the lab manual (Fig. III.4.1b–d) · right: own measurements on the SMD (surface-mount) reference resistor, 5 and 12 Nov 2026",
    notes: `[0:55]
Message: 3 pulses per shot; on a resistor, pulsed and DC agree to 2.5 %.
Picture: Top: read 0.4 V, programme 4.5 V for 333 ns, read 0.25 V; the device sees about twice. Bottom sketch: blue = HRS, orange = LRS; delay, set time; t50 = half-way back in log R (open circle).
Axes: Right: R in kΩ against time in µs.
Labels: Grey circles: scope range 4 V, ±40 % scatter. Black squares: 80 mV range, ±2 %. Green line: DC value.
Numbers: Pulsed 5.04 ± 0.09 kΩ, DC 5.17 ± 0.01 kΩ: within the uncertainty. HRS, 50 kΩ: about 10 %.
Next: Now pulses on the devices.`,
  },
  // ------------------------------------------------------------------ 14 (28-slide deck of 26 Nov: 16)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · Short pulses need far more power than the DC set",
    figs: [
      { file: "pulse_r5c5_no_switch.png", head: "Our device R5C5: 1.5–1.6 mW for 333 ns (one shot)", caption: "No switch. During the pulse *R* ≈ 51 to 55 kΩ (green: a constant 51 kΩ): 12 to 20 % below the 62 kΩ of longer low-voltage readings (backup 26)." },
      { file: "relax_2p2_set.png", head: "Device 2p2 (supervisor's data): 133 ns pulses", caption: "5 V entered, 3.8–4.7 mW: here *R* halves within one 10 ns sample after 30 ns on the flat top (15 shots: delay 37 ± 5 ns, s.d.; halving in 1–3 samples). 4 V, 2.3–2.9 mW: no switch." },
    ],
    source: "Left: own data, 12 Nov 2026 · right: " + SUP + " · powers *V*²/*R*: ranges over our evaluations",
    notes: `[1:20]
Message: Short pulses need far more power than DC: R5C5 no set at 1.6 mW; device 2p2 set at 4 to 5 mW.
Axes: Left: V_trans in mV against time in µs, one shot on R5C5. Right: R of 2p2 in kΩ against time on the plateau in ns.
Labels: Left: black = measured; green dashed = constant 51 kΩ. Right: grey circles = 4 V entered, about 8 V, 2.3 to 2.9 mW. Orange squares = 5 V entered, about 10 V, 3.8 to 4.7 mW. Arrow = delay.
Graph: Left: about 9 V for 333 ns. Black follows green: R 12 to 20 % below longer readings: a response, no switch. Right: orange drops 22 to 11 kΩ in one sample.
Numbers: 15 shots: delay 37 ± 5 ns; set ≤ 30 ns. DC set: 0.26 mW.
Whose data: Right: Zsigmond Pollner's data, device 2p2, same chip, 22 Oct 2026; our evaluation.
Next: And after the pulse?`,
  },
  // ------------------------------------------------------------------ 15 (28-slide deck of 26 Nov: 17)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · Device 2p2 recovers in 0.1–1 µs; a readout slows it",
    figs: [
      { file: "relax_2p2_recovery.png", head: "Device 2p2 (supervisor's data): back to the HRS", caption: "*t*_{50} = 0.12 ± 0.03 µs at 0.6–0.95 V entered readout (8 shots; about 2× on the device), ≈ 1.0 ± 0.2 µs at 2.0 V (one shot: 1.05 µs). Our reading: the readout heats, so these are upper bounds." },
      { file: "time_scales_ladder.png", head: "Where these times stand", caption: "One point per 10 ns, *R*(*t*) averaged over 50 ns: the recovery is just resolved, the set only bounded. In the group's devices, too, a readout offset slows the reset [8]." },
    ],
    source: "Left: " + SUP + " · right: set, HRS back: Schmid 2024 [7]; reset: Pollner 2026 [8] (arXiv version)",
    notes: `[1:20]
Message: Device 2p2 is back in the HRS in 0.1 to 1 µs; a higher readout slows it.
Axes: Left: R in kΩ, log scale, against time after the pulse in ns.
Labels: Grey band = pulse. Colours = readout entered, blue 0.6 V to orange 2.0 V (device: twice). Dots = t50. Right, one log time axis: top, 2p2: orange dot = delay, orange arrow = set ≤ 30 ns, blue bar = recovery. Bottom, the group: set 15 to 30 ps; HRS back ≤ 600 ps. Shaded: below one 10 ns point.
Graph: Creeps, then jumps: not exponential. To 0.95 V: t50 0.12 ± 0.03 µs (8 shots); 2.0 V: 1.05 µs.
Meaning: The readout heats: upper bounds. Lower blue bars: the group's reset slows from 4.4 to 29 ns (0.31 to 0.59 V offset) to beyond 100 ns at 0.64 V.
Whose data: Zsigmond Pollner's data, 22 Oct 2026; our evaluation.
Next: Task 5: an oscillator.`,
  },
  // ------------------------------------------------------------------ 16 (28-slide deck of 26 Nov: 19)
  {
    kind: "two_figures", section: "Task 5", split: 0.5, capH: 0.78,
    title: "Task 5 · Our loop predicts an oscillator near 55 kHz (model)",
    figs: [
      { file: "circuit_task5_manual.png", head: "Task 5 as the lab manual prescribes it", caption: "Needs *R*_{S} > 4.3 ± 0.2 kΩ (the group's devices: > 4.5 kΩ [8]) and an electromotive force (EMF) *E* of 3.7 to 7.0 V: design point *V*_{e} = 2.0 V entered, start at 2.25–2.5 V; entering 4 V would probably latch the LRS." },
      { file: "task5_predicted_trace.png", head: "Predicted CH1 trace (model, not measured)", caption: "2.0 V entered, 10 kΩ, 1 nF: ≈ 54 kHz with 0.1 nF of cable, 59 kHz without; between 40 and 70 kHz over the drift of *V*_{set}; slower or none if the slow heat path matters. The report's 90 kHz left out the leak." },
    ],
    source: "Own model from our loop (assumes DC thresholds on the µs scale, no thermal memory) · circuit, burst and 50 Ω shunt: lab manual, Fig. III.5.1 · short bursts, *R*_{S} limit: Pollner 2026 [8]",
    notes: `[1:25]
[pause] Message: Task 5: our measured loop predicts an oscillator near 55 kHz; not built.
Set-up: Left, the manual's circuit: one burst through R_S = 10 kΩ; C = 1 nF to ground; dashed Cp = cable. R5C5, then 50 Ω: CH1 = 50 Ω × I_dev. C charges to V_set, discharges to V_reset.
Labels: Right, model, not measured. Top, orange: CH1 spikes 0.4 to 0.9 V; arrow = period 18.6 µs. Bottom, blue zoom: leak up to the green dashed line, 4.4 mV (87 µA), then the set; ticks at the top = clipped spikes.
Numbers: Needs R_S > 4.3 ± 0.2 kΩ. Design point: enter 2.0 V, E = 4 V (window 3.7 to 7.0 V); start at 2.25 to 2.5 V. 54 kHz with 0.1 nF of cable, 59 without; 40 to 70 kHz over the V_set drift.
Caveat: No heat memory assumed; our heat path, inferred above 5 to 12 µs, is close to the period: slower, or none.
Next: Many such oscillators.`,
  },
  // ------------------------------------------------------------------ 17 (28-slide deck of 26 Nov: 21)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Coupled oscillators settle into phases that encode the answer",
    fig: "oscillator_to_computer.png",
    takeaway: "VO₂ hardware [5]: maps of 3–6 nodes coloured; Max-Cut optimum in up to 62 % of runs",
    source: "Own drawing (sketches) · *C*_{c}: coupling capacitor · Max-Cut: split a graph in two, cutting the most edges · [5] Maher et al. 2024: injection locking at 2*f*; 220 K",
    notes: `[0:50]
[pause] Message: Coupled oscillators compute: their phases settle into a pattern encoding the answer.
Picture: Left to right: our switch; one oscillator: C charges, the switch fires and resets, like a neuron; 2 joined by Cc lock half a period apart; in a network each phase is a colour (dial).
Numbers: Maher et al., hardware: maps of 3 to 6 nodes coloured; Max-Cut optimum in up to 62 % of runs (densest graph), above 42 % at 9 nodes.
Result: Inject at 2 × the frequency: each phase 0 or half a period, a spin: an Ising machine.
Next: What industry built.`,
  },
  // ------------------------------------------------------------------ industry 1 (26 Nov)
  {
    kind: "figure_text", section: "Outlook",
    title: "Industry built spiking chips in silicon: 10^{6} to 10^{9} neurons",
    fig: "exp_I1_neuromorphic_chips.png", figW: 6.6,
    cardH: 1.2,
    cards: [
      { value: "1.15 × 10^{9} neurons", label: "Intel Hala Point (2024): 1152 Loihi 2 chips, at most 2.6 kW (company figures)", color: "cold", size: 28 },
      { value: "1–30 pJ", label: "energy per synaptic event in CMOS chips: about the same for 10 years", color: "ink", size: 28 },
      { value: "≈ 4 nJ per spike", label: "our switch with 1 nF (design value): about 150 × TrueNorth's 26 pJ", color: "hot", size: 28 },
    ],
    takeaway: "Growth came from scale, not cheaper events · VO₂ neurons: still single lab devices",
    source: "TrueNorth: Merolla et al., Science 345, 668 (2014) · Loihi, Pohoiki Springs: Davies et al., Proc. IEEE 109, 911 (2021) · Hala Point: Intel release, Apr 2024 · energies: Frenkel et al., Proc. IEEE 111, 623 (2023) · all are silicon CMOS, none uses VO₂",
    notes: `[0:45]
Message: Industry has built the firing-neuron idea, in silicon.
Axes: Neurons per chip or system, log scale, against the year.
Labels: Blue dots = CMOS chips and systems. Green dashed = the human brain. Orange diamond = this lab: 1 VO2 device.
Numbers: TrueNorth 2014: 10^6 neurons at 63 mW. Hala Point 2024: 1.15 × 10^9 neurons, at most 2.6 kW.
Result: A thousandfold in 10 years, but 1 to 30 pJ per event has not improved.
Caveat: Company figures; our 4 nJ is a design value.
Next: Ising machines.`,
  },
  // ------------------------------------------------------------------ industry 2 (26 Nov)
  {
    kind: "figure_text", section: "Outlook", side: "left",
    title: "Ising machines: from 9 VO₂ oscillators to 100 000 optical spins",
    fig: "exp_I2_ising_machines.png", figW: 6.6,
    cardH: 1.2,
    cards: [
      { value: "100 512 spins", label: "optical coherent Ising machine (2021), all coupled through FPGAs", color: "green", size: 28 },
      { value: "9 VO₂ oscillators", label: "Max-Cut optimum in up to 62 % of runs, at 220 K [5]", color: "hot", size: 28 },
      { value: "> 5000 qubits", label: "quantum annealer: sparse couplings, about 15 kW of cooling", color: "purple", size: 28 },
    ],
    takeaway: "No general speed-up over classical algorithms shown; coupling and device spread limit size",
    source: "[5] Maher et al. 2024 · 8 VO₂: Dutta et al., Nat. Electron. 4, 502 (2021) · LC: Chou et al., Sci. Rep. 9, 14786 (2019) · CMOS: Ahmed et al., IEEE JSSC 56, 2870 (2021); Cılasun et al. 2025 · optical: Inagaki et al., Science 354, 603 (2016); Honjo et al., Sci. Adv. 7, eabh0952 (2021) · Fujitsu: Aramon et al., Front. Phys. 7, 48 (2019) · quantum: King et al. 2023",
    notes: `[0:45]
Message: The coupled-oscillator idea of Task 5 exists as real machines.
Axes: Number of spins, log scale, against the year.
Labels: Orange = oscillator networks in the lab, with VO2 at 8 and 9. Blue = CMOS chips and the Fujitsu Digital Annealer. Green = optical coherent Ising machines. Purple = a quantum annealer.
Numbers: 9 VO2 oscillators against 100 512 optical spins.
Caveat: No general speed-up over the best classical algorithms is shown. The 9 VO2 oscillators ran at 220 K.
Next: What they share, and what to measure.`,
  },
  // ------------------------------------------------------------------ 20 (28-slide deck of 26 Nov: 26)
  {
    kind: "rows", section: "Outlook",
    title: "Four measurements on this chip would test our open points",
    fig: "exp_E4_pset_vs_stage.png", figW: 5.4,
    headW: 0.37, headSize: 16, fontSize: 15,
    items: [
      { head: "*I*(*V*) loops at 3 or 4 stage temperatures", text: "Is the set purely thermal? Then *P*_{set} reaches 0 at *T*_{IMT} (right, model); at 50 °C: 0.08 or 0.13 mW", color: "hot" },
      { head: "Task 5, as in the lab manual", text: "Design point 2.0 V entered: ≈ 55 kHz (40 to 70 kHz, model); start at 2.25–2.5 V. A drift within the burst tests “no thermal memory”", color: "ink" },
      { head: "Pulse series on R5C5 up to the generator limit", text: "Limit ≈ 10 V on the device; scaled from 2p2 (set at 4 to 5 mW), R5C5 needs 10 to 16 V: its threshold, or longer pulses", color: "ink" },
      { head: "Two oscillators, coupled by a capacitor *C*_{c}", text: "Needs a 2nd switching device. Simulation: identical ones lock for *C*_{c} ≥ 5 % of *C*; 10 % apart in frequency (3 % in *V*_{set}): 10 %", color: "green" },
    ],
    source: "Predictions, not measured · lines: own model through our point (5 Nov 2026; 26 °C: fit intercept) · pink: Pósa 2023 [6] · 2p2: supervisor's data (Zs. Pollner) · limit: manual",
    notes: `[0:45]
Message: 4 measurements on this chip test our open points.
Axes: Set power against stage temperature; lines = models.
Labels: Black diamond = measured 0.26 ± 0.02 mW; at 26 °C, a fit intercept. Orange = purely thermal, zero at T_IMT, 61 °C (dotted). Pink dashed = group's 2023 law, zero 14 K higher.
Graph: At 50 °C: 0.08 or 0.13 mW: 4 temperatures decide.
Result: Then Task 5 at 2.0 V; pulses to 10 V; a coupled pair (needs a 2nd switcher).
Next: To sum up.`,
  },
  // ------------------------------------------------------------------ 21 (28-slide deck of 26 Nov: 27)
  {
    kind: "summary", section: "Summary",
    title: "Summary: a volatile VO₂ switch with strong self-heating",
    items: [
      { fig: "thumb_loop.png", fallback: "iv_loop_r5c5.png", head: "A volatile threshold switch", text: "on at 2.79 ± 0.09 V, off at 0.29 ± 0.03 V (mean of four loops)" },
      { fig: "thumb_rt.png", fallback: "rt_r5c5.png", head: "Transition at 61 ± 1 °C", text: "the resistance falls about 10^{3}-fold; 58 ± 1 °C on cooling" },
      { fig: "thumb_thermometer.png", fallback: "thermometer_teff_power.png", head: "A thermal set would need a hot spot", text: "Joule heating 60 ± 6 K/mW; mean only 44 ± 1 °C at the set" },
      { fig: "thumb_recovery.png", fallback: "relax_2p2_recovery.png", head: "Device 2p2 (supervisor's data)", text: "set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs (readout 0.6 to 2 V)" },
    ],
    takeaway: "Not measured: an oscillator near 55 kHz (model)",
    source: "Own measurements: R5C5 (one of five devices, one thermal cycle), 5 and 12 Nov 2026 · dynamics: " + SUP_SHORT,
    notes: `[0:50]
[pause] Message: A VO2 switch has what a firing neuron needs: a threshold and a reset of its own.
Numbers: R5C5: on at 2.79 ± 0.09 V, off at 0.29 ± 0.03 V. Transition 61 ± 1 °C, R falls 1000-fold. Heating 60 ± 6 K/mW; only 44 ± 1 °C at the set: a hot spot, if thermal.
Meaning: Not measured: an oscillator near 55 kHz (model).
Whose data: Device 2p2, Zsigmond Pollner's data, our evaluation: set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs.
Next: Thank you.`,
  },
  // ------------------------------------------------------------------ 22 (28-slide deck of 26 Nov: 28)
  {
    kind: "closing", section: "Summary",
    title: "Thank you",
    leftHead: "Acknowledgements",
    left: [
      { head: "Mariana Uribe Unigarro", text: "lab partner: we did all the measurements together" },
      { head: "Zsigmond Pollner, supervisor of the measurement", text: "guidance at the set-up, which he developed, and the data set of 22 October 2026 (device 2p2) used for the set-time and relaxation analysis" },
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
Message: Thanks to Mariana Uribe Unigarro, my lab partner; to András Halbritter and Tímea Török; to the Nanosensors Laboratory for the samples.
Whose data: Zsigmond Pollner: guidance at his set-up, and the data of device 2p2.
Next: Questions welcome; backup slides 23 to 36 are ready.`,
  },
];

// ====================================================================== backup slides (for the discussion)
const backup = [
  // ------------------------------------------------------------------ 18 (28-slide deck of 26 Nov: 23)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: simulated, our oscillators could cut a graph, if they matched",
    fig: "exp_E1_maxcut_mismatch.png",
    takeaway: "Simulation: best cut in 799 of 800 runs (identical oscillators); locking needs ≤ 5 % mismatch",
    source: "Own simulation (ch. G3b), measured *V*_{set}, *V*_{reset}: phase model of Wang & Roychowdhury, LNCS 2019, 2nd‑harmonic injection; locking: circuit model, two R5C5 oscillators, *C* = 1 nF",
    notes: `[backup]
Message: Simulated: 8 oscillators solve a small Max-Cut, if devices match.
Labels: Left: amber = phase 0°, pink = 180°; solid = cut edge, grey dashed = uncut, green dashed = the cut. Right: dot = locked, cross = not. Orange = 8 % fall, amber = 3 % s.d.: one device.
Numbers: Cut 10 of 12 = best; 799 of 800 runs, identical oscillators.
Result: 2 oscillators lock up to 5 % mismatch at Cc/C = 20 %.
Caveat: No real mismatch measured.`,
  },
  // ------------------------------------------------------------------ 19 (28-slide deck of 26 Nov: 24)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: simulated, our switch spikes, rate‑codes and classifies",
    fig: "exp_E2_neuron_sim.png",
    figCaption: "**Simulation, nothing measured** (thresholds from our loops) · R5C5, *C* = 1 nF · left: current input · right: 40 neurons, mean ± SD, 10 seeds",
    takeaway: "Could suit edge sensing and small toy classifiers · 3.85 nJ per spike (capacitor, 1 nF)",
    source: "Own simulation, ch. G3c: measured leak of R5C5, *V*_{set} = 2.79 V, *V*_{reset} = 0.29 V, *I*_{hold} = 0.67 mA, instant switching, no heat memory · 10 %: spread in Yi et al. [4]",
    notes: `[backup]
Message: Simulated, not measured: our thresholds plus 1 nF spike faster with more input.
Axes: Left: rate (kHz) vs input (mA). Right: two-moons accuracy.
Labels: Green curve = rate. Blue band: silent below 92 µA. Orange band: latched above 0.67 mA. Dot: 207 kHz maximum.
Graph: Grey, no neurons: 88 %. Green, 40 neurons: ideal 98 %, spike counts 97 %, 3 % spread 97 %. Amber, 10 % spread: 93 ± 9 %.
Caveat: No heat memory; 207 kHz: 4.8 µs, below our heat path.`,
  },
  // ------------------------------------------------------------------ backup 25 (28-slide deck of 26 Nov: 29)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: in the LRS a metallic filament widens with the current",
    fig: "lrs_filament.png",
    takeaway: "Reset at 0.201 ± 0.001 mW: close to the 0.24 ± 0.02 mW that hold a {hot:hot spot} at 58 °C",
    source: "Own analysis: all 378 LRS points of the four loops of R5C5 (5 Nov 2026) · filament imaged in larger devices: Kumar et al., Adv. Mater. 25, 6128 (2013)",
    notes: `[backup]
Answers the questions: why is the voltage constant in the low resistance state, what does that say about the switched volume, and what sets the reset?
Short answer: above 1.2 milliamperes the bias stays at 231 millivolts while the current grows: we read this as a metallic filament that widens with the current; such filaments were imaged in larger devices. It collapses at 0.20 milliwatts in three of four loops, close to what keeps a hot spot at the cooling transition.
Axes: Left: bias in the LRS in mV against current in mA. Right: power in µW against current.
Graph: Left: plateau at 231 mV (s.d. of points 1.2 mV) above 1.2 mA; differential resistance −2.4 ± 0.7 Ω, practically 0. Towards the reset the voltage rises to 0.30 V, then the filament collapses at 0.67 mA, 0.201 mW.
Meaning: The conductance grows in proportion to the current: the channel gets wider. If the heat loss scales with the same width (a thin filament losing heat into the substrate), the heat balance fixes the voltage and leaves the width free.
Numbers: Keeping the whole heated zone at the cooling transition: 0.54 ± 0.05 mW. Keeping only the hot spot there: 0.24 ± 0.02 mW, not fitted to the reset (rise to the cooling transition divided by the heating per mW that a thermal set needs). Measured 0.201 mW: within 20 % of the hot-spot value, far from the other.
Caveat: A lead resistance of up to 60 Ω cannot be separated in our 2-wire measurement: up to 0.1 V of the plateau may not be on the device.`,
  },
  // ------------------------------------------------------------------ backup 26 (28-slide deck of 26 Nov: 30)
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
Picture: Bars = power in the device. R5C5 in DC: set at 0.26 mW, 150 ms per point. R5C5, one 333 ns pulse: 1.5 to 1.6 mW, no switch. 2p2, 133 ns: about 8 V, 2.3 to 2.9 mW, no switch; about 10 V, 3.8 to 4.7 mW, set after 37 ± 5 ns (15 shots).
Numbers: From 10 % of the edge, as the group counts: 78 ± 3 ns. Power ranges: high end = plain R on the pulse top; low end = edge transient removed (a parasitic current, about 1 pF through tens of kΩ, within about 150 ns of an edge; this is why the edge spikes are not used). Energy: 2p2 absorbed about 220 pJ at the set (group's ps experiment: about 5 fJ); the 8 V pulse gave about 300 pJ and no switch: power decides, not energy. A 6th device, R2C5: 2.0 V entered, about 4 V, 667 ns: no switch.
Result: Correction to our report: R of R5C5 did fall during the pulse, 54.5 against 62 kΩ in longer readings: 12 ± 3 %; an independent check finds 12 to 20 %. The device responded and stayed below threshold.
Meaning: DC is easier: per mW, R falls about 20 times more in DC than within 333 ns; a slow heat path above about 5 to 12 µs (inference, not measured). Scaled from 2p2, R5C5 needs 10 to 16 V (estimate); we had 9 V, the generator ends at about 10 V.
Caveat: Why 9 V: the program sets the generator to a 50 Ω load; a device far above 100 Ω sees twice the entered value, times R/(R + 100 Ω). The reference clipped in this shot: the measured channels bound it to 5.1 to 10.1 V. Unclipped shots: 2.0 V entered gave 2.01 V on 50 Ω.
Whose data: 2p2: Zsigmond Pollner's data, 22 Oct 2026. Known: file header (chip 4) and a pulsed HRS of about 33 kΩ; no DC loop, so any scaling to R5C5 is an extrapolation.`,
  },
  // ------------------------------------------------------------------ backup 27 (28-slide deck of 26 Nov: 31)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: why the recovery slows down at a higher readout",
    fig: "relax_2p2_recovery_wide.png",
    takeaway: "As *R* rises the readout power *V*²/*R* falls, so the cooling speeds up: a slow start and a fast end",
    source: "Data: our supervisor, device 2p2, 22 Oct 2026; evaluation: own · levels: entered; about 2× on the device (2.0 V ≈ 4 V) · *R*(*t*): 50 ns average · same trend: Pollner 2026 [8] (arXiv)",
    notes: `[backup]
Answers the questions: why is the relaxation not exponential, why is it slower at a higher readout voltage, and what voltage is really on the device during the readout?
Short answer: the readout keeps heating the conducting region. As it shrinks, the resistance rises, the readout power falls and the cooling speeds up: a slow start and a fast end. So t fifty is not a property of the device alone; even the 0.12 microseconds at low readout is an upper bound.
Picture: Left: R after the pulse for 6 readout levels (entered; the device sees about twice). Right: t50 and t90 against the readout level.
Graph: As the conducting region shrinks, R rises, the readout power V²/R falls and the cooling speeds up: slow start, fast end. So 2 recovery times, not one time constant.
Numbers: 2.0 V entered: about 4 V on 7 to 10 kΩ, about 2 mW, close to the 2.3 to 2.9 mW pulse that did not set 2p2: a second, weaker programming pulse; 1.05 µs = heating against cooling. Up to 0.95 V entered the readout still puts 0.2 to 0.5 mW into the device: 0.12 µs is an upper bound (the group, short weak probe: below 600 ps). Resolution 50 ns.
Meaning: The group reports the same trend for its oscillator devices. The clean method: pump-probe with a short weak probe, as in their 2024 paper.
Caveat: A linear extrapolation of 1/t50 in the readout power reaches 0 near 2.1 V entered (4.2 V on the device): an assumption, not a result; only the 2 highest levels, one shot each, carry the curvature. No holding level is shown. Levels above 0.95 V: one shot each, no error bar.
Whose data: Zsigmond Pollner's data, device 2p2, 22 Oct 2026; our evaluation.`,
  },
  // ------------------------------------------------------------------ backup 28 (28-slide deck of 26 Nov: 32)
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
    note: "σ_{R} = (*R* + 2*Z*_{0}) · √[(σ_{trans} / *V*_{trans})² + (σ_{in} / *V*_{in})² + (σ_{η} / η)²]; σ_{trans}, σ_{in}: one digitisation step each; σ_{η}: of the throughput η = 0.98 ± 0.01 (figure; 0.96 for the supervisor's 2p2 data, as in our report). The formula gives ±1.1 kΩ (4 V range) and ±0.06 kΩ (80 mV range); the ±0.09 kΩ adds the gain of scope channel 1 on two vertical ranges (1.5 % each, data sheet) and the 50 Ω terminators. The ±40 % of slide 13 is the scatter of single points. In the HRS only 0.2 % of the pulse is transmitted: 0.4–0.8 mV, comparable to the zero offset.",
    noteY: 4.2,
    takeaway: "Pulsed and DC agree (1.4σ); the resistor reads 7 % (pulsed) to 10 % (DC) above nominal: open",
    source: "Own measurements, 5 and 12 Nov 2026; statistics over 180 points on the readout level · figure: both needles on one pad of the resistor",
    notes: `[backup]
Answers the questions: why does the 4.7 kilo-ohm resistor read 5.17, why do the pulsed and the DC value differ by 2.5 percent, and how exact is the pulsed method in the high resistance state?
Short answer: pulsed and DC differ by 2.5 percent; with the oscilloscope's gain on two ranges in the budget, that is 1.4 standard deviations. Why the resistor reads 7 to 10 percent above its nominal value we did not find; a four-wire reading with a calibrated meter would settle it. The check is static and at 5 kilo-ohms: at 50 kilo-ohms the method is good to about 10 percent.
Picture: Table: 4 readings of the 4.7 kΩ reference resistor. Right: throughput test, both needles on one pad: the transmitted pulse is a copy of the reference, 7 ns later; η = 0.98 ± 0.01 (0.96 used for the 2p2 data, as in our report).
Numbers: 4 V range: the signal is only 4 digitisation steps high; 80 mV range: a step 50 × smaller. ±1.1 kΩ = one-step estimate; the ±40 % of slide 13 = scatter of single points. The report gave ±0.06 kΩ (formula), so the gap to DC looked like 2σ. With the scope gain on 2 ranges (1.5 % each, data sheet) and the terminators: 5.04 ± 0.09 kΩ, a gap of 1.4σ. DC is good to about 0.03 kΩ. Without the zero correction: 5.19 kΩ, an agreement by coincidence.
Meaning: Why above 4.7 kΩ? Pulsed +7 %, DC +10 %, multimeter +11 %. The DC series resistor and the needle reading come from the same handheld meter: a common scale error of about 3 % would reconcile all three (hypothesis). Contacts: at most about 2 Ω. So the resistor itself seems about 7 % high.
Caveat: At 51 kΩ only 0.2 % of the pulse is transmitted, 0.4 to 0.8 mV: the zero correction is essential, error about 10 %. A 4-wire reading with a calibrated meter would settle the resistor.`,
  },
  // ------------------------------------------------------------------ backup 29 (28-slide deck of 26 Nov: 33)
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
Picture: Top: V_set of the 4 loops, mean ± s.d. as a band. Bottom: V_reset.
Numbers: 2.90, 2.80, 2.78, 2.67 V: an 8 % fall. 4 values fall in order by chance once in 12 (p = 0.08). Stage warming: 0.4 K net, about a tenth of the fall, at most a third; the first step, 0.1 V, has no thermal counterpart. After the thermal cycle to 64 °C: 54.3 → 71.5 kΩ (+32 %). Pulsed session, 70 to 80 min later: about 62 kΩ before the pulse, 67 after: about half of the rise still there. The 51 kΩ of the report = short pre-pulse on an edge spike.
Meaning: It still switched the same way in DC: not damage. The rise scaled with the film resistance: film path, not contact; cause not identified. For an array: cycle the devices first, select them by resistance.
Caveat: The pulsed readings rest on 0.4 to 0.8 mV: likely, not proven. Noise before the set: not measured; each DC point is a mean of 20 samples, the card is too coarse. Scatter of V_set around its trend: about 0.9 %, like the group's 1 % cycle-to-cycle spread (Pt/Ti devices); our 8 % is about 10 × that.
Result: To measure: step the voltage, record the raw current on each plateau, over tens of loops.`,
  },
  // ------------------------------------------------------------------ backup 30 (28-slide deck of 26 Nov: 34)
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
    source: "Own data and analysis: R5C5, 5 and 12 Nov 2026; device 2p2: supervisor's data (Zs. Pollner), 22 Oct 2026 · pulse powers are given as ranges, without a ± (backup 26)",
    notes: `[backup]
Answers the questions: what does each plus or minus on your slides mean, what is the real uncertainty of the 44 degrees at the set, does the set need a hot spot at all, and what would you measure next?
Short answer: almost all of my plus or minus values are the scatter between repeated readings. The systematic terms are larger, and the table names them: the trend in the set voltage, the thermometer chain, the calibration of the device as its own thermometer, and the choice of evaluation for the pulses.
Picture: The table, row by row: the value, what its ± is, what it leaves out.
Numbers: V_set: 0.09 V = s.d. of 4 loops, mostly a trend; with 4 values the s.d. itself is uncertain by about 40 %. T_IMT: ±1 = reproducibility; the PT-1000 chain adds about 2 K on the absolute scale. T_eff at the set: 44, +1 statistical, −6 systematic (other calibrations down to 38 °C): always 16 to 23 K below T_IMT. R_th: ±6 = 2.5 from the loops, 3.9 from the fit range, 5 % for the slope of R(T); a constant offset does not move it. Pulsed R: ±0.09 kΩ systematic, checked at 5 kΩ; at 50 kΩ about 10 %. 2p2 delay: 37 ± 5 ns = spread of 15 shots from the flat top; 78 ± 3 ns from 10 % of the edge. Pulse powers: ranges, no ±.
Meaning: The hot spot is conditional: if the set is thermal, the hottest point needs about 1.9 × the mean rise; a field-assisted trigger would not need it. How hot and how large: needs a spatial model or an image.
Result: Next measurements: 1. R(T) and loops in one session, one needle landing, loops at 3 or 4 stage temperatures. 2. 50 loops at one step size: drift or scatter. 3. PT-1000 against a calibrated thermometer. 4. Pulsed: a reference that does not clip, a longer pre-pulse, an amplitude series to the generator limit. And Task 5.`,
  },
  // ------------------------------------------------------------------ backup 31 (28-slide deck of 26 Nov: 11)
  {
    kind: "two_figures", section: "Backup", split: 0.5, capH: 0.78,
    title: "Backup: the transition in context, and the activation energy",
    figs: [
      { file: "timt_in_context.png", head: "Our loop next to published transition temperatures", caption: "Ours, 61 / 58 °C, lies inside the published spread: about 6 to 7 K (± 2 K) below bulk (± 1 °C reproducibility; absolute scale ± 2 K more)" },
      { file: "rt_arrhenius.png", head: "Insulating branch: *R* ∝ exp(*E*_{a} / *k*_{B}*T*)", caption: "Activation energy *E*_{a} ≈ 0.24–0.26 eV near room temperature (rising towards the transition): about half of the 0.6 eV gap" },
    ],
    source: "Own data (R5C5, 12 Nov 2026); *k*_{B}: Boltzmann constant · Pouget, C. R. Phys. 22, 37 (2021) · Park et al., Nature 500, 431 (2013) · Pósa 2023 [6]; Pósa et al., Nanomaterials 11, 212 (2021)",
    notes: `[backup]
Answers the questions: why is your transition at 61 °C and not at 67 °C, which reference do you use, could the sensor explain it, and what is the activation energy?
Short answer: 61 °C is where R crosses 1 kΩ on heating, in one run, with the sensor beside the chip. That is inside the range of the group's own films, 43 to 66 °C. The absolute scale has about 2 K more uncertainty. A lagging sensor narrows the loop, it does not move its centre. Film property or calibration offset: one run cannot separate them.
Labels: Left: green dashed = bulk, 340 K; dotted = stress-free crystal, 65.0 °C; green arrows = the group's oxidised films and its nanogap device (66.2 / 59.0 °C); orange and blue = ours.
Graph: Right: ln R against 1/T; orange = heating, blue = cooling; green = Arrhenius fits.
Numbers: About 6 to 7 K (± 2 K) below bulk; about 5 K below the group's nanogap device on heating, equal within error on cooling. Hysteresis 2.7 ± 0.4 K (theirs 7.2 K). E_a 0.24 to 0.26 eV near room temperature, rising to almost 0.30 eV near the transition: about half the 0.6 eV gap.
Caveat: All instrument terms together bring our reading to at most about 65.7 °C. Known causes of a lower transition: oxygen deficiency, strain in the film. A sensor lag of about 25 s could also narrow the loop.`,
  },
  // ------------------------------------------------------------------ backup 32 (28-slide deck of 26 Nov: 13)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: below 0.8 *P*_{set} the non-linearity follows the power",
    fig: "mechanism_power_vs_voltage.png",
    takeaway: "A field term exp(−*V*/*V*_{c}) needs a characteristic voltage *V*_{c} > 15 V (published device: 8–10 V)",
    source: "Own analysis of the HRS branches of cycles 1–3 (R5C5, 5 Nov 2026); *R*_{0}: low-bias resistance of each cycle · published device: Pósa et al. 2023 [6], Figs. 2b and 3b (read from the plots)",
    notes: `[backup]
Answers the question: by your own R(T) curve the device is only at about 44 °C at the set, so is the set really thermal, and how would you prove it?
Short answer: below 80 % of the set power, the resistance follows the power, not the voltage: that part is Joule heating. The trigger itself I cannot decide: a hot spot fits, a field contribution is not excluded. The test is the set power at several stage temperatures (slide 20).
Axes: −ln(R/R0), the drop from the low-bias resistance R0. Left: against power in µW; right: against voltage in V.
Graph: Left: on the green line up to the dotted 0.8 P_set, rms 0.9 %; beyond, faster: hot spot or field. Right: 5.2 %; green = best line through 0. Against V squared: 2.1 %. Dashed: a field term with Vc = 9 V, too steep.
Numbers: At 1 V our R is 3 % below R0, as heating predicts; a Vc of 8 to 10 V would add about 7 % more. So Vc > 15 V; published device 8 to 10 V.
Caveat: A weaker field term, Vc around 20 V, is not excluded; below 0.4 V a linear term can hide in R0. The group's own 2023 test left heat transport or non-linear conduction open.`,
  },
  // ------------------------------------------------------------------ backup 33 (28-slide deck of 26 Nov: 18)
  {
    kind: "table", section: "Backup",
    title: "Backup: R5C5 next to the group's published nanogap devices",
    fontSize: 16, rowH: 0.54,
    colW: [0.34, 0.3, 0.36],
    rows: [
      ["Quantity", "This work (R5C5)", "Published 30 nm gap devices"],
      ["Set voltage at room temperature", "2.79 ± 0.09 V", "1.71 V (2023; 1.7 to 3.5 V for gaps of 20 to 40 nm); ≈ 0.55 V (2024)"],
      ["Current, power just before the set", "0.092 mA, 0.26 ± 0.02 mW", "about 40 µA, about 65 µW (2023)"],
      ["Reset voltage", "0.29 ± 0.03 V", "about 0.25 V (2024)"],
      ["Field term exp(−*V* / *V*_{c}) in the HRS", "weaker: *V*_{c} > 15 V", "*V*_{c} = 8–10 V (2023)"],
      ["Transition, heating / cooling", "61 ± 1 / 58 ± 1 °C", "66.2 / 59.0 °C (2023)"],
      ["Set time, HRS recovery (device 2p2: supervisor's data)", "≤ 30 ns; 0.1–1 µs under a readout of 0.6 to 2 V (entered)", "15–30 ps; within 600 ps, weak probe (2024)"],
    ],
    takeaway: "4× the set power, a weaker field term: a longer current path? One hypothesis among several",
    source: "2023: Pósa et al. [6], read from figures · 2024: Schmid et al. [7] · their electrodes Ti/Au (2023: on VO₂/V₂O₅); ours Pt/Ti on VO₂ on SiO₂ · last row: supervisor's data (Pollner)",
    notes: `[backup]
Answers the questions: your set voltage is much higher than in the published devices and you see hardly any field term, so is R5C5 a clean 30 nm gap at all, and why did only 1 of 5 devices switch?
Short answer: our set voltage lies inside the 1.7 to 3.5 V that the group's 2023 paper shows for gaps of 20 to 40 nm, so it is not unusual. 4 times the set power and a weaker field term fit a longer current path, but a series resistance or another film has the same signature. Only an image of the gap could tell.
Numbers: Set 2.79 ± 0.09 V against 1.71 V (2023) and about 0.55 V (2024). 0.26 mW against about 65 µW. Vc > 15 V against 8 to 10 V. 61 / 58 °C against 66.2 / 59.0 °C.
Meaning: A longer current path? Series resistance or another film looks the same. Their electrodes Ti/Au, ours Pt/Ti.
Caveat: No image of our gap.
Whose data: Last row: device 2p2, Zsigmond Pollner's data, 22 Oct 2026; our evaluation.`,
  },
  // ------------------------------------------------------------------ backup 34 (28-slide deck of 26 Nov: 20)
  {
    kind: "table", section: "Backup",
    title: "Backup: the oscillator design in numbers",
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
    notes: `[backup]
Answers the questions: what would you type into the program, is it 100 kHz or 55, what limits the smallest series resistor, and what is the mean power in the device while it oscillates?
Short answer: I would type 2.0 V as the design point and start at 2.25 to 2.5 V. The model gives about 55 kHz, somewhere between 40 and 70; the report's 90 left out the leak through the device. The weak point is thermal memory: the mean power would be about 0.3 mW, as much as the DC set power. Nothing of this was measured.
Picture: Left table: for each R_S, the EMF window in which the circuit oscillates; at 2.0 V entered only 10 kΩ oscillates. Right: load lines on our loop.
Graph: Blue = HRS, orange = LRS. Load lines from 4 V: dotted 2.17 kΩ, stable in the LRS (grey dot); pink dashed 22 kΩ, stable in the HRS (pink dot); green 10 kΩ, no stable point; arrows = its cycle.
Numbers: R_S > (V_set − V_reset) / (I_reset − I_set) = 4.3 ± 0.2 kΩ; the group's devices: > 4.5 kΩ. E = 2 × entered. E = 4 V is only 0.1 to 0.3 V above the onset: start at 2.25 to 2.5 V entered (model 72 to 95 kHz). Entering 4 V (E = 8 V): probably latched in the LRS. Frequency ∝ 1 / (C + cable): 104, 54, 26 kHz for 0.47, 1, 2.2 nF.
Caveat: With the larger reset current of one loop, 0.96 mA, the model would oscillate even at 4 V entered, near 190 kHz: the margin is thin. Spike current 8 to 18 mA, never tested on this device; the short burst protects it.`,
  },
  // ------------------------------------------------------------------ backup 35 (28-slide deck of 26 Nov: 22)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: from our switch to a spiking neuron",
    fig: "neuron_analogy.png",
    takeaway: "VO₂ switch plus capacitor: integrate, fire, reset · 3.85 nJ per spike (design value, 1 nF)",
    source: "Own drawing (waveforms are sketches, not measured) · Yi et al. [4] (brain: ≈ 5.6 fJ per synaptic event) · Maher et al. [5] · Mohseni et al., Nat. Rev. Phys. 4, 363 (2022)",
    notes: `[backup]
Answers the questions: how does this switch become a neuron, and how much energy would one spike cost?
Short answer: the capacitor integrates, the switch fires and resets. With 1 nF the capacitor stores 3.85 nJ per spike: the energy is set by the capacitor and the voltage swing, not by the VO2. It is a design value, not measured.
Picture: Top, a neuron; bottom, our circuit. 1: I_in charges C. 2: at 2.79 V the VO2 sets and discharges C. 3: at 0.29 V it resets. Waveforms are sketches.
Numbers: Capacitor energy C (V_set² − V_reset²) / 2 = 3.85 nJ at 1 nF; about 6 nJ dissipated in the device; about 14 to 15 nJ from the supply per period. Brain: about 6 fJ per synaptic event [4]: ours is about a million times more.
Caveat: Smaller C gives less energy, until the cable and the device recovery limit it.`,
  },
  // ------------------------------------------------------------------ backup 36 (28-slide deck of 26 Nov: 25)
  {
    kind: "wide_figure", section: "Backup",
    title: "Backup: oscillators and annealers share one Ising energy",
    fig: "exp_E3_ising_bridge.png",
    takeaway: "Shared: the energy function · not shared: the device physics",
    source: "Own drawing · Mohseni, Nat. Rev. Phys. 4, 363 · [5] · King, Nature 617, 61 · Laydevant, Nat. Commun. 15, 3671 · Grimm, Nature 584, 205 · Mouny, IEEE TED 70, 1989",
    notes: `[backup]
Answers the question: how do oscillator networks relate to quantum hardware?
Short answer: both minimise the same Ising energy. Each oscillator phase, 0 or π, is a spin. The physics is different: our oscillators are classical, with no entanglement, and no quantum speed-up is accepted.
Picture: Left to right: shared energy, different physics, meeting points.
Labels: H = Ising energy; amber up = spin +1, phase 0; blue down = spin −1, phase π; J_ij = coupling. Stripes: amber = classical, pink = quantum.
Numbers: Blue cards: a quantum annealer trained as a neural network, 88.8 % on a 100-image MNIST test; Kerr cat qubit (quantum parametron); quantum reservoir; memristors at 4.2 K. King 2023: 5374 spins.
Caveat: Grey text: no accepted quantum speed-up; no entanglement in VO2.`,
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
