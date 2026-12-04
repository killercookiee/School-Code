"""Cleaned, cropped and labelled photos of the set-up, the chip and the SMD resistor (originals read only)."""
import numpy as np
from PIL import Image, ImageDraw
from matplotlib.patches import FancyBboxPatch, Circle

from style import INK, HOT, AMBER, ASSETS, subplots, save, plt

REPORT = "/Users/killercookie/neuro_lab/Lab Report"
PHOTOS = "/Users/killercookie/neuro_lab/photos"
SCRIPT = "Presentation/build/figures/photos.py"
ENTRIES = []

BOX = dict(boxstyle="round,pad=0.3,rounding_size=0.2", fc="white", ec="none", alpha=0.92)


def _label(ax, text, xy, xytext, color=INK, ha="left", more=()):
    """label in a white box with a leader to xy (and to every further point in `more`)"""
    for pt in (xy,) + tuple(more):
        ax.annotate("", pt, xytext=xytext,
                    arrowprops=dict(arrowstyle="-", color="white", lw=3.2, shrinkA=0, shrinkB=0), zorder=5)
        ax.annotate("", pt, xytext=xytext,
                    arrowprops=dict(arrowstyle="-", color=color, lw=1.3, shrinkA=0, shrinkB=0), zorder=6)
        ax.plot(*pt, "o", ms=6, color=color, mec="white", mew=1.5, zorder=7)
    ax.text(*xytext, text, fontsize=13, color=color, ha=ha, va="center", bbox=BOX, zorder=8)


def setup():
    im = Image.open(f"{REPORT}/photo_setup.jpg").convert("RGB")
    im = im.crop((0, 150, 1200, 1200))          # removes the top strip with the blurred patch
    f, ax = subplots("half")
    ax.imshow(np.asarray(im)); ax.set_axis_off()
    _label(ax, "DC power supply", (95, 85), (20, 160))
    _label(ax, "waveform generator", (960, 30), (1175, 215), ha="right")      # box inside the photo
    _label(ax, "microscope", (260, 330), (420, 440))
    _label(ax, "needle probes\non the chip", (283, 628), (22, 915))
    _label(ax, "oscilloscope", (470, 800), (640, 660))
    save(f, "photo_setup_labeled")
    ENTRIES.append(dict(file="photo_setup_labeled.png", kind="photo", size="half",
                        shows="Pulsed set-up of the second session: chip and the two needle probes under the stereo "
                              "microscope, oscilloscope with 50 Ohm terminated inputs, waveform generator and DC power "
                              "supply (five labels).",
                        quantities=[], numbers={}, source="own photo: Lab Report/photo_setup.jpg (cropped)",
                        script=SCRIPT))


def chip():
    im = Image.open(f"{PHOTOS}/task3_pjptp.jpg").convert("RGB")
    im = im.crop((1650 - 1230, 1750 - 1230, 1650 + 1230, 1750 + 1230)).resize((1000, 1000), Image.LANCZOS)
    im = im.crop((150, 130, 950, 930))           # 800 x 800 around the centre of the eyepiece circle
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse((-150 + 6, -130 + 6, 850 - 6, 870 - 6), fill=255)
    im = Image.composite(im, Image.new("RGB", im.size, (255, 255, 255)), mask)
    f, ax = subplots("half")
    ax.imshow(np.asarray(im)); ax.set_axis_off()
    ax.add_patch(FancyBboxPatch((255, 180), 425, 440, boxstyle="round,pad=0,rounding_size=12",
                                fill=False, ec=AMBER, lw=2.2, ls="--", zorder=4))
    _label(ax, "5 × 5 device array", (255, 260), (-30, 220), ha="right")
    ax.add_patch(Circle((650, 585), 26, fill=False, ec=HOT, lw=2.6, zorder=6))
    _label(ax, "device R5C5", (676, 585), (840, 470), color=HOT)
    _label(ax, "needle probe", (330, 600), (-30, 640), ha="right")
    _label(ax, "needle probe", (740, 630), (840, 700))
    ax.set_xlim(-430, 1100); ax.set_ylim(800, 0)
    save(f, "photo_chip_labeled")
    ENTRIES.append(dict(file="photo_chip_labeled.png", kind="photo", size="half",
                        shows="Microscope view of chip VO2_Sp_150804_chip4: the 5 x 5 device array and the two "
                              "needle probes on device R5C5.",
                        quantities=[], numbers={}, source="own photo: photos/task3_pjptp.jpg (cropped)", script=SCRIPT))


def smd():
    im = Image.open(f"{PHOTOS}/Task4_photo.jpg").convert("RGB")
    im = im.crop((1817 - 1133, 1767 - 1133, 1817 + 1133, 1767 + 1133)).rotate(165, resample=Image.BICUBIC)
    s = im.size[0] / 800
    im = im.crop((int(125 * s), int(185 * s), int(675 * s), int(597 * s)))
    im = im.resize((1488, int(1488 * im.size[1] / im.size[0])), Image.LANCZOS)
    W, H = im.size
    # full-bleed photo at the half width (6.2 in = 1488 px at 240 dpi), labels in the style of the other photos
    f = plt.figure(figsize=(6.2, 6.2 * H / W))
    ax = f.add_axes([0, 0, 1, 1])
    ax.imshow(np.asarray(im)); ax.set_axis_off()
    ax.set_xlim(0, W); ax.set_ylim(H, 0)
    _label(ax, "both needle probes\non one end cap", (985, 425), (1040, 120), more=((1030, 770),))
    _label(ax, "SMD resistor, marking 4701\n(4.70 kΩ nominal)", (560, 800), (60, 1010))
    f.savefig(f"{ASSETS}/photo_smd.png", dpi=240, bbox_inches=None, pad_inches=0)
    plt.close(f)
    print("  saved photo_smd", im.size)
    ENTRIES.append(dict(file="photo_smd.png", kind="photo", size="half",
                        shows="Both needles on the same end cap of the 4.7 kOhm SMD reference resistor (marking 4701), "
                              "used for the probe-loss test; two labels in the photo.",
                        quantities=[], numbers={}, source="own photo: photos/Task4_photo.jpg (rotated 165 deg, cropped)",
                        script=SCRIPT))


def make_all():
    setup(); chip(); smd()
