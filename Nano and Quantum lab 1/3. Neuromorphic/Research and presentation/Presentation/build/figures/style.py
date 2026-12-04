"""Shared slide style for the data figures (binding rules: _workstation/SLIDE_STYLE.md)."""
import json
import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.normpath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(PRES, "assets")
FONTS = os.path.join(ASSETS, "fonts")

# palette of SLIDE_STYLE.md
INK, SLATE, LINE, MIST, PAPER = "#13233A", "#4A5568", "#CBD2DC", "#F3F5F8", "#FFFFFF"
HOT, COLD, GREEN, AMBER, SKY, PURPLE = "#D55E00", "#0072B2", "#009E73", "#E69F00", "#56B4E9", "#CC79A7"

SIZES = {"half": (6.2, 4.6), "wide": (11.8, 4.9), "third": (4.0, 3.6)}

for f in os.listdir(FONTS):
    if f.endswith(".ttf"):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))

plt.rcParams.update({
    "font.family": "Inter",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Inter",
    "mathtext.it": "Inter:italic",
    "mathtext.bf": "Inter:bold",
    "mathtext.default": "it",
    "font.size": 13,
    "axes.labelsize": 15,
    "xtick.labelsize": 13,
    "ytick.labelsize": 13,
    "legend.fontsize": 13,
    "axes.linewidth": 1.2,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "xtick.labelcolor": SLATE,
    "ytick.labelcolor": SLATE,
    "xtick.major.width": 1.2,
    "ytick.major.width": 1.2,
    "xtick.major.size": 5,
    "ytick.major.size": 5,
    "xtick.minor.width": 0.8,
    "ytick.minor.width": 0.8,
    "lines.linewidth": 2.2,
    "lines.markersize": 5.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
    "grid.color": LINE,
    "grid.linewidth": 0.8,
    "legend.frameon": False,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
    "pdf.fonttype": 42,
    "axes.unicode_minus": True,
})


def fig(size="half", **kw):
    return plt.figure(figsize=SIZES[size], **kw)


def subplots(size="half", *a, **kw):
    return plt.subplots(*a, figsize=SIZES[size], **kw)


def grid(ax, axis="both"):
    ax.grid(True, axis=axis, color=LINE, lw=0.8, zorder=0)
    ax.set_axisbelow(True)


def save(f, name):
    os.makedirs(ASSETS, exist_ok=True)
    for ext in ("png", "pdf"):
        f.savefig(os.path.join(ASSETS, f"{name}.{ext}"))
    plt.close(f)
    print("  saved", name)


def arrow(ax, xy_from, xy_to, color=INK, lw=2.0, ms=16, style="-|>", **kw):
    ax.annotate("", xy=xy_to, xytext=xy_from,
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0, **kw))


def update_assets(entries):
    """merge entries (list of dicts with 'file') into assets/ASSETS.json: re-read, merge by file, atomic replace"""
    path = os.path.join(ASSETS, "ASSETS.json")
    data = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            txt = fh.read().strip()
        if txt:
            data = json.loads(txt)
    wrapped = isinstance(data, dict)
    lst = data.get("assets", []) if wrapped else data
    idx = {e.get("file"): i for i, e in enumerate(lst)}
    for e in entries:
        if e["file"] in idx:
            lst[idx[e["file"]]] = e
        else:
            lst.append(e)
    out = dict(data, assets=lst) if wrapped else lst
    fd, tmp = tempfile.mkstemp(dir=ASSETS, suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
    os.replace(tmp, path)
    print(f"  ASSETS.json: {len(entries)} entries merged, {len(lst)} total")
