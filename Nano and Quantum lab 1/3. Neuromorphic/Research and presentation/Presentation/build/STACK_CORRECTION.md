# Stack correction (25 Nov): what the deck editor needs to know

The fact: the lab manual documents the stack of our devices in Fig. I.3.1b (p. 4): Pt (60 nm) on Ti (5 nm)
electrodes, gap about 30 nm, VO2 film 50 nm, on SiO2. Not stated: how the film was made (oxidised vanadium or
sputtered), what lies under the SiO2, and the age of the chip. An earlier consistency pass wrongly said the
stack and substrate were "not documented"; the research chapters and notes are now corrected.

## deck_spec.js (not edited by me)

No sentence in deck_spec.js repeats the error. Checked:
- Slide 6 (head "Two electrodes, gap ≈ 30 nm", text "on a VO₂ film about 50 nm thick"; source "Own drawing after
  the lab manual (Fig. I.3.1b)"; notes "two platinum electrodes on the film"): correct, keep.
- Backup slide 28 (source "published devices: Au/Ti electrodes on VO₂/V₂O₅"; notes "The stack is also different:
  the published devices have gold on titanium electrodes on a vanadium pentoxide underlayer"): correct, keep.
  Optional, if you want to name our stack in that note: "Ours, by the manual's Figure I.3.1b, are platinum on
  titanium on 50 nanometres of vanadium dioxide on silicon dioxide."
- No "silicon substrate", "Si substrate", "not documented" or "undocumented" anywhere in the file.

One related point, not the stack error, for your judgement: slide 13 notes (line ~195) say "Our transition is
7 kelvin lower, which is normal for this kind of film: the group's published nanogap device switches at 66 and
59 degrees, its thermally oxidised films near 56 and 44." The manual does not say our film is thermally oxidised
vanadium (the chip name VO2_Sp_150804_chip4 may point to sputtering). A safer wording:
"Our transition is 7 kelvin lower, which lies in the range of the group's films: their published nanogap device
switches at 66 and 59 degrees, their thermally oxidised films near 56 and 44; how our film was made we would ask."
The takeaway on line ~192 ("In the range of this film type: ...") is fine as it stands.

## Slide 6 picture: assets/device_nanogap.svg / .png (changed)

The cross-section labelled the bottom layer "Si substrate", a layer the manual's figure does not show (it ends
at the SiO2). The label is now two lines, "substrate" / "(not shown in the manual)" (font 44 / 32 px); nothing
else changed. Pt 60 nm, Ti 5 nm, gap ≈ 30 nm, VO2 50 nm and SiO2 agree with the manual. Re-rendered with
rsvg-convert at the same size, 1488 x 1104 px. The generator was changed the same way, so a rebuild keeps it:
build/schematics/make_schematics.py (label) and build/schematics/register_assets.py (source note no longer says
the Si layer follows LAB_CONTEXT). Rebuild the deck to pick up the new PNG.

## AUTHOR_NOTES.md (changed)

Question 6 used to end "If you know the stack of chip VO2_Sp_150804_chip4, say it." It now says the stack is in
the manual (Fig. I.3.1b) and asks the supervisor only how the film was made and how old the chip is.
NUMBERS.md (slide 6 row) and STORYLINE.md: correct, unchanged.
