"""Requested figure timt_in_context.png (REQUESTS.json): our R(T) loop of R5C5 against the published
transition temperatures (chapter B2, checked in Research/notes/B2_check.md).

    /Users/killercookie/neuro_venv/bin/python figs_requested_timt.py

Literature values, each read in the PDF (Research/papers/<key>.pdf, tools/papers.py text <key> --grep):
  pouget2021basic, abstract p.2:      "first order metal to insulator transition (MIT) at 340 K"
  park2013measurement, p.1:           "we determine [T_c] to be 65.0 +- 0.1 C" (triple point, zero stress)
  posa2023interplay, p.3:             "the resistance drops suddenly at Tc = 66.22 C"; on cooling "back ...
                                      at 7.2 C lower temperature"
  posa2021rational, p.3:              one film: Tc = 56 C heating, 43 C cooling (minimum of d log R/dT);
                    p.4:              four films: "55-57 C and 43-45 C for heating and cooling branch"
                    (the abstract's "49 +- 7 C" is the centre and half-width of that loop, not a spread
                    between films, so it is not drawn as a band)

Critic's notes (review in Presentation/assets/_review_requested_timt.md):
  * data.rt() splits heating/cooling at the temperature maximum (row 272). The file's own "phase" column
    switches to "cool" at row 253 while T still rises to 63.6 C; with those labels the heating branch never
    crosses 1 kOhm. Keep the split at the T maximum.
  * With Posa 2021's definition (minimum of d log R/dT) our loop gives about 61.7 / 58.3 C, so the
    comparison drawn here does not depend on the transition definition.
"""
from matplotlib.ticker import LogLocator, FuncFormatter

import data as D
from style import INK, SLATE, HOT, COLD, GREEN, subplots, save, update_assets, plt

SCRIPT = "Presentation/build/figures/figs_requested_timt.py"

# ------------------------------------------------------------------ published values (see docstring)
T_BULK_K = 340.0                       # Pouget 2021
T_PARK, dT_PARK = 65.0, 0.1            # Park 2013
T_POSA23_H, DT_POSA23 = 66.22, 7.2     # Posa 2023: heating, cooling lower by
T21_H, T21_C = (55.0, 57.0), (43.0, 45.0)  # Posa 2021, four films: heating / cooling Tc ranges


def fig_timt_in_context():
    t_bulk = T_BULK_K - 273.15
    t_p23_h, t_p23_c = T_POSA23_H, T_POSA23_H - DT_POSA23
    c21_h, c21_c = sum(T21_H) / 2, sum(T21_C) / 2

    r = D.rt()
    T, R = r["T"], r["R"]
    th, tc = r["heating"]["Tmid"], r["cooling"]["Tmid"]

    # [round 2] 6.2 x 4.05 in: with the two label rows above the axes the saved picture has the ratio of a half figure
    f, ax = plt.subplots(figsize=(6.2, 4.05))
    ax.set_yscale("log")
    YLO, YHI = 9, 4.5e6

    # (4) group's oxidised V films: their loop as a double arrow (cooling Tc <-> heating Tc) in a lane above
    #     the data, the four-film ranges as light boxes at its ends (same encoding as the nanogap device)
    yb = 2.4e5
    for lo, hi in (T21_C, T21_H):
        ax.fill_between([lo, hi], yb / 1.45, yb * 1.45, color=GREEN, alpha=0.20, lw=0, zorder=1)
    ax.annotate("", xy=(c21_h, yb), xytext=(c21_c, yb),
                arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=1.8, mutation_scale=14, shrinkA=0, shrinkB=0))
    ax.text(20.8, 1.5e6, f"the group's oxidised V films (Pósa 2021):\n"
            f"heating {T21_H[0]:.0f}–{T21_H[1]:.0f} °C, cooling {T21_C[0]:.0f}–{T21_C[1]:.0f} °C",
            color=GREEN, fontsize=13, ha="left", va="center", linespacing=1.15)

    # our data, thinner than on the main slide
    for m, col, mk in ((r["heat"], HOT, "o"), (r["cool"], COLD, "s")):
        ax.plot(T[m], R[m], mk, color=col, ms=3.4, mfc="none", mew=0.9, alpha=0.85, zorder=3)

    # (1) bulk and (2) stress-free crystal
    # [round 2] literature references are Green like the group's values (two dash patterns); the labels are
    # horizontal and sit in a strip above the plot area, each with a short leader to the top of its line
    Y1, Y2 = YHI * 2.3, YHI * 8.5                    # two label rows above the plot area
    ax.plot([T_PARK, T_PARK], [YLO, Y1 * 1.5], color=GREEN, ls=":", lw=2.0, zorder=2, clip_on=False)
    ax.plot([t_bulk, t_bulk], [YLO, Y2 * 1.5], color=GREEN, ls="--", lw=1.6, zorder=2, clip_on=False)
    ax.text(T_PARK - 0.5, Y1, f"stress-free crystal {T_PARK:.1f} °C (Park 2013)", ha="right", va="center", fontsize=13,
            color=GREEN, clip_on=False)
    ax.text(t_bulk - 0.5, Y2, f"bulk VO$_\\mathrm{{2}}$ {T_BULK_K:.0f} K = {t_bulk:.1f} °C (Pouget 2021)", ha="right", va="center",
            fontsize=13, color=GREEN, clip_on=False)

    # (3) group's published nanogap device: double arrow in its own lane (their Tc is the sudden drop,
    #     not a 1 kOhm crossing, so it is not drawn on our 1 kOhm line)
    ya = 26
    ax.annotate("", xy=(t_p23_h, ya), xytext=(t_p23_c, ya),
                arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=1.8, mutation_scale=14, shrinkA=0, shrinkB=0))
    ax.text(t_p23_c - 0.6, ya, f"the group's nanogap (Pósa 2023):\nheating {t_p23_h:.1f} °C, cooling {t_p23_c:.1f} °C",
            color=GREEN, fontsize=13, ha="right", va="center", linespacing=1.15)

    # (5) our two 1 kOhm crossings
    ax.axhline(1e3, color=SLATE, ls=":", lw=1.0, zorder=1)
    for Tm, col in ((th, HOT), (tc, COLD)):
        ax.plot([Tm], [1e3], "o", color=col, ms=9, mec="white", mew=1.5, zorder=6)
    ax.annotate(f"ours, cooling: {tc:.0f} ± 1 °C", (tc, 1e3), xytext=(56.3, 2.6e3), color=COLD, fontsize=13,
                fontweight="semibold", ha="right", va="center", arrowprops=dict(arrowstyle="-", color=COLD, lw=1.0))
    # leader runs horizontally through the gap of the cooling branch (no points between 137 and 556 Ohm), then up
    ax.annotate(f"ours, heating: {th:.0f} ± 1 °C", (th, 1e3), xytext=(57.3, 2.6e2), color=HOT, fontsize=13,
                fontweight="semibold", ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=HOT, lw=1.0, relpos=(1.0, 0.5), shrinkA=3, shrinkB=4,
                                connectionstyle="angle,angleA=0,angleB=90,rad=0"))

    ax.set_xlim(20, 72); ax.set_ylim(YLO, YHI)
    ax.set_xlabel(r"Temperature of the stage, $T$ (°C)")
    ax.set_ylabel(r"Resistance of R5C5, $R$")
    ax.yaxis.set_major_locator(LogLocator(10))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: {1e2: "100 Ω", 1e3: "1 kΩ", 1e4: "10 kΩ",
                                                              1e5: "100 kΩ", 1e6: "1 MΩ", 10: "10 Ω"}.get(v, "")))
    save(f, "timt_in_context")

    nums = {"T_IMT heating, ours (R = 1 kOhm)": f"{th:.0f} +- 1 C (computed {th:.1f} C; +-1 C = spread of "
                                                f"transition definitions, lab report)",
            "T_IMT cooling, ours (R = 1 kOhm)": f"{tc:.0f} +- 1 C (computed {tc:.1f} C)",
            "bulk VO2": f"{T_BULK_K:.0f} K = {t_bulk:.1f} C (Pouget 2021, abstract)",
            "stress-free crystal (triple point)": f"{T_PARK:.1f} +- {dT_PARK:.1f} C (Park 2013, p.1)",
            "published nanogap device, heating / cooling": f"{t_p23_h:.1f} / {t_p23_c:.1f} C (Posa 2023, p.3: "
                                                           f"66.22 C, cooling 7.2 C lower)",
            "oxidised V films of the group, heating / cooling": f"{T21_H[0]:.0f}-{T21_H[1]:.0f} / "
                                             f"{T21_C[0]:.0f}-{T21_C[1]:.0f} C over four films (Posa 2021, p.4; one "
                                             f"film 56 / 43 C, p.3; the abstract's 49 +- 7 C is that loop's centre)",
            # [finishing pass] differences of temperatures are given in kelvin (_settled.md row 12)
            "ours minus nanogap device": f"heating {round(th, 1) - round(t_p23_h, 1):+.1f} K, cooling {round(tc, 1) - round(t_p23_c, 1):+.1f} K "
                                         f"(cooling within our +-1 K), loop centre {(th + tc) / 2 - (t_p23_h + t_p23_c) / 2:+.1f} K; "
                                         f"the absolute scale of our thermometer has about +-2 K more",
            "our loop centre against crystals (65 to 68 C)": f"{T_PARK - (th + tc) / 2:.1f} to {68 - (th + tc) / 2:.1f} K below "
                                                             "(_settled.md row 12: 5.6 to 8.5 K)"}
    entry = dict(
        file="timt_in_context.png", kind="data", size="half",
        shows="Our R5C5 transition (1 kOhm crossings 61 / 58 C) lies between the group's oxidised V films "
              "(55-57 / 43-45 C) and its nanogap device (66.2 / 59.0 C) on both branches (heating 5.5 K below "
              "the device, cooling 0.9 K below it, i.e. within error; loop centre about 3 K below), and below bulk "
              "and stress-free VO2.",
        quantities=["T: temperature of the Peltier stage, PT-1000 beside the chip (C)",
                    "R: resistance of device R5C5 (Ohm)"],
        numbers=nums,
        source="own data: task_3_measurement/task_3_r5c5_RT.txt; pouget2021basic (abstract), "
               "park2013measurement (p.1), posa2023interplay (p.3), posa2021rational (pp.3-4); "
               "values checked in Research/notes/B2_check.md",
        verified="chapter B2 checker's report (Research/notes/B2_check.md); every literature value re-read in its PDF; "
                 "figure critic's review Presentation/assets/_review_requested_timt.md",
        script=SCRIPT)
    return [entry]


if __name__ == "__main__":
    update_assets(fig_timt_in_context())
