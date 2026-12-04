"""w1_plot_trace.py : slide-style plots of the predicted Task-5 CH1 trace (reads trace_design.npz and w1_results.json
written by w1_task5_trace.py).  Output: Research/figures/W1/task5_predicted_trace(_wide).png and the slide copies
in Presentation/assets/."""
import os, json, shutil
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.abspath(os.path.join(HERE, "..", "..", "figures", "W1"))
ASSETS = "/Users/killercookie/neuro_ws/Presentation/assets"
os.makedirs(FIG, exist_ok=True)
INK, SLATE, LINE, HOT, COLD, GREEN, AMBER = "#13233A", "#4A5568", "#CBD2DC", "#D55E00", "#0072B2", "#009E73", "#E69F00"
plt.rcParams.update({"font.family": "Inter", "axes.labelsize": 15, "xtick.labelsize": 13, "ytick.labelsize": 13,
                     "legend.fontsize": 13, "axes.linewidth": 1.2, "axes.edgecolor": INK, "lines.linewidth": 2.2,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.facecolor": "white",
                     "xtick.color": SLATE, "ytick.color": SLATE, "axes.labelcolor": INK})

d = np.load(os.path.join(HERE, "trace_design.npz"))
R = json.load(open(os.path.join(HERE, "w1_results.json")))
dz = R["design"]
t = d["t"] * 1e6; ch1 = d["I"] * 50 * 1e3   # mV
T, f = dz["T_us"], dz["f_kHz"]


def top(ax, tmax=80):
    m = t <= tmax
    ax.axvspan(0, tmax, color="#F3F5F8", zorder=0)
    ax.plot(t[m], ch1[m], color=HOT, lw=1.6)
    ax.set_ylabel("CH1 voltage on the\n50 Ω shunt (mV)")
    ax.set_xlim(-3, tmax); ax.set_ylim(-40, 1050)
    sets = [s * 1e6 for s in []]
    pk = dz["CH1_peak_mV"]
    ax.annotate(f"spike {pk/1000:.1f} V\n({dz['I_peak_mA']:.0f} mA)", xy=(dz["first_set_us"] + 2 * T, 0.8 * pk),
                xytext=(dz["first_set_us"] + 2.1 * T, 560), fontsize=13, color=INK,
                arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.2))
    t1 = dz["first_set_us"] + T; t2 = t1 + T
    ax.annotate("", xy=(t1, 1000), xytext=(t2, 1000), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
    ax.text((t1 + t2) / 2, 1015, f"T = {T:.1f} µs, f = {f:.0f} kHz", ha="center", va="bottom", fontsize=13, color=INK)


def bottom(ax, tmax=80):
    m = t <= tmax
    ax.plot(t[m], ch1[m], color=COLD, lw=2.0)
    ax.set_ylim(-0.3, 6.0); ax.set_xlim(-3, tmax)
    ax.set_ylabel("CH1, zoom (mV)")
    ax.set_xlabel("Time after the burst edge, t (µs)")
    ax.axhline(dz["CH1_leak_before_set_mV"], color=GREEN, ls="--", lw=1.4)
    ax.text(1, 5.25, f"leak before set {dz['CH1_leak_before_set_mV']:.1f} mV "
            f"({dz['CH1_leak_before_set_mV']/50*1000:.0f} µA)", ha="left", fontsize=12, color=GREEN, bbox=dict(fc="white", ec="none", pad=1))


fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.2, 4.6), sharex=True, gridspec_kw=dict(height_ratios=[1.25, 1]))
top(a1); bottom(a2)
fig.align_ylabels()
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(FIG, f"task5_predicted_trace.{ext}"), dpi=300, bbox_inches="tight", pad_inches=0.05)
plt.close(fig)

# wide version: whole burst + one period
fig, (b1, b2) = plt.subplots(1, 2, figsize=(11.8, 4.9), gridspec_kw=dict(width_ratios=[1.4, 1]))
m = t <= 540
b1.axvspan(0, d["Tb"] * 1e6, color="#F3F5F8", zorder=0)
b1.plot(t[m], ch1[m], color=HOT, lw=1.0)
b1.set_xlim(-10, 540); b1.set_ylim(-40, 1050)
b1.set_xlabel("Time after the burst edge, t (µs)"); b1.set_ylabel("CH1 voltage on the 50 Ω shunt (mV)")
b1.text(10, 1000, f"burst: 15 000 samples = 500 µs, {dz['periods_in_burst']} spikes", fontsize=13, color=INK, va="top")
t0 = dz["first_set_us"] + T - 0.6
mm = (t > t0) & (t < t0 + 1.6)
b2.plot(t[mm] - t0 - 0.6, ch1[mm], color=HOT)
b2.set_xlabel("Time from the set, t (µs)"); b2.set_ylabel("CH1 (mV)")
b2.text(0.25, 0.92 * dz["CH1_peak_mV"], f"FWHM {dz['FWHM_ns']:.0f} ns\ncharge {dz['Q_spike_nC']:.1f} nC\n"
        f"device {dz['E_dev_spike_nJ']:.1f} nJ, shunt {dz['E_shunt_spike_nJ']:.1f} nJ", fontsize=13, color=INK, va="top")
b2.axhline(80, color=SLATE, ls=":", lw=1.2); b2.text(0.95, 95, "80 mV range of Task 4", fontsize=12, color=SLATE, ha="right")
b2.set_xlim(-0.6, 1.0)
fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(FIG, f"task5_predicted_trace_wide.{ext}"), dpi=300, bbox_inches="tight", pad_inches=0.05)
plt.close(fig)
for n in ("task5_predicted_trace.png", "task5_predicted_trace.pdf", "task5_predicted_trace_wide.png",
          "task5_predicted_trace_wide.pdf"):
    shutil.copy(os.path.join(FIG, n), ASSETS)
print("saved")
