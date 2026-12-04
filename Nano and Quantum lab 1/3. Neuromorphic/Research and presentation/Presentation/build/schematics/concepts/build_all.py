"""Build the seven concept graphics (SVG + PNG in Presentation/assets), the contact sheet
assets/_contact_concepts.png and their entries in assets/ASSETS.json.

    /Users/killercookie/neuro_venv/bin/python build_all.py            # everything
    /Users/killercookie/neuro_venv/bin/python build_all.py --no-json  # graphics and sheet only
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import c1_von_neumann
import c2_synapse_neuron_iv
import c3_crossbar
import c4_neuron_analogy
import c5_vo2_transition
import c6_oscillator_to_computer
import c7_three_families
from kit import ASSETS

MODULES = [c1_von_neumann, c2_synapse_neuron_iv, c3_crossbar, c4_neuron_analogy, c5_vo2_transition,
           c6_oscillator_to_computer, c7_three_families]
SCRIPTS = "Presentation/build/schematics/concepts/"
OWN = "own drawing (hand-written SVG beside the PNG); "
V2 = "task_2_measurement/task_2_switch_sweep_r5c5.txt, task_2_switch_sweep_r5c5_3cyc.txt"

ENTRIES = [
    {"file": "von_neumann_vs_neuromorphic.png", "kind": "schematic", "size": "wide",
     "shows": "Left: the conventional (von Neumann) computer, processor and memory as separate blocks joined by a "
              "narrow bus over which data is shuttled back and forth. Right: a neural network, where the neurons "
              "(circles) compute and the synapses (lines, thickness = weight) store, so memory and computing are in "
              "the same place.",
     "quantities": [],
     "numbers": {},
     "source": OWN + "idea after the lab manual, introduction section 1. No numbers on purpose (they come from the "
               "research). Colour code: Sky = element that computes, Amber = stored information.",
     "script": SCRIPTS + "c1_von_neumann.py"},
    {"file": "synapse_vs_neuron_iv.png", "kind": "schematic", "size": "wide",
     "shows": "Two sketched I-V characteristics on the same axes: a non-volatile bipolar memristor (set at positive, "
              "reset at negative voltage, both states stable at zero voltage: an artificial synapse that stores a "
              "weight) and a volatile threshold switch (set at V_set, back at a smaller V_reset of the same polarity, "
              "only the HRS at zero voltage: an artificial neuron or oscillator).",
     "quantities": ["V: voltage on the device (sketch, no scale)", "I: current through the device (sketch, no scale)",
                    "V_set: voltage where the device switches from the HRS to the LRS",
                    "V_reset: voltage where it switches back to the HRS",
                    "HRS / LRS: high / low resistance state (Cold / Hot)"],
     "numbers": {},
     "source": OWN + "idealised sketch with vertical transitions (no series resistor), NOT our data: the measured "
               "loop is iv_loop_r5c5.png. Idea after the lab manual, Figs. I.2.1 and I.3.1c.",
     "script": SCRIPTS + "c2_synapse_neuron_iv.py"},
    {"file": "crossbar_product.png", "kind": "schematic", "size": "half",
     "shows": "A 3 x 3 memristor crossbar: voltages V_1..V_3 on the horizontal top lines, a memristor of conductance "
              "G_ji at every crossing, currents I_1..I_3 collected on the vertical bottom lines, so that "
              "I_j = sum_i G_ji V_i: one matrix-vector product in one step (Ohm and Kirchhoff).",
     "quantities": ["V_i: voltage on top line i (V)", "I_j: current in bottom line j (A)",
                    "G_ji: conductance of the memristor between top line i and bottom line j (S)"],
     "numbers": {},
     "source": OWN + "idea and index convention after the lab manual, Fig. I.2.2 (I_2 = G_21 V_1 + G_22 V_2 + G_23 V_3).",
     "script": SCRIPTS + "c3_crossbar.py"},
    {"file": "neuron_analogy.png", "kind": "schematic", "size": "wide",
     "shows": "Integrate, fire, reset in two rows: the biological neuron (inputs raise the membrane potential, the "
              "threshold is reached, a spike leaves and the potential resets) and the circuit of one VO2 threshold "
              "switch parallel to a capacitor C (the input current charges C, at V_set the VO2 turns metallic and "
              "discharges C, at V_reset it turns insulating again), each with its trace against time.",
     "quantities": ["V_bias: voltage on the capacitor and on the VO2 device (V)", "I_in: input current",
                    "I: current through the VO2 device", "C: capacitor parallel to the device",
                    "V_set, V_reset: set and reset voltage of the device (V)", "t: time (sketch, no scale)"],
     "numbers": {"V_set": "2.79 +- 0.09 V", "V_reset": "0.29 +- 0.03 V"},
     "source": OWN + "V_set and V_reset from own data: " + V2 + " (mean of 4 loops of device R5C5). The waveforms "
               "are sketches, NOT measured: the oscillator task was not done. Neuron drawn as a schematic "
               "(level in the cell body = membrane potential), idea after the lab manual, Figs. I.1.1 and I.3.3.",
     "script": SCRIPTS + "c4_neuron_analogy.py"},
    {"file": "vo2_transition.png", "kind": "schematic", "size": "half",
     "shows": "The insulator-metal transition of VO2: below about 67 C (340 K) the monoclinic insulator (V atoms in tilted "
              "pairs along the chain, electrons localised on the pairs), above it the rutile metal (V atoms evenly "
              "spaced, electrons delocalised along the chain); under them resistance against temperature with the "
              "hysteresis loop and a jump of several orders of magnitude.",
     "quantities": ["R: resistance (log scale, sketch)", "T: temperature"],
     "numbers": {"transition temperature of bulk VO2": "340 K, about 67 C (Pouget 2021; the lab manual rounds to 68 C)"},
     "source": OWN + "sketch, NOT our R(T) data (ours: rt_r5c5.png, 60.7 C on heating). 67 C = 340 K as in the reviews (the lab manual rounds to 68 C); "
               "atomic picture exaggerated (pairing and tilt), one chain only.",
     "script": SCRIPTS + "c5_vo2_transition.py"},
    {"file": "oscillator_to_computer.png", "kind": "schematic", "size": "wide",
     "shows": "The outlook in four steps: one device (threshold switch, its I-V loop), one oscillator (device with "
              "series resistor and parallel capacitor, sawtooth voltage: relaxation oscillator), two oscillators "
              "joined by a capacitor (phase locking, here half a period apart), and an oscillator network whose "
              "phases colour a graph so that neighbours differ (phases encode the solution).",
     "quantities": ["V_bias: voltage on the device (V)", "I: current through the device",
                    "V_0: supply voltage", "R_S: series resistor", "C: capacitor parallel to the device",
                    "C_c: coupling capacitor", "V_set, V_reset: set and reset voltage", "t: time (sketch, no scale)"],
     "numbers": {},
     "source": OWN + "all waveforms are sketches (the oscillator was not measured). Step 4: a generic 7-node graph "
               "with three phases, idea after the map-colouring example of the lab manual, Fig. I.3.4.",
     "script": SCRIPTS + "c6_oscillator_to_computer.py"},
    {"file": "three_families.png", "kind": "schematic", "size": "half",
     "shows": "Three families of neuromorphic hardware as cards: in-memory computing (non-volatile memristor "
              "crossbars: the synapses), spiking neurons (volatile threshold switches or CMOS: the neurons) and "
              "oscillator computing (networks of coupled oscillators: physics solves the problem); the second and "
              "third carry the marker 'this lab'.",
     "quantities": [],
     "numbers": {},
     "source": OWN + "no numbers. The split into three families is the talk's own ordering of the field.",
     "script": SCRIPTS + "c7_three_families.py"},
]


def contact_sheet():
    names = [m.NAME for m in MODULES]
    ims = {n: Image.open(os.path.join(ASSETS, n + ".png")).convert("RGB") for n in names}
    wide = [n for n in names if ims[n].width > 2000]
    half = [n for n in names if ims[n].width <= 2000]
    th, pad, lab = 500, 36, 46
    font = ImageFont.truetype(os.path.join(ASSETS, "fonts", "Inter-Medium.ttf"), 26)
    rows = [wide[0:2], wide[2:4], half]
    thumbs = {n: ims[n].resize((round(ims[n].width * th / ims[n].height), th), Image.LANCZOS) for n in names}
    W = max(sum(thumbs[n].width for n in r) + pad * (len(r) + 1) for r in rows)
    H = len(rows) * (th + lab + pad) + pad
    sheet = Image.new("RGB", (W, H), "#CBD2DC")
    d = ImageDraw.Draw(sheet)
    y = pad
    for r in rows:
        x = (W - sum(thumbs[n].width for n in r) - pad * (len(r) - 1)) // 2
        for n in r:
            sheet.paste(thumbs[n], (x, y + lab))
            size = "wide" if n in wide else "half"
            d.text((x, y + 6), f"{n}  ({size}, {ims[n].width} x {ims[n].height})", fill="#13233A", font=font)
            x += thumbs[n].width + pad
        y += th + lab + pad
    out = os.path.join(ASSETS, "_contact_concepts.png")
    sheet.save(out)
    return out


def update_assets_json():
    """read ASSETS.json again, put our entries in (replacing older versions of them), write it back"""
    path = os.path.join(ASSETS, "ASSETS.json")
    data = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    ours = {e["file"]: e for e in ENTRIES}
    seen = set()
    out = []
    for e in data:
        if e.get("file") in ours:
            out.append(ours[e["file"]])
            seen.add(e["file"])
        else:
            out.append(e)
    out += [e for e in ENTRIES if e["file"] not in seen]
    tmp = path + ".concepts.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)
    return len(out)


if __name__ == "__main__":
    for m in MODULES:
        print(m.build())
    print(contact_sheet())
    if "--no-json" not in sys.argv:
        print("ASSETS.json entries:", update_assets_json())
