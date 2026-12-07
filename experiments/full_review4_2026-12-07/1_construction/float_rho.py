"""FLOATING POINT exploration (not a certificate): rho(P_s) for the moment-curve clusters of lem:B-moment.
rho = max over ball of min over spanned hyperplanes of distance; estimated by dense sampling + Nelder-Mead refinement."""
import numpy as np
from itertools import combinations
from scipy.optimize import minimize

rng = np.random.default_rng(0)

def points(thetas, eta, s, d):
    xs = -1 / np.tan(thetas)
    P = []
    for x in xs:
        base = [eta * x**e for e in range(1, d - 1)]
        z = s / (1j - x)
        P.append(base + [z.real, z.imag])
    return np.array(P)

def hyperplanes(P, d):
    H = []
    for F in combinations(range(len(P)), d):
        Q = P[list(F)]
        A = Q[1:] - Q[0]
        # normal = null vector of A
        u, sv, vt = np.linalg.svd(A)
        nrm = vt[-1]
        H.append((nrm, nrm @ Q[0]))
    return H

def mindist(X, H):
    return np.min(np.stack([np.abs(X @ n - b) for n, b in H]), axis=0)

def rho(P, d, nsamp=400000):
    H = hyperplanes(P, d)
    X = rng.normal(size=(nsamp, d))
    X /= np.linalg.norm(X, axis=1)[:, None]
    r = rng.random(nsamp) ** (1 / d)
    X = np.vstack([X * r[:, None], X])  # interior + sphere
    v = mindist(X, H)
    best = v.max()
    for i in np.argsort(-v)[:20]:
        f = lambda y: -mindist((y / max(1, np.linalg.norm(y)))[None, :], H)[0]
        res = minimize(f, X[i], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 4000})
        best = max(best, -res.fun)
    return best

def gapsin(thetas, d):
    sums = sorted(set(np.round(np.mod([sum(c) for c in combinations(thetas, d)], np.pi), 12)))
    g = [sums[i + 1] - sums[i] for i in range(len(sums) - 1)] + [sums[0] + np.pi - sums[-1]]
    return np.sin(max(g) / 2)

cases = []
# cor:simplex d=2, d=3
for d in (2, 3):
    th = np.array([(k - 0.5) * np.pi / (d + 1) for k in range(1, d + 2)])
    cases.append((f"simplex d={d}", th, d, 0.25))
# thmK d=2, n=5, b={0,1,2,4,7}, N=9
N = 9; th0 = np.pi / (2 * N)
cases.append(("thmK d=2 n=5 N=9", np.array([np.pi * b / N + th0 for b in (0, 1, 2, 4, 7)]), 2, 0.25))

for name, th, d, eta in cases:
    xs = -1 / np.tan(th)
    assert all(eta**2 * sum(x**(2 * e) for e in range(1, d - 1)) < 0.5 for x in xs)
    target = gapsin(th, d)
    print(name, "target sin(G/2) =", round(target, 6))
    for s in (0.3, 0.1, 0.01, 0.001):
        P = points(th, eta, s, d)
        assert np.all(np.linalg.norm(P, axis=1) <= 1)
        print(f"   s={s}: rho ~ {rho(P, d):.6f}")
