# Task 4, MoS2: band-edge onsets U+ and U- from the averaged I-V curve (mos2_sts.csv).
# Onset = where |I - I_offset| first exceeds the threshold on each side of the gap.
# I_offset = mean current in the gap (-0.6 .. -0.1 V). Threshold = set point (0.2 nA);
# 0.1 and 0.5 nA give the uncertainty range.
import numpy as np
import matplotlib.pyplot as plt

v, i, _ = np.loadtxt('mos2_sts.csv', delimiter=',', skiprows=1, unpack=True)
gap = (v > -0.6) & (v < -0.1)
d = i - np.nanmean(i[gap])


def onsets(t):
    a = b = np.argmin(np.abs(v + 0.35))
    while a > 0 and abs(d[a - 1]) <= t:
        a -= 1
    while b < len(v) - 1 and abs(d[b + 1]) <= t:
        b += 1
    return v[a], v[b]


res = {t: onsets(t) for t in (0.1, 0.2, 0.5)}
for t, (um, up) in res.items():
    print(f'threshold {t:.1f} nA: U- = {um:.3f} V, U+ = {up:.3f} V, Eg = {up - um:.2f} eV')

um, up = res[0.2]
fig, ax = plt.subplots(figsize=(5, 3.6))
ax.semilogy(v, np.abs(d), color='C0', lw=1.5)
ax.axhline(0.2, color='C1', ls='--', lw=1, label='threshold 0.2 nA')
for u, s in ((um, '$U_-$'), (up, '$U_+$')):
    ax.axvline(u, color='C3', lw=1)
    ax.text(u, 20, s, color='C3', ha='center', fontsize=11, backgroundcolor='w')
ax.set_xlabel('$U$ (V)', fontsize=12); ax.set_ylabel(r'$|I-I_{\mathrm{offset}}|$ (nA)', fontsize=12)
ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9, loc='lower left')
fig.tight_layout()
fig.savefig('mos2_gap.png', dpi=200)
