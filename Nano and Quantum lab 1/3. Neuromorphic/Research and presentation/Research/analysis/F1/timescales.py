# F1: characteristic times of classical VO2 memristors vs quantum neuromorphic demonstrations (values from cited sources)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows = [  # label, time [s], colour, note
 ("VO$_2$ nanogap: incubation (Schmid 2024)", 15e-12, "#B03A2E"),
 ("VO$_2$ nanogap: set pulse (Schmid 2024)", 20e-12, "#B03A2E"),
 ("VO$_2$ 2p2, our lab: set (<=10 ns, after ~30 ns delay)", 40e-9, "#C8741A"),
 ("VO$_2$ 2p2, our lab: relaxation $t_{50}$", 0.12e-6, "#C8741A"),
 ("Analog QRC: one input round (Senanian 2024)", 1e-6, "#1F4E79"),
 ("Analog QRC: 2000 shots for 93 % (Senanian 2024)", 10e-3, "#1F4E79"),
 ("Photonic q-memristor: $\\langle n\\rangle$ estimate (Spagnolo 2022)", 100e-3, "#1E7B4B"),
 ("Photonic q-memristor: drive period (Spagnolo 2022)", 10.0, "#1E7B4B"),
]
LBL = dict(zip([r[0] for r in rows], ["15 ps","20 ps","30 ns + <=10 ns","0.12 us","~1 us","~10 ms","~100 ms","10 s"]))
fig, ax = plt.subplots(figsize=(7.2, 3.6))
for i, (lab, t, c) in enumerate(rows[::-1]):
    ax.hlines(i, 1e-12, t, color=c, lw=6, alpha=0.85)
    ax.text(t*1.6, i, LBL[lab], va="center", fontsize=7.5)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=8)
ax.set_xscale("log"); ax.set_xlim(1e-12, 1e3); ax.set_xlabel("characteristic time (s)")
ax.grid(axis="x", which="major", alpha=0.3)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig("/Users/killercookie/neuro_ws/Research/figures/F1/timescales.png", dpi=200)
