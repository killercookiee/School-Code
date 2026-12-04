"""H2: timeline of neuron models, devices and neuromorphic machines, 1940-2026.

Every event and year is taken from the sources cited in Research/sections/H2_history_and_timeline.tex
(bib keys in the EVENTS table). Output: Research/figures/H2/timeline.png/.pdf and
Presentation/assets/timeline.png/.pdf (size 'wide', 11.8 x 4.9 in, 300 dpi).
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[3]          # .../neuro_ws (or its target)
FONTS = ROOT / "Presentation" / "assets" / "fonts"
for f in FONTS.glob("Inter-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams["font.family"] = "Inter"

INK, SLATE, LINE, MIST = "#13233A", "#4A5568", "#CBD2DC", "#F3F5F8"
COLD, HOT, PURPLE = "#0072B2", "#D55E00", "#CC79A7"

# 19 events. lane: 2 = models and algorithms, 1 = devices and materials, 0 = machines
# (year, label, lane, tier) ; tier = vertical offset of the label in lane units (+ above, - below)
EVENTS = [
    # models and algorithms
    (1943, "1943 McCulloch-Pitts\nthreshold neuron", 2, +0.30),       # mcculloch1943logical
    (1952, "1952 Hodgkin-Huxley\naxon model", 2, -0.30),              # hodgkin1952quantitative
    (1958, "1958 Rosenblatt\nperceptron", 2, +0.30),                  # rosenblatt1958perceptron
    (1982, "1982 Hopfield\nnetwork", 2, +0.30),                       # hopfield1982neural
    (1986, "1986 back-\npropagation", 2, -0.30),                      # rumelhart1986learning
    (2012, "2012 AlexNet\n(GPU deep CNN)", 2, +0.30),                 # krizhevsky2017imagenet
    (2024, "2024 Nobel Prize\nHopfield, Hinton", 2, -0.30),           # nobel2024background
    # devices and materials
    (1959, "1959 Morin: VO₂\nmetal-insulator", 1, +0.30),          # morin1959oxides
    (1962, "1962 Crane\nneuristor", 1, -0.30),                        # crane1962neuristor
    (1971, "1971 Chua\nmemristor", 1, +0.30),                         # chua1971memristor
    (1975, "1975 VO₂\noscillations", 1, -0.30),                    # taketa1975new
    (2008, "2008 HP TiO₂ memristor;\nVO₂ oscillator", 1, +0.30),   # strukov2008missing, lee2008metal
    (2018, "2018 VO₂\nneuron", 1, +0.30),                          # yi2018biological
    (2024, "2024 VO₂ 20 ps,\nfJ switching", 1, -0.30),             # schmid2024picosecond
    # machines
    (1954, "1954-59 parametron\n(von Neumann, Goto)", 0, +0.30),      # vonneumann1957nonlinear, goto1959parametron
    (1990, "1989-90 Mead:\n“neuromorphic”", 0, -0.30),        # mead1989analog, mead1990neuromorphic
    (2014, "2014 TrueNorth\n10⁶ neurons", 0, +0.30),                # merolla2014million
    (2018, "2018\nLoihi", 0, -0.30),                                  # davies2018loihi
    (2024, "2024 Hala Point\n1.15 bn neurons", 0, -0.30),            # intel2024halapoint
]
LANES = {2: ("Models and\nalgorithms", COLD), 1: ("Devices and\nmaterials", HOT), 0: ("Machines", PURPLE)}

# hand-set horizontal nudges (years) for crowded labels, so text does not collide
NUDGE = {("2012", 2): -1.5, ("2024", 2): -1.5, ("2008", 1): -5.0, ("2013", 1): -2.0, ("2018", 1): +1.5,
         ("2024", 1): -0.5, ("2014", 0): -4.0, ("2018", 0): -4.0,
         ("2024", 0): -1.0, ("1943", 2): +1.5, ("1958", 2): +3.0, ("1954", 0): +4.0, ("1959", 1): +0.6}
SPACING = 2.0


def main():
    fig, ax = plt.subplots(figsize=(11.8, 4.9))
    fig.patch.set_facecolor("white")
    x0, x1 = 1940, 2026
    for lane, (name, col) in LANES.items():
        ax.axhspan(lane * SPACING - 0.9, lane * SPACING + 0.9, xmin=0, xmax=1, color=MIST, zorder=0, lw=0)
        ax.plot([x0, x1], [lane * SPACING, lane * SPACING], color=col, lw=2.2, zorder=1, solid_capstyle="butt")
        ax.text(x0 - 1.2, lane * SPACING, name, ha="right", va="center", fontsize=13, color=col, fontweight="semibold")
    for year, label, lane, tier in EVENTS:
        col = LANES[lane][1]
        ax.plot(year, lane * SPACING, "o", ms=7, color=col, mec="white", mew=1.2, zorder=3)
        dx = NUDGE.get((label[:4], lane), 0.0)
        y0 = lane * SPACING
        ty = y0 + tier
        ax.plot([year, year + dx], [y0 + (0.08 if tier > 0 else -0.08), ty - (0.06 if tier > 0 else -0.06)],
                color=SLATE, lw=0.8, zorder=2)
        ax.text(year + dx, ty, label, ha="center", va="bottom" if tier > 0 else "top", fontsize=12,
                color=INK, linespacing=1.05, zorder=4)
    ax.set_xlim(x0, x1)
    ax.set_ylim(-0.95, 2 * SPACING + 0.95)
    ax.set_yticks([])
    ax.set_xticks(range(1940, 2030, 10))
    ax.tick_params(axis="x", labelsize=13, colors=SLATE, length=4, width=1.2)
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.spines["bottom"].set_linewidth(1.2)
    ax.set_xlabel("Year", fontsize=15, color=INK)
    out = ROOT / "Research" / "figures" / "H2"
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(out / f"timeline.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.05, facecolor="white")
        shutil.copy(out / f"timeline.{ext}", ROOT / "Presentation" / "assets" / f"timeline.{ext}")
    print("saved", out / "timeline.png")


if __name__ == "__main__":
    main()
