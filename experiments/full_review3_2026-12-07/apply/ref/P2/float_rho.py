"""FLOATING POINT sanity check (not a certificate): rho(P_s) for the simplex construction,
d=2,3, small s, by sampling the unit ball. Compare with sin(pi/(2(d+1))).
Run: python3 -I -B float_rho.py
"""
import numpy as np
from itertools import combinations

def pts(d, s, eta):
    th = [(k - 0.5) * np.pi / (d + 1) for k in range(1, d + 2)]
    out = []
    for t in th:
        x = -1 / np.tan(t)
        a = np.sin(t) * np.exp(-1j * t)
        out.append([eta * x**e for e in range(1, d - 1)] + [s * a.real, s * a.imag])
    return np.array(out)

def rho(P, d, N):
    rng = np.random.default_rng(0)
    X = rng.normal(size=(N, d)); X /= np.linalg.norm(X, axis=1)[:, None]
    X *= rng.random(N)[:, None] ** (1 / d)
    X = np.vstack([X, np.eye(d), -np.eye(d)])
    # also dense sphere sample (max is on sphere typically)
    S = rng.normal(size=(N, d)); S /= np.linalg.norm(S, axis=1)[:, None]
    X = np.vstack([X, S])
    dmin = np.full(len(X), np.inf)
    for F in combinations(range(len(P)), d):
        Q = P[list(F)]
        A = Q[1:] - Q[0]
        # normal = null vector of A
        _, _, vt = np.linalg.svd(A)
        nrm = vt[-1]
        dmin = np.minimum(dmin, np.abs((X - Q[0]) @ nrm))
    return dmin.max()

for d in (2, 3):
    th = [(k - 0.5) * np.pi / (d + 1) for k in range(1, d + 2)]
    eta = 0.99 * np.sqrt(0.5) / max(1e-12, max(np.linalg.norm([(-1/np.tan(t))**e for e in range(1, d-1)]) for t in th)) if d > 2 else 1.0
    for s in (0.7, 0.1, 0.01, 0.001):
        P = pts(d, s, eta)
        assert np.all(np.linalg.norm(P, axis=1) <= 1)
        print(f"d={d} s={s}: rho~{rho(P, d, 200000):.5f}  target {np.sin(np.pi/(2*(d+1))):.5f}  (float, sampled)")
