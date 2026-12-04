# Review: layout, speaker notes, flow (deck_spec.js, renders slide-01 to slide-34)

Method: looked at every render (28 main slides full or sheet size, backup on the sheet), read all 28 notes, ran
make_script.py ("every note fits its budget"), checked label order and words with a script. No file of the deck was edited.
Sorted by severity (1 = fix before tonight, 2 = should fix, 3 = polish).

## Severity 1

1. **Whole deck, time.** Budgets total 26:30, notes 3078 words = 25:39 at 120 wpm, for a 20:00 slot (the integration report says
   the same). In addition, slides 8, 10, 12, 16, 17, 19 use 95 to 100 % of their budget, so there is no time to point at the figure.
   Fix: decide now. Recommended cut to about 20:30: move slides 11, 13, 18, 20 to backup (-2:40), merge 22 into 21 (-0:50) and drop
   slide 25 to backup (-0:45), keeping 23 and 24 (together 1:30) as the only simulation slides; that gives about 21:00. Then set the
   notes of 16 and 17 to 1:20 each by deleting their Numbers line, and keep "Next" bridges across the gaps (see item 9).
   If slides are only skipped live, the "Next" lines of 10, 12, 17, 19 must still read correctly (10 -> 12, 12 -> 14, 17 -> 19, 19 -> 21).

2. **Slide 22 (title and note do not match the figure).** Title says "and to Ising machines", but the slide shows only the neuron
   analogy and the circuit. The note Meaning and Result lines ("the wiring is the problem", "Max-Cut needs injection locking at 2x
   ... Ising machine") talk about things that are not on the slide and repeat slide 21. The note also never explains the right panel
   (membrane potential against time, numbered 1 2 3; sawtooth between 0.29 V and 2.79 V with orange spikes; current spikes below).
   Fix title: "From our switch to a spiking neuron". Replace the note body with:
   Message: One VO2 switch and a capacitor behave like a neuron: integrate, fire, reset.
   Picture: Top row, biological neuron in 3 steps: inputs raise the potential, it reaches the threshold, it resets. Bottom row, our circuit, same 3 steps.
   Labels: Blue = VO2 insulating, orange = VO2 metallic and discharging C. Numbers 1 2 3 on the right link the steps to the traces.
   Graph: Right, bottom: voltage on the VO2 rises to V_set, collapses to V_reset, repeats; orange current spikes at each discharge.
   Numbers: V_set 2.79 V, V_reset 0.29 V; 3.85 nJ stored in 1 nF per spike (capacitor only).
   Next: Now two oscillators.   (and swap the order so that 22 comes before 21, see item 8)

3. **Slide 24 note does not match the figure values.** Note says "Green: 40 neurons, 97 to 98 %" and "Amber: 10 % spread". Figure has five
   rows: 88 ± 2 % (grey, no neurons), 98.4 ± 0.9 % (green, ideal rates), 97 ± 2 % (spike counts), 97 ± 3 % (+3 % spread, green), 93 ± 9 %
   (+10 % spread, amber). Fix Graph line: "Grey: no neurons, 88 ± 2 %. Green: 40 neurons, ideal rates 98.4 ± 0.9 %; spike counts 97 ± 2 %;
   with 3 % spread 97 ± 3 %. Amber: 10 % spread 93 ± 9 %. Bars = SD over 10 seeds." Also the Message "switch plus 1 nF spikes" is broken:
   "Simulated, not measured: our measured thresholds plus a 1 nF capacitor give spikes whose rate grows with the input current."
   Add "Next:" (slide 23/24 have none): "Next: How these relate to quantum machines." (if 25 stays) or "Next: What to measure next." (if 25 moves to backup).

## Severity 2

4. **Slide 16, title two lines and too long** (also crowds the figure headings). Fix title: "Task 4 · A 333 ns pulse needs far more power than DC".
   The bottom paragraphs under the figures are about 11 pt: shorten the right caption to "5 V entered, 3.8 to 4.7 mW: R halves within one 10 ns sample
   after 30 ns on the flat top. 4 V, 2.3 to 2.9 mW: no switch." (delay and s.d. are in the note).
   **Slide 16 note**: has "Labels:" twice and "Axes:" after "Whose data:". Fix order: Message, Picture/Labels (left, one line), Graph, Whose data,
   Axes, Labels (right), Numbers, Next. Merge the two Labels: "Labels: Left: one shot on R5C5, V_trans in mV against time in µs; black = measured,
   green dashed = constant 51 kΩ, edge spikes not used for R. Right: ..." and put the right-panel Labels after Axes under the label "Labels" only once
   (use "Picture:" for the left-panel set-up sentence: "Left: one shot on R5C5, V_trans in mV against time in µs.").

5. **Slide 18, title two lines.** Fix: "Tasks 2–4 · R5C5 against the group's nanogap devices" (52 characters). The table is readable (about 14 pt); keep.

6. **Slide 17 note order and type size.** Picture (right panel) comes after Meaning; move it directly after Graph. Right panel inside the figure
   ("Where these times stand") has labels around 9 pt equivalent, unreadable from the back; the note carries it, so keep Picture but name the colours:
   "Picture: Right: one log time axis. Top block, 2p2: orange dot = delay 37 ± 5 ns, orange arrow = set within 30 ns, blue bar = recovery 0.12 to 1.05 µs.
   Bottom block, the group: orange bar = set 15 to 30 ps, blue arrow = HRS back within 600 ps. Grey shading = faster than one sample (10 ns)." (The current
   note says "Shaded = faster than one point", which is correct, but the colours are not named.) Cut the 40 words of the Meaning quote of Pollner if time
   is short.

7. **Slide 19 note (199 of 200 words) and the entering voltage.** (a) No slack at all: cut the Result sentence "The report's 90 kHz left out the leak." to the Caveat
   or drop it (it is on the slide). (b) The entered voltage is stated three ways: slide 19 note "enter 2.0 V" with Caveat "Start at about 2.3 V entered",
   slide 19 caption "enter V_e = 2.0 V (with margin: up to 2.5 V)", slide 20 "enter 2.25 to 2.5 V", slide 26 "Enter 2.0 V ... faster at 2.25-2.5 V". Say one rule everywhere:
   "start at 2.0 V entered (E = 4 V, the manual's value); expect a faster, more robust oscillation at 2.25 to 2.5 V". Edit the slide 19 Caveat accordingly.
   (c) The figure's blue zoom panel shows short clipped ticks at the top of each ramp (the spike): add to Labels "Blue ticks at the top = the set spike, clipped in the zoom".

8. **Flow, Outlook (21 to 26) says things twice.** Slide 21 (phases encode the answer, Max-Cut, Maher) and slide 22 (Max-Cut, injection locking, phases) overlap, and slide 23
   says Max-Cut again. Fix: slide 21 = "oscillators lock, phases = answer" (keep), slide 22 = neuron only (item 2), slide 23 = the simulation. Order 22 (neuron, the
   spiking use) can stay after 21 only if its Next reads "Next: Now the other use, neurons"; simpler: order 21, 23 (Max-Cut result right after the idea), 22, 24 (neuron
   story together). Slide 22's Result "That is an Ising machine." should move to slide 21 or 23.

9. **"Next" bridges.** Slide 22 "Next: Our sample programs." is vague (what programs?) and slide 23 and 24 have no Next. Slide 12 "Next: Does the bending follow the power or the
   voltage?" is fine. Slide 13 "Next: Task 4." fine. Slide 15 "Next: the devices." is lowercase and vague: "Next: Now the pulsed measurement on the devices." Slide 8
   "Next: Not every device did this." fine. After slide 21 "Next: Neurons and Ising machines." must be rewritten once 22 is renamed (item 2): "Next: Our switch as a neuron."
   Slide 25 "Next: what to measure next." fine but lowercase; capitalise.

10. **Slide 20 note ignores half of the slide.** The left table (R_S, EMF window, behaviour at 2.0 V: 2.17 kΩ stable LRS, 4.7 kΩ stable LRS, 10 kΩ oscillates, 22 kΩ stable HRS)
    is not named in the note. Add: "Picture: Table, left: for each R_S, the EMF window in which the circuit oscillates; only 10 kΩ oscillates at 2.0 V entered. Right: load lines on our loop."
    Also this slide repeats "R_S > 4.3 ± 0.2 kΩ" from slide 19 (integration report). If 20 is moved to backup (item 1), slide 19 already carries the number.

11. **Slide 26 note unclear for a speaker.** Result line "Task 5 at 2.0 V entered: about 55 kHz, watch for drift. Pulses to 10 V. Coupled oscillators." lists the four measurements as fragments, and
    measurement 1 (loops at 3 or 4 stage temperatures) appears only in Graph. Fix: "Result: 1. Loops at 3 or 4 stage temperatures: test of the thermal set. 2. Build the
    oscillator, start at 2.0 V entered. 3. Pulses up to 10 V on the device. 4. Two coupled oscillators." Message and Labels start lowercase: capitalise.
    Number "0.13 mW at 50 °C" belongs to the pink line: say "pink dot 0.13 mW = more than heat" (it is already; keep).

12. **Slide 27 (Summary) note.** No "[pause]" although it opens a new part (slide 21 has one); add "[pause] " before "Message:". The card for Task 5 / the oscillator is missing
    from the four mini-figures, but the bottom band carries it; fine. The title says "a volatile VO₂ threshold switch that heats itself", which is stronger than slides 12 and 13
    ("hot spot inferred, a field contribution not excluded"). Fix title: "Summary: a volatile VO₂ threshold switch, mostly heat-driven". Also add a Next: "Next: Thank you."

13. **Slide 11 and 5 type too small in the figure.** Slide 11 left figure: the green annotations ("the group's oxidised V films ...", "stress-free crystal 65.0 °C") are about 8 pt equivalent;
    right panel fit labels about 8 pt. Slide 5: the top right sketch labels ("monoclinic, below about 67 °C", "V atoms evenly spaced") are about 7 pt. Fix: if slide 11 stays, regenerate
    the left panel in `wide`/`half` at the style sizes (13 pt annotations) and drop two of the four green labels (keep bulk 340 K and the group's nanogap). Slide 5: enlarge the sketch by
    one third or drop its sub-labels (the left text already says it).

14. **Slide 6 colours vs note.** Note Labels says "Blue = insulating VO2. Orange = heated active volume", but the figure also shows gold for Pt electrodes. Add "Gold = Pt electrodes." Keeps "orange" from being confused with the gold of Pt.

15. **Slide 7 note.** "Result: Set-up and multimeter agree: exact, but slow." "Exact" is an overclaim. Fix: "Result: Set-up and multimeter agree within 0.03 kΩ. The DC method is accurate, but slow: 150 ms per point."

## Severity 3

16. **Slide 25 note.** "Graph:" is used for a text diagram (blue cards); change to "Picture:" and move the label vocabulary: Message, Picture (left to right ...), Labels, Result ("blue cards: annealer trained as neural network, 88.8 %; Kerr cat qubit; quantum reservoir;
    memristors at 4.2 K"), Caveat. Message starts lowercase: "Oscillator networks and quantum machines minimise one Ising energy; the physics differs." Slide 25 is the weakest link to the lab data: first candidate to move to backup.

17. **Label order (vocabulary).** Slide 7 (Set-up after Picture; fine), slide 15 (Axes after Labels: put Axes before Labels), slide 19 (Labels after Numbers: swap), slide 27 (Whose data before Meaning), slide 28 (Whose data before Set-up) are slightly out of the stated order. Harmless, but easy: move the lines.

18. **Numbers spelled as words in notes**: "two devices", "five tasks", "Three pulses per shot", "twice", "two 50 Ω lines", "two joined by a capacitor", "eight of our oscillators", "Four measurements". Use digits where it is a measured or counted quantity: slide 3 "2 kinds of device", slide 15 "3 pulses per shot", slide 23 "8 of our oscillators". (Titles may stay as words.)

19. **Slide 13 note.** Message is good; Labels missing for "best line through 0" (green solid on the right) and the open circles = data: add "Labels: Open circles = data; green solid = linear fit; right: best line through 0 for comparison." Time: 80 of 80 words, so cut "Numbers: Ours needs Vc > 15 V; published 8 to 10 V." from Numbers (it is the slide's bottom band).

20. **Slide 11 note.** Labels: "arrows = group's nanogap device, oxidised films" does not separate the two green arrows: say "Upper green arrow = group's oxidised V films (43 to 57 °C); lower green arrow = group's nanogap, 59.0 to 66.2 °C." Cooling fit E_a 0.26 ± 0.03 and heating fit 0.25 ± 0.01 eV are on the slide but the note gives only "0.24 to 0.26".

21. **Slide 28 (Thank you).** References list in the right column is about 9 pt, unreadable from the back, acceptable for a closing slide; note it is only a reference list. If a question round starts here, add one backup-slide hint: "Questions: backup 29 to 34 are ready" as the last line of the Next (and add 5 words to the 37/50 budget).

22. **Backup notes (slides 29 to 34)** are still long prose ("Answers the questions / Short answer / ..."), 300 to 600 words each. They are not for speaking, but the operator asked for notes in labelled points: if time allows, make each "Questions:", "Short answer:", then "Numbers:" and "Caveat:" lines. The slide 30 body text and slide 32 footnote are about 8 pt: acceptable for backup only.

## Checks that passed
- make_script.py: "every note fits its budget"; 0 "[cut" markers; no markup characters (** or backticks) in the 28 main notes.
- Label vocabulary used correctly in 25 of 28 notes; every note has 3 to 8 lines (slides 15, 16, 17, 19 have 7 to 8: at the upper limit; remove one line each if time is cut).
- Section tracker is correct on every slide (Motivation 1-4, Background 5-6, Task 1 to 5, Outlook 21-26, Summary 27-28), and no figure placeholder is missing.
- Numbers checked against _settled.md: 61/58 ± 1 °C, 2.79 ± 0.09 V, 0.29 ± 0.03 V, 0.26 ± 0.02 mW, 60 ± 6 K/mW, 44 ± 1 °C, 0.201 mW, 9 V / 1.5 to 1.6 mW, 54 to 59 kHz (40 to 70), 3.85 nJ all agree. The 55 kHz in the title and the 54 kHz in the figure are both within the settled "about 55 kHz".
- Main part reads Task 1 to Task 5 in order; Tasks 2 + 3 slides (12, 13) are tagged "Task 3" in the tracker and "Tasks 2 + 3" in the title: consistent.
