// deck_spec.js : content of the talk "Neuromorphic electronics: VO2 nanogap memristors" (storyline version 2, review round 2 and the finishing pass)
// One object per slide; the look lives in build_deck.js; the format is described in DECK_API.md.
// Every outside number on a slide is listed in NUMBERS.md; what the critics asked and what was done: QA_LOG.md.
//
// Speaker notes: first line "[m:ss]" = time budget of the slide; 120 words per minute (a non-native speaker who points
// at the figures), numbers written as they are spoken, so the word count is the speaking time: a note holds at most
// two words per second of its budget ("[pause]" = breathe, then announce the next part).
// "[cut N: ...]" marks a passage that is left out if the talk runs late, N = the order (1 first); together about 27 s.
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
Good evening. I am Phi Nguyen Ba. With my lab partner, Mariana Uribe Unigarro, I measured vanadium dioxide memristors: tiny switches that behave like the firing part of a neuron. The photo shows our set-up. Why would anyone want such a device?`,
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
A conventional computer computes in one place and stores in another. Moving the data between the two can cost more energy than the computing itself. On the left: a processor, a memory, and a narrow bus between them. The middle card says what that costs: fetching one number from the main memory, off the chip, takes about two hundred times the energy of the multiply-and-add step that uses it. [cut 2: The top card: in twenty twenty-four, data centres used one and a half percent of the world's electricity.] The brain, on the right, works differently. Neurons compute and the synapses between them store, in the same place. The whole brain runs on about twenty watts. Neuromorphic electronics copies this idea in hardware. So which devices does such hardware need?`,
  },
  // ------------------------------------------------------------------ 3 (was 3)
  {
    kind: "wide_figure", section: "Motivation",
    title: "A neural network needs two devices: one stores, one fires",
    fig: "synapse_vs_neuron_iv.png",
    takeaway: "Our VO₂ device is the second kind, {hot:volatile}: it has a set voltage *V*_{set} and a reset voltage *V*_{reset}",
    source: "Sketches, not data: own drawing after the lab manual · Aguirre 2024 [1], Liu 2023 [2], Huang 2024 [3]: course references, listed on the last slide",
    notes: `[0:50]
A neural network in hardware needs two kinds of device: one that stores and one that fires. On the left is a non-volatile memristor. It switches to low resistance at a positive voltage and back at a negative one. At zero voltage it keeps its state: a synapse that stores a weight. On the right is a volatile memristor. It switches on at the set voltage and falls back by itself at a smaller reset voltage. It has a threshold and a reset, like a neuron. Our vanadium dioxide device is this second kind. Here is the plan.`,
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
      { head: "Outlook and summary", text: "Coupled oscillators, sample programs, the link to quantum hardware" },
    ],
    fig: "three_families.png", figX: 6.95,
    source: "Own drawing: three families of neuromorphic hardware; a volatile VO₂ switch serves the two marked ones · CMOS: standard silicon transistor technology",
    notes: `[0:30]
The picture shows where our device sits: of the three families of neuromorphic hardware, a volatile switch serves the spiking neurons and the oscillator computing. After the material, I follow the five tasks of the lab: the test of the DC set-up, the loops of the devices, the temperature run, the pulses, and the oscillator that our numbers predict.`,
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
[pause] Now the material. Vanadium dioxide turns from an insulator into a metal when it is heated above about sixty-seven degrees. In the cold phase, on the left of the sketch, the vanadium atoms sit in tilted pairs. Pairing and the repulsion between the electrons together open an energy gap: an insulator. In the hot phase, on the right, the atoms are evenly spaced and the electrons are delocalised: a metal. Below is the resistance against the temperature: at the transition it jumps, in thin films by about a factor of a thousand. Heating and cooling follow different curves: a hysteresis. Now we want to trigger this transition with a voltage.`,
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
In these devices, a current through a gap of thirty nanometres heats a small volume of vanadium dioxide until it turns metallic. The top view shows two platinum electrodes on the film, facing each other across the gap. The cross-section shows the layers. At low voltage the gap is insulating: the high resistance state. With more voltage, the current heats the orange volume, and a metallic path forms: the low resistance state. The manual calls the trigger mainly self-heating; in the published devices of this group, the electric field contributes as well. When the power drops, the volume cools and is insulating again: the switch is volatile.`,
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
[pause] Now the measurements, task by task. Task one is the DC set-up and its test. We put the device in series with a known resistor and read two voltages. On the left is our chip under the microscope: a five by five array of devices. The two needle probes sit on the pads of device R five C five. A data acquisition card steps the drive voltage. Its input A I zero reads it, and A I one reads the voltage on the series resistor. The difference of the two is the bias on the device. The second voltage, divided by the series resistor, is the current. As a test, we measured the reference resistor in the small photo: five point one seven kilo-ohms, and a multimeter agrees. So this set-up is exact, but slow. Now the devices.`,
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
    source: OWN + ", device R5C5, 5 Nov 2026 · plot: loop 1 of 4 · cards: mean ± s.d. of four loops (*V*_{set} fell from 2.90 to 2.67 V: backup 26) · drive steps 0.05 and 0.02 V",
    notes: `[1:20]
[pause] Task two: the current-voltage loops. Our device switches on at about two point eight volts and off at about zero point three. The plot shows the current against the bias on the device, for the first loop of device R five C five. Start at zero, on the blue branch: the high resistance state. At the orange dot, the set point, the device switches: in this loop at two point nine volts. The bias collapses and the current jumps above one milliampere, along the dashed load line of the series resistor. The orange branch is the low resistance state. It is almost vertical: the bias stays between zero point two three and zero point three volts. On the way down, the device holds on until the blue dot, the reset point. Then it falls back by itself, without reversing the voltage: the switch is volatile. The cards give the mean of all four loops. Not every device did this.`,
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
Of the five devices we measured, only one switched below our limit of four volts: the one with the lowest resistance. The plot shows the up-sweeps on a logarithmic current scale. Four devices stay smooth. Device R five C five jumps at two point nine volts in this first loop. Just before its set it dissipated zero point two six milliwatts; the others reached at most zero point two. A first hint that heat matters.`,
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
[pause] Task three: the temperature. A Peltier stage heats the chip; a sensor sits beside it. On heating, the resistance of the same device falls about a thousandfold at sixty-one degrees Celsius. The plot shows the resistance, on a logarithmic scale, against the stage temperature. Start at the black diamond at room temperature, fifty-four kilo-ohms, and follow the orange heating curve. The resistance first falls slowly, as in a semiconductor; then, within about four degrees, it drops to sixty ohms: the film is now a metal. We define the transition where the resistance crosses one kilo-ohm, the dotted line: sixty-one degrees, plus or minus one, on heating, and fifty-eight on cooling, in blue. The plus or minus one is the reproducibility; the absolute scale has about two kelvin more. The green line marks the bulk value, three hundred and forty kelvin: we are about six kelvin below it, plus or minus two. This was a single run. Afterwards the resistance was a third higher: the open diamond. With this curve, the resistance of the device tells us its temperature.`,
  },
  // ------------------------------------------------------------------ 11 (was 24)
  {
    kind: "two_figures", section: "Task 3", split: 0.5, capH: 0.78,
    title: "Task 3 · The transition in context, and the activation energy",
    figs: [
      { file: "timt_in_context.png", head: "Our loop next to published transition temperatures", caption: "Bulk 340 K ≈ 67 °C; stress-free crystal 65.0 °C; the group's nanogap device 66.2 / 59.0 °C; its oxidised films 55–57 / 43–45 °C; ours 61 / 58 °C (± 1 °C reproducibility; absolute scale ± 2 K more)" },
      { file: "rt_arrhenius.png", head: "Insulating branch: *R* ∝ exp(*E*_{a} / *k*_{B}*T*)", caption: "Activation energy *E*_{a} ≈ 0.24–0.26 eV near room temperature (rising towards the transition): about half of the 0.6 eV gap" },
    ],
    source: "Own data (R5C5, 12 Nov 2026); *k*_{B}: Boltzmann constant · Pouget, C. R. Phys. 22, 37 (2021) · Park et al., Nature 500, 431 (2013) · Pósa 2023 [6]; Pósa et al., Nanomaterials 11, 212 (2021)",
    notes: `[backup]
Answers the questions: why is your transition at 61 degrees and not at 67, which reference do you use, could the sensor explain it, and what is the activation energy?
Short answer: 61 degrees is where the resistance crosses 1 kilo-ohm on heating, in one run, with the sensor beside the chip. That is inside the range of the group's own films, 43 to 66 degrees. The absolute scale is uncertain by about 2 kelvin. A lagging sensor would narrow the loop, not move its centre; a film property and a calibration offset I cannot separate.
On the left, our loop is drawn with the published values. The bulk value in the reviews is 340 kelvin, about 67 degrees; the lab manual quotes about 68, the older value of 341 kelvin; crystals span 65 to 68 degrees. A stress-free crystal switches at 65.0 degrees. The published nanogap device of the group switches at 66.2 degrees on heating and 59.0 on cooling, and its thermally oxidised films at 55 to 57 degrees on heating and 43 to 45 on cooling; the abstract of that paper quotes 49 plus or minus 7. Our 61 and 58 degrees lie inside this spread: about 6 plus or minus 2 kelvin below the bulk value, about 5 kelvin below the group's nanogap device on heating, and equal within our error on cooling; our loop centre is about 3 kelvin below theirs, and the two transition definitions differ. How our film was made we do not know; the manual does not say. Reasons known from the literature for a lower transition are oxygen deficiency and strain in the film; we cannot separate them. Could the thermometer explain it? The plus or minus one degree is the reproducibility; the absolute scale is uncertain by about 2 kelvin more. The lag and the two-wire reading cannot explain the low value: a lag between sensor and chip hardly moves the centre of the loop, and the leads make the sensor read too warm, not too cold. Self-heating of the device by the measuring current is about one kelvin. The multimeter tolerance can explain a part: 0.8 percent plus 3 ohms on the platinum sensor is up to about 3 kelvin. In the worst case all instrumental terms together bring our reading to about 65.7 degrees. So the low value is significant against 340 kelvin, but we cannot separate a film property from a calibration offset, or from a constant offset between the sensor beside the chip and the device; the film is the more plausible cause. Our hysteresis is 2.7 plus or minus 0.4 kelvin, or 3.4 kelvin between the steepest slopes, against 7.2 kelvin in the published device. Common offsets cancel in a difference, which is why its error is smaller than the plus or minus one of each edge. A lag changes the width: a sensor that trails the chip makes the loop look narrower, by about 0.17 kelvin per second of lag. So a narrow loop can mean a fine-grained film with many nucleation sites, or a sensor that trails the chip by about 25 seconds; one run cannot separate them, so I do not call the 2.7 kelvin explained. On the right is the Arrhenius plot of the insulating branch: the activation energy is 0.25 electron volts on heating for a fit from 30 to 50 degrees, about half of the gap. It depends on the fit range: about 0.24 near room temperature, rising to almost 0.30 just below the transition, so I quote 0.24 to 0.26 for the range near room temperature.`,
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
Tasks two and three combined. The device can be its own thermometer, and it shows that a thermal set would need a hot spot. With the heating curve, I turn each resistance into an effective temperature. The plot shows this temperature against the power: a straight line. Its slope, the mean thermal resistance, is sixty kelvin per milliwatt. So the bending of the curve is mostly Joule heating. In the grey band, at the set, the effective temperature is only forty-four degrees: at least sixteen kelvin below the transition. But a resistance gives a weighted average over the current path, and a thermal switch is decided at the hottest point. If the set is thermal, that point must rise about twice as much as the average: the dashed line. We infer this hot spot; we have not imaged it. The reset is consistent with it: the blue card compares the measured power with what a hot spot at the cooling transition needs. So our data are consistent with a thermal set in a hot spot; they do not exclude a contribution of the electric field, which the group found in its own devices. How fast is the switching?`,
  },
  // ------------------------------------------------------------------ 13 (was 20)
  {
    kind: "wide_figure", section: "Task 3",
    title: "Tasks 2 + 3 · Below 0.8 *P*_{set} the non-linearity follows the power",
    fig: "mechanism_power_vs_voltage.png",
    takeaway: "A field term exp(−*V*/*V*_{c}) needs a characteristic voltage *V*_{c} > 15 V (published device: 8–10 V)",
    source: "Own analysis of the HRS branches of cycles 1–3 (R5C5, 5 Nov 2026); *R*_{0}: low-bias resistance of each cycle · published device: Pósa et al. 2023 [6], Figs. 2b and 3b (read from the plots)",
    notes: `[backup]
Answers the question: by your own R(T) curve the device is only at about 44 degrees at the set, so is the set really thermal, and how would you prove it?
Short answer: below 80 percent of the set power, the resistance follows the power, not the voltage: that part is Joule heating. The trigger itself I cannot decide: a hot spot fits, and a field contribution is not excluded. The test is the set power at several stage temperatures.
The left panel shows minus the logarithm of the resistance, relative to its low-bias value R zero, against the dissipated power: a straight line up to 80 percent of the set power, with an rms deviation of 0.9 percent. The right panel shows the same data against the voltage: not a line, 5.2 percent. Heating depends on the power, a field effect on the voltage, so in this range the bending of our curve is mostly heating. Is linear in the power not almost quadratic in the voltage? At low bias it is, because there the power is the voltage squared over R zero. But against the voltage squared the rms deviation is 2.1 percent, more than twice that of the power, because at higher bias the resistance has changed. So the test excludes a field term of the published size and form, not every field term: below 0.4 volts, where the group found its term, our resistance is flat within the noise, and R zero is defined in that window, so a part of a linear term can hide there. Beyond 80 percent of the set power the points rise faster than the line. That can be the hot spot forming, or a field contribution; our data cannot tell. A field term as strong as in the published device of the group, with a characteristic voltage of 8 to 10 volts, does not fit: at 1 volt our resistance is 3 percent below its low-bias value, as heating alone predicts, where such a term would add about another 7 percent. So ours needs a characteristic voltage above 15 volts. A weaker field term, with a characteristic voltage around 20 volts, is not excluded. The discriminating experiment is the one the group did in 2023: measure the set voltage and the set power at several stage temperatures. The set voltage alone does not decide: it falls with the temperature for a thermal and for a field-assisted set alike, as the group writes. The sharper test is the set power: a purely thermal set predicts that it goes to zero at the transition temperature. Our model predicts that the set voltage falls by about 60 millivolts per kelvin, that is 2.2 percent per kelvin. This is a model estimate, not a measured uncertainty: two of the three models are pinned to our one measured point. In the group's device the set voltage fell by 2.0 percent per kelvin, as either mechanism predicts; it was the set power that extrapolated to zero near 80 instead of 66 degrees, and even that left two explanations open: the group concludes that heating plays an important role, but that either temperature-dependent thermal transport or non-linear conduction must contribute as well; its model combines Joule heating with a field term. About the 44 degrees: the plus or minus 1 is only the scatter of the four loops. The calibration is the larger term: with the other ways to apply our R(T) curve the value is 38 to 44 degrees, so the mean stays 16 to 23 kelvin below the transition in every reading. The hot spot is a conditional statement: if the set is thermal, the hottest point needs about 1.9 times the mean rise; we did not image it. One device at one stage temperature cannot decide.`,
  },
  // ------------------------------------------------------------------ 14 (was 12)
  {
    kind: "wide_figure", section: "Task 4",
    title: "Task 4 · Pulsed set-up: the transmitted pulse gives *R*(*t*)",
    fig: "circuit_pulsed.png",
    takeaway: "A resistor in a 50 Ω line lets a part of the pulse through: the larger *R*, the smaller the part",
    source: "Own drawing after the lab manual (Fig. III.4.1a, Eqs. III.4.1–2) · *V*_{in}: reference pulse · *V*_{trans}: transmitted pulse · *R*(*t*): raw samples on slide 14, 50 ns average on slide 15",
    notes: `[1:00]
[pause] Task four: pulses. For fast changes, we send a voltage pulse through the device and measure how much of it is transmitted. The generator sends the same pulse into two fifty ohm lines. The lower one goes directly to the oscilloscope: the reference, V in. The upper one passes the needle probes and the device. What arrives is the transmitted pulse, V trans. A resistor in such a line lets only a part of the wave through: the larger the resistance, the smaller that part. The formula at the bottom turns the ratio of the two signals into the resistance of the device: one point every ten nanoseconds. Anything faster we cannot resolve. Can we trust the result?`,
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
Each shot has three pulses, and on a reference resistor the pulsed method reproduces the DC value to two and a half percent. On the left is the sequence: read, switch, read again. The sketch below defines three times for later: the delay before the device switches, the set time, and t fifty, the time to recover half-way on a logarithmic scale. On the right is the test on a resistor: grey with the wrong oscilloscope range, black with the right one. The mean then lies two and a half percent below the DC value, the green line: within our uncertainty. This is a static check at five kilo-ohms. For a device of fifty kilo-ohms, the error is about ten percent. Now the devices.`,
  },
  // ------------------------------------------------------------------ 16 (was 14)
  {
    kind: "two_figures", section: "Task 4", split: 0.5, capH: 0.78,
    title: "Task 4 · Short pulses need more power: no set at 1.6 mW (R5C5), set at 4 to 5 mW (device 2p2)",
    figs: [
      { file: "pulse_r5c5_no_switch.png", head: "Our device R5C5: 1.5–1.6 mW for 333 ns (one shot)", caption: "No switch. During the pulse *R* ≈ 51 to 55 kΩ (green: a constant 51 kΩ): 12 to 20 % below the 62 kΩ of longer low-voltage readings (backup 22)." },
      { file: "relax_2p2_set.png", head: "Device 2p2 (supervisor's data): 133 ns pulses", caption: "5 V entered, 3.8–4.7 mW: here *R* halves within one 10 ns sample after 30 ns on the flat top (15 shots: delay 37 ± 5 ns, s.d.; halving in 1–3 samples). 4 V, 2.3–2.9 mW: no switch." },
    ],
    source: "Left: own data, 12 Nov 2026 · right: " + SUP + " · powers *V*²/*R*: ranges over our evaluations",
    notes: `[1:35]
With short pulses, switching needs much more power than in DC. On the left is device R five C five, under a single pulse. The black transmitted signal stays close to the green curve, which assumes a constant fifty-one kilo-ohms. That is twelve to twenty percent below what longer low-voltage readings give: the device responded, but it did not switch. It saw about nine volts, twice the entered amplitude; the figure says why. That is about one point six milliwatts. For the dynamics, we evaluated data that our supervisor recorded on another device of the same chip, two p two. On the right is its resistance during the pulse: at about eight volts, in grey, no switch. At about ten volts and four to five milliwatts, the orange curve, it waits thirty nanoseconds on the plateau. Then its resistance halves between two points. Over fifteen shots, this delay is thirty-seven nanoseconds, plus or minus five. The set itself is a different time: it takes one to three points, so our sampling only gives an upper limit, thirty nanoseconds. The lesson: a short pulse needs several milliwatts. And after the pulse?`,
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
After the pulse, device two p two is back in the high resistance state within a tenth of a microsecond to one microsecond, slower at a higher readout voltage. The left plot shows the resistance after the pulse, from a readout of zero point six volts in blue to two volts in orange. These are entered values; the device sees about twice as much. Up to zero point nine five volts, t fifty, the time to get half-way back, is zero point one two microseconds. At two volts it is about one microsecond, from a single shot. The curves are not exponential: the resistance first creeps up, then jumps back. Our reading: the readout power keeps the conducting filament warm. So these times are upper bounds, not a property of the device alone. Pollner and co-workers saw the same trend in their oscillator devices: a readout offset slows the reset from nanoseconds to beyond a hundred. The right picture puts these times on one scale. The shaded band is faster than one of our points: we just resolve the recovery; the set we can only bound. One task was left.`,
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
    notes: `[backup]
Answers the questions: your set voltage is much higher than in the published devices and you see hardly any field term, so is R5C5 a clean 30 nanometre gap at all, and why did only one of five devices switch?
Short answer: our set voltage lies inside the 1.7 to 3.5 volts that the group's 2023 paper shows for gaps of 20 to 40 nanometres, so it is not unusual. Four times the set power and a weaker field term fit a longer current path, but a series resistance or simply another film has the same signature. Only an image of the gap could tell.
The table puts our device next to the published devices of the group. Our set voltage is 2.79 volts against 1.71 volts in the 2023 paper and about 0.55 volts in the 2024 paper. Our set power is 0.26 milliwatts against about 65 microwatts, four times more. The reset voltages are similar. In the published device the resistance falls with the voltage already at low bias, a Zener-like term with a characteristic voltage of 8 to 10 volts. In our curve such a term is at least about 1.6 to 2 times weaker: the characteristic voltage is above 15 volts, against 8 to 10 in the 2023 device. A weak term with a characteristic voltage around 20 volts is not excluded. Both differences point the same way: in R5C5 the voltage and the heat may be spread over a longer path than a clean 30 nanometre gap. This is one hypothesis among several, drawn from the current-voltage curve: a series or contact resistance, or simply another film, has the same signature, and our 2.79 volts is not unusual, since the 2023 paper shows set voltages from about 1.7 to 3.5 volts for gaps of 20 to 40 nanometres on different films. Only an electron microscope image of the gap of R5C5 could decide, and we do not have one. The stack is also different: ours, by the manual's figure, is platinum on titanium on 50 nanometres of vanadium dioxide on silicon dioxide; the devices of the 2023 and 2024 papers have titanium and gold electrodes, the 2023 one on a vanadium pentoxide underlayer. The group's 2026 noise devices have platinum on titanium contacts, as ours, and are by contacts our closest relative. How our film was made, and whether it lies on such an underlayer, the manual does not say. So the comparison is between sister devices, not like with like. The last row is not R5C5: the set time and the recovery are those of device 2p2 in our set-up, bounded by our sampling and measured under a readout of 0.6 to 2 volts entered, about twice that on the device, while the 2024 paper used a short weak probe. For the other four devices the same analysis gives a self-heating that is four to eight times weaker than in R5C5, so the 4 volt sweep warmed them by only one to three kelvin; they would need roughly 8 to 12 volts, unless a contact resistance in series is the reason, which has the same signature.`,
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
[pause] Task five: the oscillator. Our measured loop predicts the oscillator that we had no time to build. On the left is the circuit of the lab manual. The generator sends one burst through a series resistor to the device, with a capacitor to ground. The capacitor charges to the set voltage; then the device switches on and discharges it to the reset voltage. This needs a series resistor above four point three kilo-ohms; I take ten. The design point is two volts entered: the generator is set to a fifty ohm load, so the circuit sees four. On the right is the predicted trace: a current spike every eighteen point six microseconds. That is about fifty-five kilohertz, somewhere between forty and seventy. This is a model, not a measurement, and it has a weak point: it assumes that the device forgets its heat between two spikes. But our pulse data put the slow heat path of this device above five to twelve microseconds, close to this period. Then the frequency can be lower, or there is no oscillation at four volts. So I would start higher, at about two point three volts entered. What is one oscillator good for?`,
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
    note: "*E*: electromotive force (EMF) of the generator = 2 × the entered amplitude. Window: *V*_{set} + *I*_{set}*R*_{S} < *E* < *V*_{reset} + *I*_{reset}*R*_{S}. Model for 10 kΩ and 1 nF + 0.1 nF of cable: frequency 41 / 72 / 95 / 127 kHz at *E* = 3.8 / 4.4 / 5.0 / 6.0 V. Entering 4 V (*E* = 8 V) would probably latch in the LRS: 0.76 mA against a reset current of 0.67 mA. Weakest assumption, no thermal memory: the model puts 5 to 6 nJ per period into the device, ≈ 0.3 mW at 54 kHz, as much as the DC set power; the slow heat path (above 5 to 12 µs) is not short against the 18.6 µs period.",
    noteY: 4.1,
    takeaway: "Oscillation needs *R*_{S} > 4.3 ± 0.2 kΩ; *E* = 4 V is only 0.1–0.3 V above the onset: enter 2.25–2.5 V",
    source: "Own model from the loop of R5C5 (*I*_{set} = 0.092 mA, *I*_{reset} = 0.67 mA) · circuit, burst, 50 Ω shunt: lab manual, Fig. III.5.1, pp. 24–25 · short bursts, *R*_{S} > 4.5 kΩ: Pollner 2026 [8]",
    notes: `[backup]
Answers the questions: what would you type into the program, is it 100 kilohertz or 55, your model assumes no thermal memory, so what is the mean power in the device while it oscillates, what limits the smallest series resistor, how does the frequency depend on the drive and on the capacitor, and what would limit it if the capacitor were made smaller?
Short answer: I would type 2.0 volts as the design point and start at 2.25 to 2.5. The model gives about 55 kilohertz, somewhere between 40 and 70; the report's 90 left out the leak through the device. The weak point is thermal memory: the mean power would be about 0.3 milliwatts, as much as the DC set power, and nothing of this was measured.
The circuit oscillates if the load line has no stable crossing with the measured curve; the picture shows this for our loop. Two conditions follow: the source must be able to bring the device to its set point, and in the low resistance state the current must fall below the reset current. Both can hold only if the series resistor exceeds the difference of set and reset voltage divided by the difference of reset and set current, which is 4.3 plus or minus 0.2 kilo-ohms for our device; the uncertainty comes from the scatter of the four loops. The group's own oscillator devices need more than 4.5 kilo-ohms. The table gives the window of the source voltage for the resistors we had. This voltage is the EMF, twice the amplitude typed into the program, because the program sets the generator to a 50 ohm load. So for 4 volts I would type 2.0. Typing 4 would give 8 volts, above the window: after one spike the device would probably stay in the low resistance state, at 0.76 milliamperes against a reset current of 0.67. The margin is thin: with the reset current of our third loop (cycle 2 in the report), 0.96 milliamperes, the model oscillates instead, near 190 kilohertz. Four volts is only 0.1 to 0.3 volts above the onset, so I would start at 2.25 to 2.5 volts entered, where the model gives 72 to 95 kilohertz. The frequency: the simple charging formula of our report gives 11 microseconds, about 90 kilohertz. It leaves out that the device conducts while the capacitor charges, with 52 falling to 30 kilo-ohms. With this leak the model gives 54 kilohertz with 0.1 nanofarad of cable capacitance, which is an assumption, and 59 without. It also depends on the set voltage: over its drift from 2.90 to 2.67 volts the frequency moves between about 40 and 64 kilohertz, up to about 70 without the cable, which is why I say between 40 and 70 on the summary; and at the 2.90 volt end the circuit may not oscillate at 4 volts at all. The model assumes that the DC thresholds hold on the microsecond scale, that the low resistance state behaves at 10 milliamperes as it did below 2, and that there is no thermal memory; none of this is measured. The first assumption is the weakest: our own pulse data put the slow heat path of this device above about 5 to 12 microseconds, comparable to the period of 18.6. If the DC threshold does not hold on that scale, the frequency is lower, about 27 kilohertz in one of our variants, or 4 volts does not oscillate at all; that is the second reason to start at 2.25 to 2.5 volts entered. The mean power makes the same point. Per period the capacitor swing is 3.85 nanojoules, the model puts about 5 to 6 nanojoules into the device, and about 15 are drawn from the supply. At 54 kilohertz that is a mean power of about 0.3 milliwatts in the device, as much as the DC set power of 0.26, at which the mean temperature of the current path was 44 degrees. So heat is carried from one period to the next, and no thermal memory is the weakest assumption of the model. A warmer device has a lower set voltage, so I expect the period to change from spike to spike within the burst, and in the worst case the device stays in the low resistance state. We measured none of this. The test is the first against the last period of a burst, a change of the burst length, and the low-bias resistance right after the burst. The spike current is the other unknown: 8 to 18 milliamperes, depending on the assumed low resistance state, is about ten times the largest current the device has carried, 1.7 milliamperes. Whether that is safe I do not know; the short burst is the protection, as in the group's own runs. On the bench the frequency would be read accurately, but the spike heights would not match the model: a saved record of 760 points under-samples a spike of about 110 nanoseconds, and the height, 0.4 to 0.9 volts on channel one, depends on the low resistance state at milliampere currents, which we never measured. The frequency is proportional to one over the capacitance plus the cable capacitance: 104, 54 and 26 kilohertz for 0.47, 1 and 2.2 nanofarads; so one over the frequency against the capacitance is a line whose intercept gives the cable capacitance. A burst of at most 546 microseconds, the 16 thousand points of the generator at 30 megasamples per second, holds about 29 periods; the group uses about 50 periods per run, to avoid degradation. The circuit, the burst and the read-out on a 50 ohm shunt are the lab manual's, Figure III.5.1; the group's own fast arrangement is in-line, with the capacitor across the device, so there the scope sees the device current plus the capacitor current. With a tenth of a nanofarad it would be only about five times higher, because the cable stays in parallel; the cable sets the limit before the device does. The device limit is its recovery, around a tenth of a microsecond for device 2p2. In the group's paper on such oscillators, in epitaxial films on sapphire and with the resistor a few millimetres from the device, the frequency reached 167 megahertz; I read this number from the arXiv version.`,
  },
  // ------------------------------------------------------------------ 21 (was 17)
  {
    kind: "wide_figure", section: "Outlook",
    title: "Coupled oscillators settle into phases that encode the answer",
    fig: "oscillator_to_computer.png",
    takeaway: "Coupled VO₂ oscillators coloured maps (3–6 nodes) and solved Max-Cut (4–9 nodes) [5]",
    source: "Own drawing (sketches) · *C*_{c}: coupling capacitor · Max-Cut: split a graph in two, cutting the most edges · [5] Maher et al. 2024: Max-Cut with injection locking; device at 220 K",
    notes: `[0:40]
Oscillators become a computer when they are coupled: their phases settle into a pattern that encodes the answer. [cut 1: The picture goes from our switch to one oscillator. Two of them, joined by a suitable capacitor, lock half a period apart. In a network, neighbours push their phases apart, so the phases colour the graph.] Maher and co-workers coupled up to nine such oscillators: they coloured maps and solved Max-Cut, the splitting of a graph in two. Let me sum up.`,
  },
  // ------------------------------------------------------------------ 22 (was 29)
  {
    kind: "wide_figure", section: "Outlook",
    title: "From our switch to a neuron and to Ising machines",
    fig: "neuron_analogy.png",
    takeaway: "One VO₂ device and a capacitor: integrate, fire, reset · 3.9 nJ stored per spike at 1 nF",
    source: "Own drawing (waveforms are sketches, not measured) · Yi et al. [4] (brain: ≈ 5.6 fJ per synaptic event) · Maher et al. [5] · Mohseni et al., Nat. Rev. Phys. 4, 363 (2022)",
    notes: `[backup]
Answers the questions: how does this switch become a neuron, how much energy would one spike cost, and how do such oscillator networks relate to quantum hardware?
Short answer: the capacitor integrates, the switch fires and resets. With 1 nanofarad the capacitor stores about 4 nanojoules per spike: the energy is set by the capacitor and the voltage swing, not by the vanadium dioxide. The link to quantum hardware is the shared Ising energy function, not quantum physics.
The picture compares a biological neuron with our circuit in three steps. The input current charges the capacitor, as the inputs raise the membrane potential: integrate. At the set voltage the device turns metallic and discharges the capacitor: fire. At the reset voltage it turns insulating again: reset. Yi and co-workers built a neuron from two such devices and showed 23 biological firing patterns. With one nanofarad our circuit would store about 3.9 nanojoules per spike: one half of the capacitance times the difference of the squares of the set and the reset voltage. Three energies must not be mixed: these 3.9 nanojoules stored in the capacitor, about 5 to 6 dissipated in the device per period, and about 15 drawn from the supply. All three are set by the external capacitor and the voltage swing, not by the vanadium dioxide, so the route to small energies is a small capacitance. The estimate for the brain, 5.6 femtojoules, is the power of the whole brain divided by a count of synaptic events; a single action potential costs picojoules. Now the link to Ising machines. The network of the outlook slide colours a graph with several phases. For Max-Cut, a signal at twice the oscillation frequency makes the phases binary, zero or pi, and then the network minimises an Ising energy. Quantum annealers and optical coherent Ising machines minimise the same energy function, so the same problem can be given to all of them. But I would not oversell the link: an oscillator network uses classical phase dynamics and noise, not tunnelling or superposition, and the reviews find that classical digital solvers are still the best on the common benchmarks. What the oscillators promise is a cheap machine without a cryostat, although the devices of Maher and co-workers ran at 220 kelvin, because the voltage window in which they oscillate shrinks at room temperature.`,
  },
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
  // >>> EXPANSION SLIDES GO HERE (before the summary) <<<
  // ------------------------------------------------------------------ 23 (was 18)
  {
    kind: "summary", section: "Summary",
    title: "Summary: a volatile VO₂ threshold switch that heats itself",
    items: [
      { fig: "thumb_loop.png", fallback: "iv_loop_r5c5.png", head: "A volatile threshold switch", text: "on at 2.79 ± 0.09 V, off at 0.29 ± 0.03 V (mean of four loops)" },
      { fig: "thumb_rt.png", fallback: "rt_r5c5.png", head: "Transition at 61 ± 1 °C", text: "the resistance falls about 10^{3}-fold; 58 ± 1 °C on cooling" },
      { fig: "thumb_thermometer.png", fallback: "thermometer_teff_power.png", head: "A thermal set would need a hot spot", text: "Joule heating 60 ± 6 K/mW; mean only 44 ± 1 °C at the set" },
      { fig: "thumb_recovery.png", fallback: "relax_2p2_recovery.png", head: "Device 2p2 (supervisor's data)", text: "set ≤ 30 ns at 4 to 5 mW; recovery 0.1 to 1 µs (readout 0.6 to 2 V)" },
    ],
    source: "Own measurements: R5C5 (one of five devices, one thermal cycle), 5 and 12 Nov 2026 · dynamics: " + SUP_SHORT,
    notes: `[1:00]
To sum up: a vanadium dioxide switch has what the firing part of a neuron needs: a threshold, and a reset of its own. First, the loop: on at two point eight volts, off at zero point three. Second, the transition: the resistance falls a thousandfold at sixty-one degrees. Third, the heat: the device is its own thermometer, and a thermal set would need a hot spot. Fourth, the dynamics of device two p two, from our evaluation of our supervisor's data. The set time is below thirty nanoseconds; the recovery takes a tenth of a microsecond at low readout. Next comes the oscillator: the model says about fifty-five kilohertz, between forty and seventy. Then we couple two of them.`,
  },
  // ------------------------------------------------------------------ 24 (was 19)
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
I thank my lab partner, Mariana. I thank our supervisor, Zsigmond Pollner, for the guidance and for the data of device two p two. I thank András Halbritter and Tímea Török, and the Nanosensors Laboratory for the samples. Thank you for your attention. I am happy to take your questions.`,
  },
];

// ====================================================================== backup slides (for the discussion)
const backup = [
  // ------------------------------------------------------------------ backup 25 (was 21)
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
  // ------------------------------------------------------------------ backup 26 (was 22)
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
  // ------------------------------------------------------------------ backup 27 (was 23)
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
  // ------------------------------------------------------------------ backup 28 (was 25)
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
The table lists the four measurements of the reference resistor. With the 4 volt range the transmitted signal was only four digitisation steps high; with the 80 millivolt range the step is fifty times smaller. The plus or minus 1.1 kilo-ohms of the first row is the error estimate from one digitisation step; the 40 percent on the methods slide is the scatter of the single points. The figure on the right is the throughput test with both needles on one pad: the transmitted pulse is a copy of the reference, 7 nanoseconds later, and the ratio is 0.98 plus or minus 0.01. For the supervisor's data set we used 0.96, as in our report. The pulsed value is 2.5 percent below the DC value. Our report gave it plus or minus 0.06 kilo-ohms, from the formula under the table, which made the gap look like two standard deviations. That estimate left out a term that the report itself names: the throughput was measured with channel one on another vertical range than the resistor, and the data sheet of the oscilloscope gives each range a gain accuracy of 1.5 percent. With this term, and the tolerance of the terminators, the pulsed value is 5.04 plus or minus 0.09 kilo-ohms, and the gap to DC is 1.4 standard deviations: explained by the budget. The DC value itself is good to about 0.03 kilo-ohms if the two inputs of the acquisition card differ in gain by their specified bound. The zero level matters too: without the zero correction we would get 5.19 kilo-ohms, and its agreement with DC would be a coincidence. Why does the resistor read above its nominal 4.7 kilo-ohms? The pulsed value is 7 percent above, the DC value and the multimeter 10 and 11 percent. But these two are not independent: the series resistor of the DC circuit and the needle reading come from the same handheld meter. A common scale error of that meter of about 3 percent would reconcile all three values; this is a hypothesis. Contacts do not explain it: with both needles on one pad the throughput allows at most about 2 ohms in series. So the resistor itself seems to be about 7 percent high; a four-wire reading with a calibrated meter would settle it. For a device of 51 kilo-ohms only two thousandths of the pulse are transmitted, 0.4 to 0.8 millivolts for the after-pulse and the pre-pulse, so the zero correction is essential there and the error is about ten percent.`,
  },
  // ------------------------------------------------------------------ backup 29 (was 26)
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
  // ------------------------------------------------------------------ backup 30 (was 30)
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
    source: "Own data and analysis: R5C5, 5 and 12 Nov 2026; device 2p2: supervisor's data (Zs. Pollner), 22 Oct 2026 · pulse powers are given as ranges, without a ± (backup 22)",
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
