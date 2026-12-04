"""Level 2: generalised Kuramoto / oscillator Ising machine (Wang and Roychowdhury 2019, Eq. 9).

    dphi_i/dtau = -sum_j J_ij sin(phi_i - phi_j) - ks(tau) sin(2 phi_i) + sigma(tau) xi_i(tau)

tau = K t is the time in units of the inverse coupling rate. With K in rad per oscillation
cycle (calibrated on the Level 1 circuit), the number of oscillation cycles is tau / K.
Integrated with Euler-Maruyama for R independent runs at once (phi has shape (R, N)).
For Max-Cut and colouring J = -A (repulsive), for a Hopfield memory J = +W (attractive).
"""
import numpy as np


def coupling_term(phi, J):
    """-sum_j J_ij sin(phi_i - phi_j) for every run, via complex exponentials."""
    z = np.exp(1j * phi)
    S = z @ J.T                      # S_i = sum_j J_ij e^{i phi_j}
    return np.imag(np.conj(z) * S)   # = sum_j J_ij sin(phi_j - phi_i)


def integrate(phi0, J, tau_end, dt=0.05, ks=lambda f: 0.0, sigma=lambda f: 0.0, rng=None):
    """ks(f), sigma(f): schedules as functions of the fraction f = tau/tau_end in [0,1]."""
    rng = np.random.default_rng(0) if rng is None else rng
    phi = np.array(phi0, float).copy()
    n = int(round(tau_end / dt))
    for k in range(n):
        f = k / n
        d = coupling_term(phi, J)
        kk = ks(f)
        if kk:
            d = d - kk * np.sin(2 * phi)
        phi = phi + dt * d
        sg = sigma(f)
        if sg:
            phi = phi + sg * np.sqrt(dt) * rng.standard_normal(phi.shape)
    return np.mod(phi, 2 * np.pi)


def random_regular3(n, rng):
    """Random simple 3-regular graph by the configuration model with rejection."""
    while True:
        stubs = np.repeat(np.arange(n), 3)
        rng.shuffle(stubs)
        e = stubs.reshape(-1, 2)
        if np.any(e[:, 0] == e[:, 1]):
            continue
        e = np.sort(e, axis=1)
        if len({tuple(x) for x in e}) < len(e):
            continue
        A = np.zeros((n, n))
        A[e[:, 0], e[:, 1]] = 1
        A[e[:, 1], e[:, 0]] = 1
        # require connected
        seen, stack = {0}, [0]
        while stack:
            u = stack.pop()
            for v in np.nonzero(A[u])[0]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) == n:
            return A, e


def cut_value(s, edges):
    """s: (..., N) spins +-1; returns number of cut edges."""
    return (s[..., edges[:, 0]] != s[..., edges[:, 1]]).sum(-1)


def maxcut_bruteforce(n, edges):
    """Exact Max-Cut by enumeration (node n-1 fixed to 0), feasible to n of about 22."""
    c = np.arange(2 ** (n - 1), dtype=np.int64)
    best = np.zeros(c.shape, np.int16)
    for a, b in edges:
        ba = (c >> a) & 1 if a < n - 1 else 0
        bb = (c >> b) & 1 if b < n - 1 else 0
        best += (ba ^ bb).astype(np.int16)
    return int(best.max())


def maxcut_sa(A, edges, restarts=64, sweeps=1500, rng=None, T0=2.0, T1=0.05):
    """Simulated annealing baseline (single-spin Metropolis, geometric cooling), vectorised over restarts."""
    rng = np.random.default_rng(1) if rng is None else rng
    n = A.shape[0]
    s = rng.choice([-1.0, 1.0], size=(restarts, n))
    best = cut_value(s, edges).max()
    Ts = T0 * (T1 / T0) ** (np.arange(sweeps) / (sweeps - 1))
    for T in Ts:
        for i in rng.permutation(n):
            # change in cut when flipping i: dC = sum_j A_ij s_i s_j (edges that become cut minus uncut)
            dC = s[:, i] * (s @ A[i])
            acc = (dC >= 0) | (rng.random(restarts) < np.exp(np.minimum(dC, 0) / T))
            s[acc, i] *= -1
        best = max(best, cut_value(s, edges).max())
    return int(best)


def chromatic_number(A):
    """Smallest k with a proper k-colouring, by backtracking (fine for small graphs)."""
    n = A.shape[0]
    order = np.argsort(-A.sum(1))
    for k in range(1, n + 1):
        col = -np.ones(n, int)

        def bt(idx):
            if idx == n:
                return True
            v = order[idx]
            for c in range(k):
                if all(col[u] != c for u in np.nonzero(A[v])[0]):
                    col[v] = c
                    if bt(idx + 1):
                        return True
                    col[v] = -1
            return False

        if bt(0):
            return k, col.copy()
    return n, np.arange(n)


def wilson(k, n, z=1.0):
    """Wilson score interval (default z=1: about 68 %) for k successes in n trials."""
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    den = 1 + z ** 2 / n
    c = (p + z ** 2 / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z ** 2 / (4 * n ** 2)) / den
    return (c - h, c + h)
