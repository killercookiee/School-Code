"""READ ME FIRST (for the student): a network of oscillators that colours a map.
Picture one VO2 relaxation oscillator per country and a small capacitor across every land border. Capacitive
coupling pushes two oscillators half a period apart (anti-phase; shown at circuit level in l1_coupling_type.py),
so bordering countries try to sit far apart on the phase circle. Reduced to phases only (Kuramoto model):
    dphi_i/dtau = sum over neighbours j of sin(phi_i - phi_j)  +  noise that fades out,
which runs downhill on the energy E = sum over borders of cos(phi_i - phi_j), lowest when neighbours are opposite.
Reading the final phases around the circle and starting a new colour whenever a neighbour is met gives the colouring.
From our device: nothing here is fitted directly; the time unit tau becomes oscillator cycles through the coupling
K = 0.076 rad per cycle that l1_waveforms.py measured for two R5C5 oscillators (V_set 2.79 V, V_reset 0.29 V,
R_S 10 kOhm, C 1 nF, coupling capacitor 5 % of C), so one tau unit is about 13 cycles of the ~60 kHz oscillator.
Things to try: the noise amplitude (0.3) or tau_end (60) in run(); remove or add pairs in BORDERS; put in your own
graph (e.g. MANUAL_EDGES); compare the two read-outs in the printed json.
Caveat: an idealised phase model of identical oscillators (no V_set spread); nothing was measured.

Level 2, program (a): colour the map of South America with repulsively coupled phase oscillators.

Model: dphi_i/dtau = sum_j A_ij sin(phi_i - phi_j) + sigma(tau) xi   (pure repulsion, no harmonic
injection; the phase-model analogue of capacitive coupling, Parihar et al. 2017).
200 random starts; noise sigma decreases linearly from 0.3 to 0 over the first 70 % of tau_end = 60.
Two read-outs, both fixed before the runs:
  (1) circular ordering + greedy colouring (Parihar et al. 2017): go around the phase circle, keep a
      node in the current colour if it has no neighbour there, otherwise open a new colour; the
      minimum over all starting points is reported;
  (2) naive phase clusters: split the sorted phases at gaps larger than 30 degrees; the read-out is
      valid if no two neighbours share a cluster.
Graphs: the 13 countries/territories of South America (land borders) and the manual's 6-node graph.
Runtime: about 10 s.
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from common import OI, style, save, RESULTS
from phase_model import integrate, chromatic_number, wilson

NAMES = ["Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador", "French Guiana",
         "Guyana", "Paraguay", "Peru", "Suriname", "Uruguay", "Venezuela"]
ABBR = ["AR", "BO", "BR", "CL", "CO", "EC", "GF", "GY", "PY", "PE", "SR", "UY", "VE"]
BORDERS = [("AR", "BO"), ("AR", "BR"), ("AR", "CL"), ("AR", "PY"), ("AR", "UY"),
           ("BO", "BR"), ("BO", "CL"), ("BO", "PY"), ("BO", "PE"),
           ("BR", "CO"), ("BR", "GF"), ("BR", "GY"), ("BR", "PY"), ("BR", "PE"), ("BR", "SR"),
           ("BR", "UY"), ("BR", "VE"), ("CL", "PE"), ("CO", "EC"), ("CO", "PE"), ("CO", "VE"),
           ("EC", "PE"), ("GY", "SR"), ("GY", "VE"), ("SR", "GF")]
# approximate centroid (longitude, latitude) in degrees, for drawing only
POS = {"AR": (-65, -35), "BO": (-64.5, -17), "BR": (-51, -10), "CL": (-71, -32), "CO": (-73.5, 4),
       "EC": (-78.5, -1.5), "GF": (-49, 3.5), "GY": (-61, 6.5), "PY": (-58, -23.5), "PE": (-75, -9.5),
       "SR": (-55, 5), "UY": (-56, -33), "VE": (-67, 9)}
# manual Fig. I.3.4b: 1 Brazil, 2 west coast (Chile/Peru/...), 3 Bolivia, 4 Paraguay, 5 Uruguay, 6 Argentina
MANUAL_EDGES = [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 3), (2, 6), (3, 4), (3, 6), (4, 6), (5, 6)]


def adjacency_sa():
    idx = {a: i for i, a in enumerate(ABBR)}
    A = np.zeros((13, 13))
    for a, b in BORDERS:
        A[idx[a], idx[b]] = A[idx[b], idx[a]] = 1
    return A


def adjacency_manual():
    A = np.zeros((6, 6))
    for a, b in MANUAL_EDGES:
        A[a - 1, b - 1] = A[b - 1, a - 1] = 1
    return A


def greedy_circular(phi, A):
    n = len(phi)
    order = np.argsort(phi)
    best = None
    for s0 in range(n):
        col = -np.ones(n, int)
        c, members = 0, []
        for v in np.roll(order, -s0):
            if any(A[v, u] for u in members):
                c += 1
                members = []
            col[v] = c
            members.append(v)
        if best is None or col.max() < best.max():
            best = col
    return best.max() + 1, best


def clusters(phi, gap=np.deg2rad(30)):
    order = np.argsort(phi)
    p = phi[order]
    gaps = np.diff(np.r_[p, p[0] + 2 * np.pi])
    cuts = np.nonzero(gaps > gap)[0]
    lab = np.zeros(len(phi), int)
    if len(cuts) == 0:
        return lab, 1, np.ptp(p)
    # start after the first cut so that clusters do not wrap
    start = (cuts[0] + 1) % len(p)
    k, diam, first = 0, [], start
    seq = np.roll(np.arange(len(p)), -start)
    cur = [seq[0]]
    for a, b in zip(seq[:-1], seq[1:]):
        if a in cuts:
            k += 1
            cur = []
        lab[order[b]] = k
        cur.append(b)
    lab[order[seq[0]]] = 0
    # cluster diameters
    for c in range(k + 1):
        ph = phi[lab == c]
        z = np.exp(1j * ph)
        m = np.angle(z.mean())
        diam.append(np.ptp((ph - m + np.pi) % (2 * np.pi)))
    return lab, k + 1, max(diam)


def run(A, nrun=200, seed=0, tau_end=60.0):
    rng = np.random.default_rng(seed)
    n = A.shape[0]
    phi0 = rng.uniform(0, 2 * np.pi, (nrun, n))
    phi = integrate(phi0, -A, tau_end, dt=0.05, sigma=lambda f: 0.3 * max(0.0, 1 - f / 0.7), rng=rng)
    return (phi,) + readout(phi, A)


def run_h4(A, nrun=200, seed=1, tau_end=60.0):
    """Extension (our choice, not in the brief's model): add -ks sin(4 phi_i), ks ramped 0 -> 1,
    so that the phases are pushed to the four values 0, 90, 180, 270 deg; read the colour as the
    nearest of the four and check the colouring directly."""
    rng = np.random.default_rng(seed)
    n = A.shape[0]
    phi = rng.uniform(0, 2 * np.pi, (nrun, n))
    dt, steps = 0.05, int(tau_end / 0.05)
    for k in range(steps):
        f = k / steps
        d = np.imag(np.conj(np.exp(1j * phi)) * (np.exp(1j * phi) @ (-A).T)) - min(1.0, f / 0.5) * np.sin(4 * phi)
        phi = phi + dt * d + 0.3 * max(0.0, 1 - f / 0.7) * np.sqrt(dt) * rng.standard_normal(phi.shape)
    col = np.round(np.mod(phi, 2 * np.pi) / (np.pi / 2)).astype(int) % 4
    valid = np.array([not any(A[i, j] and c[i] == c[j] for i in range(n) for j in range(i + 1, n)) for c in col])
    return valid


def readout(phi, A):
    nrun, n = phi.shape
    ncol_g, ok_cl, ncl, diam = [], [], [], []
    for r in range(nrun):
        k, col = greedy_circular(phi[r], A)
        ncol_g.append(k)
        lab, kc, d = clusters(phi[r])
        valid = not any(A[i, j] and lab[i] == lab[j] for i in range(n) for j in range(i + 1, n))
        ok_cl.append(valid)
        ncl.append(kc)
        diam.append(np.rad2deg(d))
    return np.array(ncol_g), np.array(ok_cl), np.array(ncl), np.array(diam)


res = {}
for name, A in (("south_america_13", adjacency_sa()), ("manual_6", adjacency_manual())):
    chi, _ = chromatic_number(A)
    phi, ng, okc, ncl, diam = run(A)
    v4 = run_h4(A)
    # adjacent pairs that ended within 10 deg of each other (a failure of the physics, hidden by the read-out)
    merged = np.array([any(A[i, j] and abs(np.angle(np.exp(1j * (p[i] - p[j])))) < np.deg2rad(10)
                           for i in range(len(p)) for j in range(i + 1, len(p))) for p in phi])
    hist = {int(k): int((ng == k).sum()) for k in np.unique(ng)}
    k_ok = int((ng == chi).sum())
    lo, hi = wilson(k_ok, len(ng))
    vclu = okc & (ncl == chi)
    res[name] = dict(n_nodes=int(A.shape[0]), n_edges=int(A.sum() / 2), chromatic_number=chi,
                     greedy_colours_histogram=hist, greedy_success=k_ok / len(ng),
                     greedy_success_68ci=[lo, hi],
                     clusters_valid_fraction=float(okc.mean()),
                     clusters_valid_and_chi=float(vclu.mean()),
                     cluster_count_histogram={int(k): int((ncl == k).sum()) for k in np.unique(ncl)},
                     runs_with_merged_neighbours=float(merged.mean()),
                     h4_direct_readout_success=float(v4.mean()),
                     h4_68ci=list(wilson(int(v4.sum()), len(v4))),
                     median_cluster_diameter_deg=float(np.median(diam[okc])) if okc.any() else None)
    print(name, json.dumps(res[name]))
    if name == "south_america_13":
        phi_sa, ng_sa = phi, ng
json.dump(res, open(RESULTS / "l2_coloring.json", "w"), indent=1)

# ---- figure: one representative successful run on the 13-node map ----------------------------------
A = adjacency_sa()
r = int(np.nonzero(ng_sa == res["south_america_13"]["chromatic_number"])[0][0])
k, col = greedy_circular(phi_sa[r], A)
# rotate phases so that the first colour class sits near 0
phi = (phi_sa[r] - phi_sa[r][col == 0].mean()) % (2 * np.pi)
cols = [OI[0], OI[1], OI[2], OI[3], OI[4], OI[5]]
style()
fig = plt.figure(figsize=(7.4, 4.6))
ax = fig.add_axes([0.02, 0.06, 0.5, 0.9])
for a, b in BORDERS:
    (x1, y1), (x2, y2) = POS[a], POS[b]
    ax.plot([x1, x2], [y1, y2], color="0.6", lw=1.2, zorder=1)
for i, a in enumerate(ABBR):
    x, y = POS[a]
    ax.scatter(x, y, s=430, color=cols[col[i]], edgecolor="k", zorder=2)
    ax.text(x, y, a, ha="center", va="center", fontsize=10, color="white" if col[i] in (0, 1, 3) else "k",
            zorder=3, fontweight="bold")
ax.set_aspect("equal")
ax.axis("off")
axp = fig.add_axes([0.55, 0.12, 0.42, 0.75], projection="polar")
groups = {}
for i, a in enumerate(ABBR):
    axp.annotate("", xy=(phi[i], 1.0), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=cols[col[i]], lw=1.8))
    key = int(round(np.rad2deg(phi[i]) / 4))
    groups.setdefault(key, []).append(i)
for key, members in groups.items():
    th = np.mean([phi[i] for i in members])
    axp.text(th, 1.2, ",".join(ABBR[i] for i in members), ha="center", va="center", fontsize=9,
             color=cols[col[members[0]]])
axp.set_rticks([])
axp.set_ylim(0, 1.25)
axp.set_thetagrids([0, 90, 180, 270], ["0", "90", "180", "270 deg"])
save(fig, "G3b_map_coloring")
