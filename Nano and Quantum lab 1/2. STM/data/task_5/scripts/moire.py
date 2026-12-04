# Task 5: moire period from the positions of the moire spots in the topography of
# HOPG-irr2-300K_2022_04_26_16_00_29_136.sm4, and the twist angle.
# The image is mirrored in x and z is inverted so that it looks like the Gwyddion view.
# Spot centres are fitted with a 2D lattice P = O + m*a1 + n*a2 (m, n integers);
# the three moire periods are |a1|, |a2| and |a2 - a1|.
import struct
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage as ndi

FILE = '../okt_22/HOPG-irr2-300K_2022_04_26_16_00_29_136.sm4'
N = 512
TOPO_LEFT = 4472216            # byte offset of the Topography [Left] page data (int32)
TOPO_LEFT_HEADER = 4471402     # its page header (x scale in m/px at +56)
A_LIT = 0.246                  # nm, graphite lattice constant
A_MEAS = np.array([15.09 / 63.5, 12.78 / 59, 11.49 / 50])   # nm, our atomic profiles (Gwyddion)

raw = open(FILE, 'rb').read()
px = abs(struct.unpack('<f', raw[TOPO_LEFT_HEADER + 56:TOPO_LEFT_HEADER + 60])[0]) * 1e9   # nm/px
z = -np.frombuffer(raw, '<i4', N * N, TOPO_LEFT).reshape(N, N).astype(float)[:, ::-1]
y, x = np.mgrid[:N, :N]
A = np.c_[x.ravel(), y.ravel(), np.ones(x.size)]
z -= (A @ np.linalg.lstsq(A, z.ravel(), rcond=None)[0]).reshape(N, N)    # plane level
z -= np.median(z, axis=1, keepdims=True)                                  # align rows (median)

# moire spots = local maxima of the smoothed image, refined by a centroid
s = ndi.gaussian_filter(z, 12)
pk = np.argwhere(s == ndi.maximum_filter(s, size=91))
pk = pk[(pk.min(1) > 20) & (pk.max(1) < N - 20)]
P = []
for yy, xx in pk:
    w = s[yy - 10:yy + 11, xx - 10:xx + 11]
    w = w - w.min()
    Y, X = np.mgrid[-10:11, -10:11]
    P.append((xx + (w * X).sum() / w.sum(), yy + (w * Y).sum() / w.sum()))
P = np.array(P) * px
DEFECT = np.array([6.7, 8.3])  # nm, point defect on top of one moire spot (biases its centre)
P = P[np.hypot(*(P - DEFECT).T) > 1.0]

# lattice fit, starting from two neighbour vectors
O = P[np.argmin(np.hypot(*(P - P.mean(0)).T))]
d = P - O
r = np.hypot(*d.T)
nb = d[(r > 2.5) & (r < 6)]
ang = np.degrees(np.arctan2(nb[:, 1], nb[:, 0])) % 360
a1 = nb[np.argmin(ang)]                                         # a2 is about 60 deg from a1
a2 = nb[np.argmin(np.abs((ang - np.degrees(np.arctan2(a1[1], a1[0])) - 60) % 360))]
for _ in range(5):
    I = np.round(np.linalg.solve(np.c_[a1, a2], (P - O).T).T)
    X = np.c_[np.ones(len(P)), I]
    sol = np.linalg.lstsq(X, P, rcond=None)[0]
    O, a1, a2 = sol
res = P - X @ sol
s_res = np.sqrt((res ** 2).sum() / (2 * len(P) - 6))
cov = np.linalg.inv(X.T @ X) * s_res ** 2
sg = -1 if np.hypot(*(a2 - a1)) < np.hypot(*(a2 + a1)) else 1   # third direction: shorter of a2 -+ a1
vecs = [a1, a2, a2 + sg * a1]
errs = [np.sqrt(cov[1, 1]), np.sqrt(cov[2, 2]), np.sqrt(cov[1, 1] + cov[2, 2] + 2 * sg * cov[1, 2])]
D = np.array([np.hypot(*v) for v in vecs])

D_mean, D_err = D.mean(), D.std(ddof=1) / np.sqrt(3)
a_mean, a_err = A_MEAS.mean(), A_MEAS.std(ddof=1) / np.sqrt(3)


def theta(a, D, sa, sD):
    q = a / (2 * D)
    th = 2 * np.arcsin(q)
    dth = 2 / np.sqrt(1 - q ** 2) * np.hypot(sa / (2 * D), a * sD / (2 * D ** 2))
    return np.degrees(th), np.degrees(dth)


print(f'pixel size {px:.5f} nm, {len(P)} moire spots, fit residual {s_res:.3f} nm')
for i, (v, Di, e) in enumerate(zip(vecs, D, errs), 1):
    print(f'  direction {i}: D = {Di:.3f} +- {e:.3f} nm, angle {np.degrees(np.arctan2(-v[1], v[0])):.1f} deg')
print(f'D = {D_mean:.3f} +- {D_err:.3f} nm (mean of 3 directions, standard error)')
print(f'a (atomic profiles) = {a_mean:.4f} +- {a_err:.4f} nm, ratio a_lit/a = {A_LIT / a_mean:.3f}')
print('theta with a = 0.246 nm and uncorrected D: %.2f +- %.2f deg' % theta(A_LIT, D_mean, 0, D_err))
print('theta with a and D from the same image:     %.2f +- %.2f deg' % theta(a_mean, D_mean, a_err, D_err))
print(f'calibrated D = {D_mean * A_LIT / a_mean:.2f} nm')

fig, ax = plt.subplots(figsize=(5, 5))
ax.imshow(z, cmap='afmhot', extent=[0, N * px, N * px, 0],
          vmin=np.percentile(z, 1), vmax=np.percentile(z, 99.5))
ax.plot(P[:, 0], P[:, 1], 'o', mfc='none', mec='C0', ms=10, mew=1.5)
O0 = O + a1 * np.round(np.linalg.solve(np.c_[a1, a2], P[np.argmin(np.hypot(*(P - [6.9, 4.3]).T))] - O))[0] \
    + a2 * np.round(np.linalg.solve(np.c_[a1, a2], P[np.argmin(np.hypot(*(P - [6.9, 4.3]).T))] - O))[1]
ax.plot(*DEFECT, 'x', color='w', ms=8, mew=1.5)
for v, c, lab in zip(vecs, ('C0', 'C2', 'C9'), ('1', '2', '3')):
    st = O0 if lab != '3' else O0 - sg * a1
    ax.annotate('', st + v, st, arrowprops=dict(arrowstyle='->', color=c, lw=2))
    ax.text(*(st + 0.55 * v), lab, color=c, fontsize=13, fontweight='bold')
ax.set_xlabel('$x$ (nm)', fontsize=12); ax.set_ylabel('$y$ (nm)', fontsize=12)
fig.tight_layout()
fig.savefig('t5_moire_fit.png', dpi=200)
