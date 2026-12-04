"""exp_E4.py : predicted set power of R5C5 against the stage temperature, for the outlook slide E4.

A sketch from our numbers, not data (except the one measured point):
- measured: P_set = 258 +- 18 uW (four loops, chapter G2a; settled row 10: 0.26 +- 0.02 mW) at T0 = 25.9 C
  (intercept of the R_th fit, G2a; the room temperature of 5 Nov was not recorded, settled row 8);
- purely thermal set (G2a, Step 5): P_set(T0) = (T_IMT - T0) / theta_max, T_IMT = 60.7 C (settled row 12),
  theta_max = (T_IMT - T0) / P_set = 135 K/mW, so dP_set/dT0 = -7.4 uW/K, zero at T_IMT;
- the empirical law of the group's 2023 device (Posa et al. 2023, Fig. 2b/2d; G2a table, row "linear law"):
  linear, through our point, zero 14 K above the transition (T_IMT + 14 K = 74.7 C).
Output: assets/exp_E4_pset_vs_stage.png at 240 px per inch, canvas 5.4 x 4.95 in (the figure box of a rows slide
with figW 5.4 and no takeaway), so the type sizes are the sizes on the slide.
"""
import os

import numpy as np
import style as st
import matplotlib.pyplot as plt

P_SET = 0.258      # mW, four-loop mean (G2a: 258 +- 18 uW)
P_ERR = 0.018      # mW, s.d. of the four loops
T0 = 25.9          # C, intercept of the R_th fit (G2a)
T_IMT = 60.7       # C, heating, R = 1 kOhm crossing (settled row 12)
OFFSET = 14.0      # K, the group's device: P_set -> 0 about 14 K above T_c (Posa 2023; G2a, S1)
T_CMP = 50.0       # C, where the two lines are compared

theta = (T_IMT - T0) / P_SET                     # K/mW
p_th = lambda t: P_SET * (T_IMT - t) / (T_IMT - T0)
p_gr = lambda t: P_SET * (T_IMT + OFFSET - t) / (T_IMT + OFFSET - T0)


def main():
    W, H = 5.4, 4.95
    fig = plt.figure(figsize=(W, H), dpi=240)
    ax = fig.add_axes([0.165, 0.135, 0.80, 0.83])

    t1 = np.linspace(20, T_IMT, 50)
    t2 = np.linspace(20, T_IMT + OFFSET, 50)
    ax.plot(t2, p_gr(t2), color=st.PURPLE, lw=2.6, ls=(0, (5, 3)), zorder=3)
    ax.plot(t1, p_th(t1), color=st.HOT, lw=2.6, zorder=3)
    ax.plot([T_IMT, T_IMT], [0, 0.142], color=st.SLATE, lw=1.4, ls=":", zorder=1)
    ax.text(T_IMT, 0.147, "$T_{\\mathrm{IMT}}$ = 61 °C", ha="center", va="bottom", fontsize=14, color=st.SLATE)

    # direct labels on the lines
    ax.text(21.3, 0.097, "purely thermal set\n(model): 0 at 61 °C", color=st.HOT, fontsize=14,
            ha="left", va="top", fontweight="bold", linespacing=1.15)
    ax.text(36.4, 0.267, "as in the group's\n2023 device (model):\n0 at 14 K higher", color=st.PURPLE,
            fontsize=14, ha="left", va="top", fontweight="bold", linespacing=1.15)

    # the comparison at 50 C
    a, b = p_th(T_CMP), p_gr(T_CMP)
    ax.plot([T_CMP, T_CMP], [a, b], color=st.INK, lw=1.4, zorder=4)
    ax.plot([T_CMP], [a], "o", ms=7.5, color=st.HOT, mec=st.INK, mew=1.0, zorder=5)
    ax.plot([T_CMP], [b], "o", ms=7.5, color=st.PURPLE, mec=st.INK, mew=1.0, zorder=5)
    ax.text(62.6, 0.128, f"at 50 °C:\n{a:.2f} mW or\n{b:.2f} mW", fontsize=14, ha="left", va="top",
            color=st.INK, linespacing=1.15)

    # the measured point
    ax.errorbar([T0], [P_SET], yerr=[P_ERR], fmt="D", ms=9, color=st.INK, mec=st.INK, capsize=4, lw=1.6, zorder=6)
    ax.text(T0 + 2.4, 0.324, "measured:\n0.26 ± 0.02 mW", fontsize=14, ha="left", va="top",
            color=st.INK, linespacing=1.15)

    ax.set_xlim(20, 80)
    ax.set_ylim(0, 0.33)
    ax.set_xticks([20, 30, 40, 50, 60, 70, 80])
    ax.set_yticks([0, 0.1, 0.2, 0.3])
    ax.set_xlabel("Stage temperature, $T_{\\mathrm{stage}}$ (°C)")
    ax.set_ylabel("Set power, $P_{\\mathrm{set}}$ (mW)")
    st.grid(ax, "y")

    out = os.path.join(st.ASSETS, "exp_E4_pset_vs_stage.png")
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(out, dpi=240)  # fixed canvas, no tight box
    print(f"wrote {out}")
    print(f"theta_max = {theta:.1f} K/mW, slope thermal = {-1000 / theta:.2f} uW/K, "
          f"slope group = {-1000 * P_SET / (T_IMT + OFFSET - T0):.2f} uW/K")
    print(f"at {T_CMP} C: thermal {a:.4f} mW, group law {b:.4f} mW")
    for t in (30, 40, 50, 55):
        print(f"  T={t}: thermal {p_th(t):.3f}, group {p_gr(t):.3f} mW")


if __name__ == "__main__":
    main()
