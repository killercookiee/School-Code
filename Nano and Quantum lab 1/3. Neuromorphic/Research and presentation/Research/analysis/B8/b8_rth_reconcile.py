"""B8 repair: hot-region radius and time constant for the R_th values of R5C5 in the study file.
Reads G2a's per-loop results (raw-data analysis) and prints every number used in B8's R_th table."""
import json, math, pathlib
here = pathlib.Path(__file__).resolve().parent
g = json.load(open(here.parent / "G2a" / "results" / "thermometer.json"))
TIMT, TMIT = 60.7, 58.1
print("per loop: T_amb, P_set(uW), mean Rth (K/mW), hot-spot (TIMT-Tamb)/Pset (K/mW), Teff_set")
hs = []
for L in g["loops"]:
    h = (TIMT - L["T_amb"]) / (L["Pset"] * 1e3)
    hs.append(h)
    print(f'  {L["name"]:11s} {L["T_amb"]:.1f} {L["Pset"]*1e6:.0f} {L["Rth"]/1e3:.1f} {h:.0f} {L["Teff_set"]:.1f}')
m = sum(hs) / len(hs); s = (sum((x - m) ** 2 for x in hs) / (len(hs) - 1)) ** 0.5
print(f"hot-spot value over 4 loops: {m:.0f} +- {s:.0f} K/mW")
print("G2a summary value: (60.7-25.9)/0.258 =", round((TIMT - 25.9) / 0.258), "K/mW")
print("B3: (60.7-27)/0.262 =", round((TIMT - 27) / 0.262), "; B8: (60.7-22)/0.27 =", round((TIMT - 22) / 0.27))
print("B5: ln(52/31)/0.034 =", round(math.log(52 / 31) / 0.034, 1), "K ; /0.27 mW =", round(math.log(52 / 31) / 0.034 / 0.27), "K/mW")
print("ratio hot/mean:", round(135 / 60, 2), "; mean rise at set 44.3-25.9 =", round(44.3 - 25.9, 1), "K vs 34.8 K ->", round(34.8 / 18.4, 2))
cV = 3.0e6
print("\nRth(K/mW) kappa  r_hemi(um) tau=r^2/3D(us) r^2/D(us)  r_disc(um) tau_disc(us)")
for R in (60, 83, 135, 144):
    for k in (1.0, 2.0, 3.5):
        Rw = R * 1e3; D = k / cV
        rh = 1 / (2 * math.pi * k * Rw); rd = 1 / (4 * k * Rw)
        print(f"{R:4d} {k:4.1f}  {rh*1e6:6.2f}  {rh**2/(3*D)*1e6:7.3f}  {rh**2/D*1e6:7.3f}   {rd*1e6:6.2f}  {rd**2/(3*D)*1e6:7.3f}")
# holding power at reset with each value (T_amb 25.9 measured)
for R in (60, 135, 184):
    print(f"holding power (58.1-25.9)/{R} = {(TMIT-25.9)/R*1e3:.0f} uW")
print("9 V pulse, 1.6 mW: steady mean rise 60*1.6 =", 60 * 1.6, "K; hot spot 135*1.6 =", 135 * 1.6, "K")
