"""exp_industry.py : the two outlook figures on hardware that industry built (26 Nov 2026).
Numbers from the study file: chapter D5 (table of chips) and chapter C5 (table of Ising machines), with their references."""
import matplotlib.pyplot as plt
import style as st

def base(ylabel, ylim, xlim=(2012.5, 2027.5)):
    f = plt.figure(figsize=(5.6, 4.95), dpi=240)
    ax = f.add_axes([0.16, 0.125, 0.81, 0.845])
    ax.set_yscale("log"); ax.set_ylim(*ylim); ax.set_xlim(*xlim)
    ax.set_xlabel("Year"); ax.set_ylabel(ylabel)
    ax.set_xticks([2014, 2017, 2020, 2023, 2026])
    st.grid(ax, "y")
    return f, ax

def pts(ax, data, color, marker="o"):
    for x, y, lab, dx, dy, ha in data:
        ax.plot([x], [y], marker, ms=10, color=color, mec=st.INK, mew=1.0, zorder=5)
        ax.annotate(lab, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=13, color=color, ha=ha,
                    va="center", fontweight="bold", linespacing=1.1)

def chips():
    f, ax = base("Neurons per chip or system", (0.4, 6e11))
    ax.axhline(8.6e10, color=st.GREEN, lw=1.6, ls=(0, (5, 3)))
    ax.text(2013, 1.25e11, "human brain: 86 billion neurons", color=st.GREEN, fontsize=13, va="bottom")
    pts(ax, [(2014, 1e6, "IBM TrueNorth\n1 chip, 63 mW", -6, 30, "left"),
             (2018, 1.31e5, "Intel Loihi\n1 chip", 12, -8, "left"),
             (2020, 1e8, "Pohoiki Springs\n768 Loihi chips", 12, -22, "left"),
             (2024, 1.15e9, "Intel Hala Point: 1152\nLoihi 2 chips, ≤ 2.6 kW", 20, 30, "center")], st.COLD)
    pts(ax, [(2026, 1, "this lab: 1 VO$_2$ device\n(no neuron built yet)", -12, 10, "right")], st.HOT, "D")
    st.save(f, "exp_I1_neuromorphic_chips")

def ising():
    f, ax = base("Spins (coupled oscillators, qubits)", (1.5, 2e6))
    pts(ax, [(2016, 2000, "optical CIM: 2000", 0, 20, "center"),
             (2021, 100512, "optical coherent Ising\nmachine: 100 512", -12, 4, "right")], st.GREEN, "s")
    pts(ax, [(2019, 1024, "Fujitsu Digital\nAnnealer 1024", -11, -14, "right"),
             (2021, 560, "560 CMOS ring\noscillators", 12, 8, "left"),
             (2025, 59, "59 CMOS (all coupled)", -22, 18, "center")], st.COLD)
    pts(ax, [(2023, 5000, "quantum annealer\n> 5000 qubits", 4, 22, "center")], st.PURPLE, "^")
    pts(ax, [(2019, 4, "4 LC\noscillators", -11, 4, "right"),
             (2021, 8, "8 VO$_2$", 0, 16, "center"),
             (2024, 9, "9 VO$_2$ [5], 220 K", 4, -18, "center")], st.HOT, "D")
    st.save(f, "exp_I2_ising_machines")

chips(); ising()
