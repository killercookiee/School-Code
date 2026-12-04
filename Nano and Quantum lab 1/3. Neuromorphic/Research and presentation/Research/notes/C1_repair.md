# C1 repair (25 Nov 2026): consolidated Task-5 frequency estimate

## What was added
- New subsection 1.3.1 "Consolidated estimate for the Task-5 design" (`\label{C1:sec:consolidated}`, end of Synthesis, before the ourlab box):
  - Table C1:tab:consolidated: the estimates of the report, C1, C2, C4, E1, G3a (fast, slow, thermal set rule), G3b and G3c, each with its assumptions (HRS leak, cable C_p, thermal reset, set rule V/T), plus two of my own recomputations (bench topology, 100 pF cable).
  - Consolidated number with the arithmetic shown, the dominant uncertainty, and two scenarios outside the range (slow cooling, thermal-runaway set).
  - A paragraph on the manual's bench circuit (Fig. III.5.1): the 50 ohm AWG source plus RS, the 50 ohm shunt on CH1 in series with the device, the expected CH1 amplitude and the AWG amplitude convention. It refers to Chapter~\ref{ch:W1} for the bench details.
  - Figure C1:fig:consolidated (`figures/C1/C1_consolidated.png`): every estimate as a point with its range, the consolidated band and the report's 100 kHz line.
  - One sentence for the talk.
- Script `Research/simulations/C1_consolidated.py`, with all arithmetic printed in `C1_consolidated_output.txt`.
- Updated:
  - takeaway 2;
  - the "Our Task 5 design" row of Table C1:tab:osc and the Synthesis sentence;
  - the ourlab box: the consolidated value, the corrected "A practical check" (amplitude convention now resolved), the 2p2 attribution of t50 (weak_claims item) and the talk sentence;
  - two new Likely questions;
  - notes/C1.json: summary, six key_numbers, the figure, one exam question and one doubt.
- No new literature citations: every new number is either computed from our raw data and the lab report values or taken from the other chapters of this file (cited by `\ref`).

## Key result
The seven models that include the HRS leak give f = 58 kHz (SD 3.9 kHz) for RS = 10 kOhm, C = 1 nF and V0 = 4 V EMF, with a range of 45-70 kHz. The dominant uncertainty is the measured Vset drift (dlnT/dlnVset = 3.3); the report's 100 kHz is 1.5 times too high. The measurement program's amplitudes refer to a 50 ohm load: in every file header `awg_load_ohm=50`, and an entered 0.400 V read 0.3995 V on CH2. So V0 = 4 V means entering 2.0 V. Entering 4 V gives 8 V EMF, above the 7.06 V edge, and the device would latch in the LRS.

## What I could not do
- check_chapter.sh C1 prints "CHAPTER HAS PROBLEMS" only because of undefined cross-chapter references (ch:C2, C4, E1, G3a, G3b, G3c, W1), which the brief says are expected. A build with those references replaced by plain text printed CHAPTER OK, and the file was then restored with the references in place.
- W1 did not exist yet, so its numbers could not be cross-checked. The bench paragraph keeps to what changes the frequency estimate. W1 should confirm the factor 2 between the entered amplitude and the EMF, and the CH1 range.
- The CH1 spike amplitude (0.28-0.91 V) depends on the LRS model at mA currents that were never measured (myDAQ limit 2 mA).
- R5C5's own relaxation time was never measured, so the slow-cooling scenario (27 kHz) is only argued against using device 2p2.
- The thermal-runaway variant (no oscillation below 4.5 V) cannot be decided from one DC loop. It would need Vset measured with two different series resistors.
