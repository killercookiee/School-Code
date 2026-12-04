"""register_assets.py : contact sheet of the measurement schematics and their entries in assets/ASSETS.json.

    /Users/killercookie/neuro_venv/bin/python register_assets.py

ASSETS.json is shared by several scripts: it is read again just before it is written, entries of other
files are kept as they are, and entries with one of our file names are replaced in place (new ones are appended).
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "..", "assets"))
SCRIPT = "Presentation/build/schematics/make_schematics.py"
MANUAL = "own drawing after the lab manual (Neuromorphic_Speclab_updated.pdf)"

ENTRIES = [
    {"file": "device_nanogap.png", "kind": "schematic", "size": "half (round 2: canvas cut to 1488 x 900, the legend box is now a point of slide 6)",
     "shows": "The nanogap device: top view (a flat-ended Pt electrode facing a pointed one across a gap of about 30 nm on the "
              "VO2 film, the active volume in the gap highlighted; schematic, no scale bar) and cross-section through the gap with "
              "the layer thicknesses. The orange volume is the part that is metallic only while the current heats it "
              "(said in the text column of slide 6).",
     "quantities": ["gap: distance between the two Pt electrodes (nm)", "layer thicknesses of Pt, Ti and VO2 (nm)"],
     "numbers": {"gap": "about 30 nm", "Pt": "60 nm", "Ti": "5 nm", "VO2": "50 nm",
                 "electrode width at the gap": "about 1 um (from the SEM image)"},
     "source": MANUAL + ", Fig. I.3.1b (SEM image and layer structure) and Fig. II.6.1c (layout); the layer under "
               "the SiO2 is labelled 'substrate †' ('† not shown in the manual' in the source line of slide 6) because the figure of the manual ends at the SiO2",
     "script": SCRIPT},
    {"file": "device_array.png", "kind": "schematic", "size": "third",
     "shows": "The 5 x 5 array of two-terminal devices on chip VO2_Sp_150804_chip4, each with two 150 um contact pads, "
              "with the row/column naming of the report; R5C5, the device that switched, is marked (bottom right in the microscope view).",
     "quantities": ["R<n>C<m>: device in row n and column m of the array"],
     "numbers": {"array": "5 x 5 devices", "contact pads": "150 um x 150 um", "marked device": "R5C5"},
     "source": MANUAL + ", Fig. II.6.1b, and our microscope photo of the chip (Lab Report/photo_chip.jpg)",
     "script": SCRIPT},
    {"file": "circuit_dc.png", "kind": "schematic", "size": "half",
     "shows": "DC circuit of the I(V) and R(T) measurements: myDAQ output AO0 drives the VO2 device in series with R_S to "
              "ground, AI0 reads the drive voltage and AI1 the voltage on R_S; for the R(T) run the chip sits on a Peltier "
              "stage with the PT-1000 sensor beside it.",
     "quantities": ["V_AI0: drive voltage, read by input AI0 (V)", "V_AI1: voltage on the series resistor, read by input AI1 (V)",
                    "V_bias = V_AI0 - V_AI1: bias voltage on the device (V)", "I = V_AI1 / R_S: current through the device (A)",
                    "R_S: series resistor (kOhm)", "T: temperature of the stage from the PT-1000 beside the chip (C)"],
     "numbers": {"R_S": "2.170 +- 0.005 kOhm (drawn as 2.17 kOhm)", "AO0 current limit": "2 mA (drawn as I <= 2 mA in the myDAQ block)",
                 "myDAQ resolution": "16 bit"},
     "source": MANUAL + ", Fig. III.1.2 and Fig. II.7.1; report Fig. 2a and Eq. 1",
     "script": SCRIPT},
    {"file": "circuit_pulsed.png", "kind": "schematic", "size": "wide",
     "shows": "Pulsed transmission set-up: generator CH1 (50 Ohm output) -> coaxial line -> needle probe -> VO2 device R(t) -> "
              "needle probe -> coaxial line -> oscilloscope CH1 with a 50 Ohm shunt; generator CH2 goes directly to oscilloscope "
              "CH2 (50 Ohm) as the reference V_in; the oscilloscope inputs are labelled with what they read (CH1: V_trans, "
              "CH2: V_in); the shields of the two probe cables are joined by a wire; below, the transmission formula and the "
              "resistance it gives.",
     "quantities": ["V_in: incoming pulse = reference signal on oscilloscope CH2 (V)",
                    "V_trans: pulse transmitted through the device, on oscilloscope CH1 (V)",
                    "R(t): resistance of the device (Ohm)", "Z_0: wave impedance of the lines (Ohm)",
                    "eta: voltage throughput of the probes, V_CH1 / V_CH2 with both needles on one pad"],
     "numbers": {"Z_0": "50 Ohm", "eta": "0.98 +- 0.01", "generator sample": "33 ns (30 MSa/s)", "oscilloscope point": "10 ns",
                 "V_trans / V_in": "eta 2 Z_0 / (2 Z_0 + R) (round 2: with eta, so that R(t) follows from it)",
                 "R(t)": "2 Z_0 (eta V_in / V_trans - 1)"},
     "source": MANUAL + ", Fig. III.4.1a, Eqs. III.4.1-2 and the connections of Task 4; report Fig. 2b and Eq. 4",
     "script": SCRIPT},
    {"file": "pulse_sequence.png", "kind": "schematic", "size": "half",
     "shows": "The drive sequence against time (pre-pulse at readout level, short high programming pulse, long after-pulse at "
              "readout level, with the values of our shot on R5C5; amplitudes drawn to scale, time not to scale) and, aligned "
              "below it, a sketch of the resistance of a device "
              "that switches: HRS -> LRS after a delay during the programming pulse, relaxation back to the HRS during the after-pulse.",
     "quantities": ["entered amplitude: voltage on a matched 50 Ohm load; a device with R >> 100 Ohm sees about twice this (V)",
                    "delay: time from the start of the programming pulse to the set transition",
                    "set time: duration of the HRS -> LRS drop",
                    "t50: time after the end of the programming pulse at which log R has recovered half-way to the HRS"],
     "numbers": {"pre-pulse": "0.4 V, 133 ns (4 samples)", "programming pulse": "4.5 V, 333 ns (10 samples)",
                 "after-pulse": "0.25 V, 2 us (60 samples)", "generator sample": "33 ns",
                 "amplitude scale of the drive": "linear, 80 px per volt (0.4 V and 0.25 V are 1/11 and 1/18 of 4.5 V)",
                 "note": "the resistance trace is a sketch (not to scale); R5C5 itself did not switch with this sequence"},
     "source": "own data for the amplitudes and lengths: task_4_measurement/task4_vo2_r5c5_pulse.txt; " + MANUAL + ", Fig. III.4.1b-d",
     "script": SCRIPT},
    {"file": "circuit_oscillator.png", "kind": "schematic", "size": "half",
     "shows": "Relaxation oscillator: source V_0, series resistor R_S, node V_bias, the VO2 device to ground with the capacitor C "
              "in parallel; beside it the waveform of V_bias (slow charging towards V_set, fast discharge to V_reset) and the "
              "formula of the period.",
     "quantities": ["V_0: supply voltage (V)", "R_S: series resistor (Ohm)", "C: parallel capacitor (F)",
                    "V_bias: voltage on the device and on C (V)", "V_set, V_reset: set and reset voltage of the device (V)",
                    "T: period of the oscillation (s)"],
     "numbers": {"T": "about R_S C ln((V_0 - V_reset) / (V_0 - V_set)); neglects the HRS current and the discharge time",
                 "design estimate for R5C5 (not measured, not drawn)": "R_S > 4.3 kOhm; for R_S = 10 kOhm, C = 1 nF, V_0 = 4 V the report's formula without the HRS leak gives 11 us (about 90 kHz); with the leak the model gives about 55 kHz, between 40 and 70 kHz (_settled.md row 1; a model, nothing was measured)"},
     "source": MANUAL + ", Fig. I.3.3c-d; report Appendix C",
     "script": SCRIPT},
    {"file": "transmission_idea.png", "kind": "schematic", "size": "third",
     "shows": "A series resistor R in a transmission line of impedance Z_0 as a half-transparent mirror: the incoming pulse is "
              "partly reflected and partly transmitted, with the two amplitudes.",
     "quantities": ["V_in: incoming pulse (V)", "V_refl: reflected pulse (V)", "V_trans: transmitted pulse (V)",
                    "R: series resistance (Ohm)", "Z_0: wave impedance of the line (Ohm)"],
     "numbers": {"V_trans / V_in": "2 Z_0 / (2 Z_0 + R)", "V_refl / V_in": "R / (2 Z_0 + R)",
                 "pulse heights drawn": "for R = 3 Z_0 (0.4 transmitted, 0.6 reflected)"},
     "source": MANUAL + ", Task 4 (Measurement methods) and Eq. III.4.1",
     "script": SCRIPT},
]


def contact_sheet():
    names = [e["file"] for e in ENTRIES]
    order = [["circuit_pulsed.png", "transmission_idea.png", "device_array.png"],
             ["device_nanogap.png", "circuit_dc.png", "pulse_sequence.png"],
             ["circuit_oscillator.png"]]
    assert sorted(sum(order, [])) == sorted(names)
    k, pad, cap = 0.42, 34, 46
    font = ImageFont.truetype(os.path.expanduser("~/Library/Fonts/Inter-Medium.ttf"), 24)
    rows = []
    for row in order:
        ims = [Image.open(os.path.join(ASSETS, n)).convert("RGB") for n in row]
        ims = [im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) for im in ims]
        rows.append(list(zip(row, ims)))
    W = max(sum(im.width for _, im in r) + pad * (len(r) + 1) for r in rows)
    H = sum(max(im.height for _, im in r) + cap + pad for r in rows) + pad
    sheet = Image.new("RGB", (W, H), "#E9EDF2")
    d = ImageDraw.Draw(sheet)
    y = pad
    for r in rows:
        x = pad
        for n, im in r:
            sheet.paste(im, (x, y))
            d.rectangle([x, y, x + im.width - 1, y + im.height - 1], outline="#CBD2DC")
            src = Image.open(os.path.join(ASSETS, n))
            d.text((x, y + im.height + 8), f"{n}   {src.width} x {src.height}", fill="#13233A", font=font)
            x += im.width + pad
        y += max(im.height for _, im in r) + cap + pad
    out = os.path.join(ASSETS, "_contact_schematics.png")
    sheet.save(out, optimize=True)
    print("saved", out, sheet.size)


def register():
    path = os.path.join(ASSETS, "ASSETS.json")
    for e in ENTRIES:
        for ext in (".png", ".svg"):
            assert os.path.exists(os.path.join(ASSETS, e["file"][:-4] + ext)), e["file"]
    data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []     # read again just before writing
    ours = {e["file"]: e for e in ENTRIES}
    seen = set()
    for i, d in enumerate(data):                                             # replace in place: the order of the file is kept
        if d.get("file") in ours and d["file"] not in seen:
            data[i] = ours[d["file"]]
            seen.add(d["file"])
    data = [d for i, d in enumerate(data) if d.get("file") not in ours or d is ours[d["file"]]]
    data += [e for e in ENTRIES if e["file"] not in seen]
    tmp = path + ".schematics.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)
    print(f"ASSETS.json: {len(data)} entries, {len(ENTRIES)} of them ours")


if __name__ == "__main__":
    contact_sheet()
    register()
