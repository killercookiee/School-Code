"""W3: R(T) loop of R5C5 against the published loop of Posa et al. 2023 (Fig. 1e), and a numerical lag test.

Run:  /Users/killercookie/neuro_venv/bin/python -I w3_rt_loop.py   (from any folder)
Reads (read only): the raw task-3 file of the lab, the same way make_figures.py reads it (offset I0 = -0.33 uA).
Writes: Research/figures/W3/W3_overlay.png, W3_lagtest.png, and w3_results.json beside this script.

Digitising of Posa 2023 Fig. 1e is ROUGH: dark-red pixels of the embedded PNG (posa_fig1_raw.png, extracted
from the open-access PDF page 2), axes calibrated on the dotted grid lines (30..90 C every 10 C, 1e2..1e5 Ohm);
the inset region is masked; upper envelope = heating branch, lower envelope = cooling branch.
Accuracy about +-0.3 C in T and +-5 % in R (one pixel = 0.095 C, 0.0073 decade; line width about 5 px).
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))
FIG = os.path.join(RES, "figures", "W3")
RAW = "/Users/killercookie/neuro_lab/neuromorph_phi/task_3_measurement/task_3_r5c5_RT.txt"
os.makedirs(FIG, exist_ok=True)
out = {}

# ---------------------------------------------------------------- our data
rows = []
with open(RAW) as f:
    for ln in f:
        if ln[0] in "#t":
            continue
        p = ln.split("\t")
        rows.append([float(x) for x in p[:11]] + [p[11].strip() == "cool"])
d = np.array(rows)
t, Vp, T = d[:, 0], d[:, 1], d[:, 5]
I0 = -0.33e-6
R = d[:, 8] / (d[:, 9] - I0)
imax = int(np.argmax(np.convolve(T, np.ones(9) / 9, "same")[5:-5]) + 5)
heat = np.arange(len(d)) <= imax
cool = ~heat


def binned(m):
    bins = np.arange(np.floor(T[m].min()), np.ceil(T[m].max()) + 0.5, 0.5)
    idx = np.digitize(T[m], bins)
    Tb = np.array([np.median(T[m][idx == k]) for k in np.unique(idx)])
    Lb = np.array([np.median(np.log10(R[m][idx == k])) for k in np.unique(idx)])
    o = np.argsort(Tb)
    return Tb[o], Lb[o]


def crossing(Tb, Lb, lvl):
    k = np.where((Lb[:-1] - lvl) * (Lb[1:] - lvl) <= 0)[0][0]
    return Tb[k] + (lvl - Lb[k]) * (Tb[k + 1] - Tb[k]) / (Lb[k + 1] - Lb[k])


Th, Lh = binned(heat)
Tc, Lc = binned(cool)
levels = {"10 kOhm": 4.0, "1 kOhm": 3.0, "300 Ohm": np.log10(300)}
ours = {}
for name, lv in levels.items():
    a, b = crossing(Th, Lh, lv), crossing(Tc, Lc, lv)
    ours[name] = dict(heat=round(a, 2), cool=round(b, 2), width=round(a - b, 2), centre=round((a + b) / 2, 2))
out["ours_crossings"] = ours


def rate_near(m, Tx, half=3.0):
    q = m & (np.abs(T - Tx) < half)
    return np.polyfit(t[q], T[q], 1)[0]          # C/s


rh = rate_near(heat, ours["1 kOhm"]["heat"])
rc = rate_near(cool, ours["1 kOhm"]["cool"])
out["rate_heat_C_per_min_near_Tc"] = round(rh * 60, 2)
out["rate_cool_C_per_min_near_Tc"] = round(rc * 60, 2)

# ---------------------------------------------------------------- Posa 2023 Fig. 1e, rough digitising
img = np.asarray(Image.open(os.path.join(HERE, "posa_fig1_raw.png")).convert("RGB")).astype(int)
x30, x90 = 145.5, 776.0                    # dotted grid lines at 30 and 90 C (columns found by darkness profile)
y5, y2 = 632.0, 1041.0                     # grid lines at 1e5 and 1e2 Ohm
red = (img[:, :, 0] > 110) & (img[:, :, 1] < 70) & (img[:, :, 2] < 70)
red[:, :140] = False; red[:, 790:] = False; red[:600, :] = False; red[1060:, :] = False
red[785:985, 240:450] = False              # inset with its own red fit line
px_T = lambda x: 30 + (x - x30) * 60 / (x90 - x30)
py_L = lambda y: 5 - (y - y5) * 3 / (y2 - y5)
pT, pLup, pLlo = [], [], []
for x in range(146, 777):
    ys = np.where(red[:, x])[0]
    if len(ys) < 2:
        continue
    pT.append(px_T(x)); pLup.append(py_L(ys.min() + 2)); pLlo.append(py_L(ys.max() - 2))   # +-2 px: half line width
pT, pLup, pLlo = map(np.array, (pT, pLup, pLlo))
# heating = upper envelope, cooling = lower envelope; a vertical step makes the envelope jump inside one column
posa = {}
for name, lv in levels.items():
    a, b = crossing(pT, pLup, lv), crossing(pT, pLlo, lv)
    posa[name] = dict(heat=round(a, 2), cool=round(b, 2), width=round(a - b, 2), centre=round((a + b) / 2, 2))
out["posa_crossings_digitised"] = posa
out["posa_R30_kOhm"] = round(10 ** np.interp(30.5, pT, pLup) / 1e3, 1)
out["ours_R30_heat_kOhm"] = round(10 ** np.interp(30.0, Th, Lh) / 1e3, 1)

# ---------------------------------------------------------------- lag test 1: the turn at the top of the run
w = (t > 495) & (t < 575)
pt = np.polyfit(t[w], T[w], 2)
pr = np.polyfit(t[w], np.log(R[w]), 2)
tT, tR = -pt[1] / (2 * pt[0]), -pr[1] / (2 * pr[0])
boot = []
rng = np.random.default_rng(1)
idx = np.where(w)[0]
for _ in range(2000):
    s = rng.choice(idx, len(idx))
    a1, a2 = np.polyfit(t[s], T[s], 2), np.polyfit(t[s], np.log(R[s]), 2)
    boot.append(-a1[1] / (2 * a1[0]) + a2[1] / (2 * a2[0]))
boot = np.array(boot)
win = []
for lo, hi in ((500, 560), (490, 580), (505, 570), (495, 590)):
    q = (t > lo) & (t < hi)
    a1, a2 = np.polyfit(t[q], T[q], 2), np.polyfit(t[q], np.log(R[q]), 2)
    win.append(-a1[1] / (2 * a1[0]) + a2[1] / (2 * a2[0]))
out["top_turn"] = dict(t_Tmax=round(tT, 1), t_Rmin=round(tR, 1), lag_s=round(tT - tR, 1),
                       lag_boot_sd_s=round(boot.std(), 1), lag_other_windows_s=[round(x, 1) for x in win],
                       Tmax=round(np.polyval(pt, tT), 2), Rmin_Ohm=round(np.exp(np.polyval(pr, tR)), 1),
                       t_drive_reversed=float(t[np.argmax(Vp)]) if False else float(t[np.where(Vp == Vp.max())[0][-1]]))

# ---------------------------------------------------------------- lag test 2: first-order stage model T(t) <- Peltier voltage
# dT/dt = (T0 + a V + b V^2 - T)/tau, V(t) = set voltage (steps of 0.2 V every 15 s)
def sim(p, tt, VV):
    T0, a, b, tau = p
    y = np.empty_like(tt); y[0] = T[0]
    for i in range(1, len(tt)):
        dt = tt[i] - tt[i - 1]
        Tss = T0 + a * VV[i - 1] + b * VV[i - 1] ** 2
        y[i] = Tss + (y[i - 1] - Tss) * np.exp(-dt / tau)
    return y


fit = least_squares(lambda p: sim(p, t, Vp) - T, [25, 3, 0.5, 40], bounds=([15, -20, -5, 1], [35, 30, 5, 500]))
J = fit.jac; s2 = np.sum(fit.fun ** 2) / (len(T) - 4)
cov = np.linalg.inv(J.T @ J) * s2
out["stage_model"] = dict(tau_s=round(fit.x[3], 1), tau_sd_s=round(np.sqrt(cov[3, 3]), 1),
                          rms_residual_C=round(np.sqrt(np.mean(fit.fun ** 2)), 2),
                          params=[round(x, 3) for x in fit.x])

# ---------------------------------------------------------------- lag test 3: offset of the insulating branches
Tq = np.arange(34, 50.1, 2.0)
ratio = 10 ** (np.interp(Tq, Tc, Lc) - np.interp(Tq, Th, Lh))
slope = np.gradient(np.interp(Tq, Th, Lh) * np.log(10), Tq)     # d ln R / dT on heating, 1/K (negative)
dT_needed = np.log(ratio) / (-slope)                            # K of sensor-device offset that would explain it
r_ins_h = rate_near(heat, 42, 8) ; r_ins_c = rate_near(cool, 42, 8)
out["insulating_offset"] = dict(T=Tq.tolist(), Rcool_over_Rheat=[round(x, 2) for x in ratio],
                                dT_equiv_K=[round(x, 1) for x in dT_needed],
                                rates_C_per_min=[round(r_ins_h * 60, 2), round(r_ins_c * 60, 2)],
                                tau_needed_s=[round(x / (r_ins_h - r_ins_c), 0) for x in dT_needed])

# ---------------------------------------------------------------- lag test 4: what lag would turn 7.2 C into 2.7 C?
# sensor lagging the device by tau: apparent heating transition lower by rh*tau, cooling higher by |rc|*tau
need = (posa["1 kOhm"]["width"] - ours["1 kOhm"]["width"]) / (rh - rc)
out["tau_sensor_lag_to_narrow_posa_to_ours_s"] = round(need, 1)
out["width_change_per_s_of_lag_C"] = round(rh - rc, 3)

with open(os.path.join(HERE, "w3_results.json"), "w") as f:
    json.dump(out, f, indent=1, default=float)
print(json.dumps(out, indent=1, default=float))

# ---------------------------------------------------------------- figure 1: overlay
RED, BLUE, GREY, INK = "#B03A2E", "#1F4E79", "#8A949C", "#222222"
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1.35, 1]))
n_o = 10 ** np.interp(30.0, Th, Lh); n_p = 10 ** np.interp(30.5, pT, pLup)
ax[0].semilogy(T[heat], R[heat] / n_o, "o", ms=2.3, mfc="none", mew=0.6, color=RED, label="R5C5 heating (ours)")
ax[0].semilogy(T[cool], R[cool] / n_o, "s", ms=2.3, mfc="none", mew=0.6, color=BLUE, label="R5C5 cooling (ours)")
ax[0].semilogy(pT, 10 ** pLup / n_p, "-", lw=1.4, color=RED, alpha=0.55, label="Pósa 2023 heating (digitised)")
ax[0].semilogy(pT, 10 ** pLlo / n_p, "-", lw=1.4, color=BLUE, alpha=0.55, label="Pósa 2023 cooling (digitised)")
ax[0].set_xlim(28, 75); ax[0].set_ylim(3e-5, 3)
ax[0].set_xlabel(r"$T$ ($^\circ$C)"); ax[0].set_ylabel(r"$R\,/\,R(30\,^\circ$C$)$ on heating")
ax[0].legend(fontsize=6.5, loc="lower left", frameon=False)
ax[0].text(0.98, 0.97, "a", transform=ax[0].transAxes, ha="right", va="top", fontweight="bold")
for side, (tt, ll, col) in enumerate(((Th, Lh, RED), (Tc, Lc, BLUE))):
    pass
# panel b: widths and centres at three levels
labs = list(levels)
xx = np.arange(len(labs))
ax[1].bar(xx - 0.18, [ours[k]["width"] for k in labs], 0.34, color=INK, label="ours (R5C5)")
ax[1].bar(xx + 0.18, [posa[k]["width"] for k in labs], 0.34, color=GREY, label="Pósa 2023 (digitised)")
ax[1].set_xticks(xx); ax[1].set_xticklabels(["R = " + k for k in labs], fontsize=7)
ax[1].set_ylabel(r"loop width $T_\mathrm{h}-T_\mathrm{c}$ (K)")
ax[1].legend(fontsize=7, frameon=False, loc="upper left")
for i, k in enumerate(labs):
    ax[1].text(i - 0.18, ours[k]["width"] + 0.15, f"{ours[k]['width']:.1f}", ha="center", fontsize=6.5)
    ax[1].text(i + 0.18, posa[k]["width"] + 0.15, f"{posa[k]['width']:.1f}", ha="center", fontsize=6.5)
ax[1].set_ylim(0, 10)
ax[1].text(0.98, 0.97, "b", transform=ax[1].transAxes, ha="right", va="top", fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "W3_overlay.png"), dpi=200)

# ---------------------------------------------------------------- figure 2: lag test
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.8))
ax[0].plot(t / 60, T, "-", color=INK, lw=1, label="PT-1000 reading")
ax[0].plot(t / 60, sim(fit.x, t, Vp), "--", color=RED, lw=1, label=rf"stage model, $\tau_\mathrm{{stage}}$ = {fit.x[3]:.0f} s")
a2 = ax[0].twinx()
a2.step(t / 60, Vp, where="post", color=GREY, lw=0.8)
a2.set_ylabel("Peltier set voltage (V)", color=GREY, fontsize=7)
ax[0].set_xlabel("t (min)"); ax[0].set_ylabel(r"$T$ ($^\circ$C)")
ax[0].legend(fontsize=6.5, frameon=False, loc="lower center")
ax[0].text(0.98, 0.04, "a", transform=ax[0].transAxes, ha="right", va="bottom", fontweight="bold")
q = (t > 470) & (t < 600)
ax[1].plot(t[q], T[q], ".", color=INK, ms=3, label="sensor T")
tt = np.linspace(495, 575, 100)
ax[1].plot(tt, np.polyval(pt, tt), "-", color=INK, lw=0.8)
b2 = ax[1].twinx()
b2.plot(t[q], R[q], ".", color=RED, ms=3)
b2.plot(tt, np.exp(np.polyval(pr, tt)), "-", color=RED, lw=0.8)
b2.set_ylim(50, 110); b2.set_ylabel(r"$R$ ($\Omega$), metallic state", color=RED, fontsize=7)
ax[1].axvline(tT, color=INK, ls=":", lw=0.8); ax[1].axvline(tR, color=RED, ls=":", lw=0.8)
ax[1].set_xlabel("t (s)"); ax[1].set_ylabel(r"$T$ ($^\circ$C)")
ax[1].set_ylim(59, 64.5)
ax[1].text(0.03, 0.04, f"R minimum {tR:.0f} s, T maximum {tT:.0f} s", transform=ax[1].transAxes, fontsize=6.5)
ax[1].text(0.98, 0.04, "b", transform=ax[1].transAxes, ha="right", va="bottom", fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "W3_lagtest.png"), dpi=200)
