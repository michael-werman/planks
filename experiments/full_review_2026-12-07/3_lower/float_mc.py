# FLOATING-POINT sanity checks (not certificates) for packet 3_lower:
# random P in B^d (d=2,3), approximate rho(P) by sampling + local refinement,
# then test Lemma tilt (v from max of sum|<u,v>|), localisation, Lemma two-caps,
# Lemma incidences, Lemma second-moment.  Also rho of the square in Remark rem:square.
import numpy as np
from itertools import combinations
from math import comb
rng = np.random.default_rng(7)

def hyperplanes(P):
    d = P.shape[1]; out = []
    for F in combinations(range(len(P)), d):
        Q = P[list(F)]
        M = Q[1:] - Q[0]
        # normal = null vector of M
        _, s, vt = np.linalg.svd(M if d > 1 else M.reshape(1, -1))
        if d - 1 < d and (len(s) < d - 1 or s[-1] < 1e-9):
            out.append((F, None)); continue
        u = vt[-1]; u /= np.linalg.norm(u); m = u @ Q[0]
        out.append((F, (u, m)))
    return out

def min_dist(X, H):
    U = np.array([h[0] for h in H]); m = np.array([h[1] for h in H])
    return np.min(np.abs(X @ U.T - m), axis=1)

def rho(P, Hs, d, N=200000):
    X = rng.normal(size=(N, d)); X /= np.linalg.norm(X, axis=1)[:, None]
    X *= rng.random(N)[:, None] ** (1 / d)
    S = rng.normal(size=(N // 4, d)); S /= np.linalg.norm(S, axis=1)[:, None]
    X = np.vstack([X, S])
    md = min_dist(X, Hs)
    idx = np.argsort(md)[-30:]
    best = md.max()
    for i in idx:  # local random refinement
        x = X[i].copy(); f = md[i]; step = 0.05
        for _ in range(400):
            y = x + step * rng.normal(size=d)
            if np.linalg.norm(y) > 1: y /= np.linalg.norm(y)
            fy = min_dist(y[None], Hs)[0]
            if fy > f: x, f = y, fy
            else: step *= 0.98
        best = max(best, f)
    return best

def best_v(Hs, d, N=200000):
    U = np.array([h[0] for h in Hs])
    V = rng.normal(size=(N, d)); V /= np.linalg.norm(V, axis=1)[:, None]
    vals = np.abs(V @ U.T).sum(1)
    i = vals.argmax(); return V[i], vals[i]

worst = {}
for trial in range(300):
    d = 2 if trial < 200 else 3
    n = rng.integers(d + 1, d + 5)
    P = rng.normal(size=(n, d)); P /= np.linalg.norm(P, axis=1)[:, None]
    P *= rng.random(n)[:, None] ** rng.choice([1.0, 3.0, 0.2])
    allH = hyperplanes(P)
    Hl = [h for _, h in allH if h is not None]
    if not Hl: continue
    # distinct hyperplanes
    distinct = []
    for (u, m) in Hl:
        if not any(abs(abs(u @ u2) - 1) < 1e-9 and abs(m - np.sign(u @ u2) * m2) < 1e-9 for u2, m2 in distinct):
            distinct.append((u, m))
    K = comb(n, d)
    eps = rho(P, Hl, d)
    v, S = best_v(Hl, d)
    # tilt: S >= 1/eps (Bang) up to sampling error
    worst.setdefault('bang', []).append(S * eps)
    def orient(u, m):
        return (u, m) if u @ v >= 0 else (-u, -m)
    t = P @ v; m0 = t.mean()
    gam = []; sF = []; dF = []
    for F, h in allH:
        if h is None:
            gam.append(1.0); sF.append(1.0); dF.append(m0); continue
        u, m = orient(*h); c = u @ v
        gam.append(1 - c); sF.append(np.sqrt(max(0, 1 - c * c))); tau = m * c; dF.append(m0 - tau)
        for p in F:  # localisation for points
            assert abs(t[p] - tau) <= np.sqrt(max(0, 1 - c * c)) + 1e-9
    gam = np.array(gam); sF = np.array(sF); dF = np.array(dF)
    worst.setdefault('tilt', []).append((K - 1 / eps) - gam.sum())  # should be >= ~0
    th = (n - d) / (n * (d - 1))
    worst.setdefault('inc', []).append((1 + th) * (sF**2).sum() - (dF**2).sum())
    if eps < 1:
        SH = 0
        for (u, m) in distinct:
            u, m = orient(u, m); c = u @ v
            SH += (1 - c * c) + (m0 - m * c) ** 2
        rhs = (1 - eps**2 - 2 * eps**3) / (6 * eps)
        worst.setdefault("twocaps_diff", []).append(SH - rhs)
        if rhs > 0: worst.setdefault("twocaps_ratio(rhs>0)", []).append(SH / rhs)
    worst.setdefault('second', []).append((K * eps - 1 / (K * eps)) - (1 - eps**2 - 2 * eps**3) / (6 * (2 + th)))
    worst.setdefault('Keps', []).append(K * eps)
for k, a in worst.items():
    a = np.array(a); print(f"{k:8s} min={a.min():.6g}  (n={len(a)})")

# square remark
h = 1 / np.sqrt(10 + 4 * np.sqrt(2))
P = np.array([[h, h], [h, -h], [-h, h], [-h, -h]])
Hl = [hh for _, hh in hyperplanes(P) if hh is not None]
print("square: #lines", len(Hl), " rho approx", rho(P, Hl, 2), " h", h, " sin(pi/12)", np.sin(np.pi / 12))
