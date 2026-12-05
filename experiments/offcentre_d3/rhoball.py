#!/usr/bin/env python3
"""FLOATING POINT. Covering radius of affine hyperplanes in the closed unit ball B^d (d = 2, 3):
    rho = max_{x in B^d} min_i |<x,u_i> - m_i|      (u_i unit normals).
Exact KKT enumeration (generalises ../simplex_d3/rho_fast.py from d+1 to any number K of hyperplanes):
for each sign vector sigma the problem max t s.t. sigma_i(<x,u_i>-m_i) >= t, |x| <= 1 is convex; its maximiser is
  * an interior point with d+1 equalised constraints (a (d+1)x(d+1) linear system), or
  * a sphere point x = U_A^T y with an active set A, |A| = k <= d, equalised (x in the cone of the active normals),
    giving y = t a + b and a quadratic |x|^2 = 1 in t.
Every candidate in the ball is evaluated with the TRUE objective and the maximum is returned (a missed candidate
could only make the returned value too small; checked against sampling in self_test). The first sign is fixed to +1
(sigma -> -sigma gives the same candidate points).
rho(P) for a point set P: K = all hyperplanes through d affinely independent points of P (degenerate d-subsets,
|normal| < 1e-12 * product of the edge lengths from the first point, are skipped: removing hyperplanes can only increase rho).
"""
import itertools, math
import numpy as np

def spanned(P, tol=1e-12):
    P = np.asarray(P, float); n, d = P.shape
    U, m = [], []
    for F in itertools.combinations(range(n), d):
        Q = P[list(F)]
        A = Q[1:] - Q[0]
        if d == 3:
            u = np.cross(A[0], A[1])
        elif d == 2:
            u = np.array([-A[0][1], A[0][0]])
        else:
            u = np.linalg.svd(A)[2][-1] * (1.0 if np.linalg.matrix_rank(A) == d - 1 else 0.0)
        nu = np.linalg.norm(u)
        if nu < tol * max(1e-300, np.prod(np.linalg.norm(A, axis=1))): continue   # relative tolerance
        u = u / nu; U.append(u); m.append(u @ Q[0])
    return np.array(U), np.array(m)

_PLAN = {}
def _plan(K, d):
    key = (K, d)
    if key in _PLAN: return _PLAN[key]
    groups = []
    for k in range(1, d + 1):
        idx, sg = [], []
        for A in itertools.combinations(range(K), k):
            for s in itertools.product([1.0, -1.0], repeat=k - 1):
                idx.append(A); sg.append((1.0,) + s)
        if idx: groups.append((k, np.array(idx), np.array(sg)))
    iidx, isg = [], []
    if K >= d + 1:
        for A in itertools.combinations(range(K), d + 1):
            for s in itertools.product([1.0, -1.0], repeat=d):
                iidx.append(A); isg.append((1.0,) + s)
    _PLAN[key] = (groups, np.array(iidx, dtype=int).reshape(-1, d + 1), np.array(isg).reshape(-1, d + 1))
    return _PLAN[key]

def rho_planes(U, m, return_x=False, sphere_only=False, chunk=20000):
    U = np.asarray(U, float); m = np.asarray(m, float)
    K, d = U.shape
    groups, iidx, isg = _plan(K, d)
    best, bx = -1.0, None
    def consider(X):
        nonlocal best, bx
        if len(X) == 0: return
        X = X[np.einsum('bi,bi->b', X, X) <= 1 + 1e-10]
        if len(X) == 0: return
        vals = np.min(np.abs(X @ U.T - m[None, :]), axis=1)
        j = int(np.argmax(vals))
        if vals[j] > best: best, bx = float(vals[j]), X[j].copy()
    if not sphere_only and len(iidx):
        for s0 in range(0, len(iidx), chunk):
            idx = iidx[s0:s0 + chunk]; sg = isg[s0:s0 + chunk]
            M = np.empty((len(idx), d + 1, d + 1))
            M[:, :, :d] = sg[:, :, None] * U[idx]; M[:, :, d] = -1.0
            rhs = sg * m[idx]
            ok = np.abs(np.linalg.det(M)) > 1e-12
            if ok.any():
                consider(np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0][:, :d])
    for k, idx, sg in groups:
        UA = U[idx]
        G = UA @ np.transpose(UA, (0, 2, 1))
        good = np.abs(np.linalg.det(G)) > 1e-12
        if not good.any(): continue
        UA, G, sgk, mA = UA[good], G[good], sg[good], m[idx[good]]
        a = np.linalg.solve(G, sgk[..., None])[..., 0]
        b = np.linalg.solve(G, mA[..., None])[..., 0]
        Ga = np.einsum('bij,bj->bi', G, a); Gb = np.einsum('bij,bj->bi', G, b)
        qa = np.einsum('bi,bi->b', a, Ga); qb = np.einsum('bi,bi->b', a, Gb); qc = np.einsum('bi,bi->b', b, Gb) - 1.0
        disc = qb * qb - qa * qc
        r = (disc >= 0) & (qa > 1e-15)
        if not r.any(): continue
        sq = np.sqrt(disc[r])
        for sgn in (1.0, -1.0):
            t = (-qb[r] + sgn * sq) / qa[r]
            y = t[:, None] * a[r] + b[r]
            X = np.einsum('bi,bij->bj', y, UA[r])
            X /= np.maximum(np.linalg.norm(X, axis=1), 1e-300)[:, None]   # project rounding onto the sphere
            consider(X)
    return (best, bx) if return_x else best

def rho(P, return_x=False):
    U, m = spanned(P)
    if len(U) == 0:
        return (1.0, None) if return_x else 1.0
    return rho_planes(U, m, return_x)

def sampled(U, m, N=200000, seed=0, polish=True):
    """Independent lower estimate: sphere + ball sampling, then Nelder-Mead polishing of the best 20 samples."""
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed); d = U.shape[1]
    Y = rng.normal(size=(N, d)); Y /= np.linalg.norm(Y, axis=1)[:, None]
    Z = Y * rng.uniform(0, 1, size=(N, 1)) ** (1 / d)
    X = np.vstack([Y, Z])
    f = np.min(np.abs(X @ U.T - m), axis=1)
    best = float(f.max())
    if polish:
        def g(z):
            x = z / max(1.0, np.linalg.norm(z))
            return -np.min(np.abs(U @ x - m))
        for j in np.argsort(-f)[:20]:
            r = minimize(g, X[j], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 4000})
            best = max(best, -r.fun)
    return best

if __name__ == '__main__':
    import sys, time
    t0 = time.time()
    # d = 2 square: rho = 1/sqrt(10 + 4 sqrt 2)
    h = 1 / math.sqrt(10 + 4 * math.sqrt(2))
    sq = np.array([[h, h], [-h, h], [-h, -h], [h, -h]])
    print('square d=2: rho = %.12f, h = %.12f' % (rho(sq), h))
    # d = 3 simplices: compare with ../simplex_d3/rho_fast.py
    sys.path.insert(0, '../simplex_d3')
    try:
        import rho_fast
        rng = np.random.default_rng(0); mx = 0
        for _ in range(200):
            P = rng.normal(size=(4, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
            mx = max(mx, abs(rho(P) - rho_fast.rho(P)))
        print('d=3 simplices vs simplex_d3/rho_fast: max |diff| over 200 =', mx)
    except ImportError as e:
        print('rho_fast not importable:', e)
    # random 5- and 6-point sets in B^3: KKT value >= sampled value, gap small
    rng = np.random.default_rng(1)
    for n, trials in ((5, 30), (6, 15)):
        worst_gap, viol = 0.0, 0.0
        for _ in range(trials):
            P = rng.normal(size=(n, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None] * rng.uniform(1, 2)
            U, m = spanned(P)
            r = rho_planes(U, m); s = sampled(U, m, N=60000, seed=int(rng.integers(1 << 30)))
            viol = max(viol, s - r); worst_gap = max(worst_gap, r - s)
        print('n=%d: %d random sets; max(sampled - KKT) = %.2e (must be <= ~1e-12), max(KKT - sampled) = %.2e'
              % (n, trials, viol, worst_gap))
    P = rng.normal(size=(6, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
    t1 = time.time()
    for _ in range(20): rho(P)
    print('time per rho, n=6 (K=20): %.1f ms' % ((time.time() - t1) / 20 * 1e3))
    P = P[:5]; t1 = time.time()
    for _ in range(50): rho(P)
    print('time per rho, n=5 (K=10): %.1f ms' % ((time.time() - t1) / 50 * 1e3))
    print('total %.1f s' % (time.time() - t0))
