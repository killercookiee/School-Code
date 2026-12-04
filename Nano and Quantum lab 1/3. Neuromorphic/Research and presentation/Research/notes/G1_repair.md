# G1 repair (25 Nov 2026)

## What was added
- New subsection **"The voltage on R5C5 during its pulse"** (`\label{G1:sec:vdev}`, end of Synthesis), with table `G1:tab:vdev` and figure `G1:fig:vdev` (`figures/G1/G1_pulse_voltage.png`, script `analysis/G1/G1_pulse_voltage.py`, which reads the raw shot files the same way `make_figures.py` does). It covers:
  - what the entered amplitude means: the Siglent Load setting only rescales the displayed amplitude, and the output impedance is always 50 ohm (user manual EN01J, printed pp. 13, 17, 98). The lab manual never defines the entered amplitude in words; the evidence is `awg_load_ohm=50` in every file header, the manual's Fig. III.4.1c, and our checks.
  - the load-setting test: CH2/entered = 1.003-1.017 in 26 shots (HiZ would give 0.5), and same-pad CH1/CH2 = 0.992.
  - three routes to the device voltage:
    - A, generator scaling: 9.05 +- 0.09 V.
    - C', CH1 with the raw pre-pulse ratio: 4.51 +- 0.26 V in, i.e. 9.0 +- 0.5 V on the device. This is a consistency check only: the pre-pulse overshoot (+19 %), the slow tail (+5 %) and the unknown R fall partly cancel. With the two measurable biases removed it becomes 10.2 V, which is the CH1 upper bound.
    - C, CH1 with R <= R_low: at most 10.45 V.
  - the hard limits: the CH2 clip gives at least 5.1 V, and the generator maximum (2 x 5.07 V) gives at most 10.1 V.
  - why CH2 clipped: 500 mV/div, saturating at 2.56 V. This is also the fix for next time.
- Comparison with G2b: G2b gives 9.01 V and G1 gives 9.05 V. The 0.4 % difference comes from the choice of pre-pulse window, and both values are inside the 1 % uncertainty. The same is stated in the chapter.
- New `\source` blocks for the Siglent user manual, the YAGEO RC_P data sheet (marking convention, TCR) and the KOA ESD note. All three are hand-written bib entries with `note = {no DOI}`; the PDFs are in Research/papers.
- A Task 1 paragraph in the ourlab box. It lists the candidate causes with numbers:
  - Contacts: at most 1.7 ohm from the same-pad throughput; the whole metallic circuit is 60 ohm.
  - Marking: the photo shows 4701, i.e. 4.70 kOhm in the 1 % class. That excludes an E24 5.1k mix-up, but not a wrongly fitted part.
  - TCR: a 10 % shift would need 500-1000 K.
  - ESD damage: plausible, cannot be tested.
  - Examiner-proof sentence: the method agrees with the multimeter to 0.6 %, so the part is not 4.7 kOhm.
- Other changes in the chapter:
  - Takeaway 6 is new and gives the voltage band.
  - The ourlab Pulses paragraph was corrected: I = 0.164 mA from the measured CH1 instead of 0.18 mA, and the 12(3) % R drop of G2b replaces "holds to 10 %".
  - A talk sentence on the resistor was added.
  - The QA on cycle counts was replaced by the "9 V or 4.5 V?" QA, to stay at 6 QAs.
- notes/G1.json updated: summary, key_numbers, sources, figure, exam questions, doubts.

## Key result
On R5C5 the 4.5 V-entered pulse delivered 9.0 +- 0.1 V (0.164 mA, 1.5 mW). The transmitted channel is consistent with it and by itself caps the voltage at 10.2 V. The HiZ "only 4.5 V" reading is excluded. Without trusting the generator's linearity, the data bound the voltage to 5.1-10.1 V, so open point 4 must be explained with about 9 V, at most 10 V. B4, B8 and G3a can cite Section G1:sec:vdev.

## What I could not do
- CH1 alone gives no lower bound on the voltage (it measures the current, and R during the pulse is the unknown). The single unclipped edge point gives 3.9-5.0 V in and is too weak to use.
- The cause of the SMD offset is not identified. Damage (e.g. ESD) is plausible but untested, the maker of the part is unknown, and the KOA ESD data are for thick film while the manual calls our part thin film.
- CH1 cannot confirm the 9.0 V independently: removing the measurable biases from its pre-pulse ratio reproduces only the upper bound.
- check_chapter.sh G1 ends with "CHAPTER HAS PROBLEMS" only because `\ref{ch:G2b}` is undefined in the single-chapter build (expected cross-chapter reference). There is no other error, citation warning, missing file or overfull line. The new pages 1 and 9-13 were viewed.
