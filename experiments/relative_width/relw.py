#!/usr/bin/env python3
"""FLOATING POINT. Relative-width plank covers of the cube C = [-1,1]^d (d = 2: square, d = 3: cube) by planks centred
on the hyperplanes spanned by n points of C.
For a hyperplane H = {<x,u> = m} (|u| = 1) the support function is h(u) = |u_1|+...+|u_d| and w_C(u) = 2 h(u); the
plank {|<x,u> - m| <= t} has relative width 2t / w_C(u) = t / h(u).
(i) Equal relative widths eps: the planks cover C iff eps >= eps(P) := max_{x in C} min_H |<x,u_H> - m_H| / h(u_H);
    total relative width = K * eps(P), K = number of spanned hyperplanes.
eps(P) is computed exactly (up to rounding) by enumerating the vertices of the LPs
    max t  s.t.  sigma_H (<x,u_H> - m_H)/h(u_H) >= t,  x in C,
over all sign vectors: on each face of C of dimension k (3-k... coordinates fixed to +-1), k+1 equalised constraints.
The true objective is evaluated at every candidate; checked against sampling in self_test().
Central version (tiny clusters, all hyperplanes through 0): m_H = 0.
Usage: python3 -I relw.py selftest | python3 -I relw.py general|central d n starts seed [maxfev] | python3 -I relw.py pencil K starts seed
"""
import sys, os, itertools, math, time, json
import numpy as np
from scipy.optimize import minimize

def spanned(P, tol=1e-12):
    P = np.asarray(P, float); n, d = P.shape
    U, m = [], []
    for F in itertools.combinations(range(n), d):
        Q = P[list(F)]; A = Q[1:] - Q[0]
        u = np.cross(A[0], A[1]) if d == 3 else np.array([-A[0][1], A[0][0]])
        nu = np.linalg.norm(u)
        if nu < tol * max(1e-300, np.prod(np.linalg.norm(A, axis=1))): continue
        u = u / nu; U.append(u); m.append(u @ Q[0])
    return np.array(U), np.array(m)

_PLAN = {}
def _plan(K, d):
    if (K, d) in _PLAN: return _PLAN[(K, d)]
    faces = []   # (fixed coords, their values, free coords, active-set idx array, sign array)
    for k in range(0, d + 1):               # k = dimension of the face
        for fixed in itertools.combinations(range(d), d - k):
            free = [c for c in range(d) if c not in fixed]
            for vals in itertools.product([1.0, -1.0], repeat=d - k):
                if k == 0:
                    faces.append((fixed, vals, free, None, None)); continue
                if K < k + 1: continue
                idx, sg = [], []
                for A in itertools.combinations(range(K), k + 1):
                    for s in itertools.product([1.0, -1.0], repeat=k):
                        idx.append(A); sg.append((1.0,) + s)
                faces.append((fixed, vals, free, np.array(idx), np.array(sg)))
    _PLAN[(K, d)] = faces
    return faces

def eps_planes(U, m, w=None, return_x=False):
    """max over x in [-1,1]^d of min_H |<x,u_H> - m_H| / (w_H h(u_H)); w = None means w_H = 1."""
    U = np.asarray(U, float); m = np.asarray(m, float); K, d = U.shape
    h = np.abs(U).sum(1) * (1.0 if w is None else np.asarray(w, float))
    V = U / h[:, None]; c = m / h          # normalised affine functions g_H(x) = <x,V_H> - c_H
    best, bx = -1.0, None
    for fixed, vals, free, idx, sg in _plan(K, d):
        if idx is None:
            X = np.zeros((1, d)); X[0, list(fixed)] = vals
        else:
            k = len(free)
            Vf = V[:, free]; cf = c - V[:, list(fixed)] @ np.array(vals) if fixed else c
            M = np.empty((len(idx), k + 1, k + 1))
            M[:, :, :k] = sg[:, :, None] * Vf[idx]; M[:, :, k] = -1.0
            rhs = sg * cf[idx]
            ok = np.abs(np.linalg.det(M)) > 1e-13
            if not ok.any(): continue
            sol = np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0]
            X = np.zeros((len(sol), d)); X[:, free] = sol[:, :k]
            if fixed: X[:, list(fixed)] = vals
            X = X[np.all(np.abs(X) <= 1 + 1e-10, axis=1)]
            if len(X) == 0: continue
        f = np.min(np.abs(X @ V.T - c[None, :]), axis=1)
        j = int(np.argmax(f))
        if f[j] > best: best, bx = float(f[j]), X[j].copy()
    return (best, bx) if return_x else best

def eps_points(P, return_x=False):
    U, m = spanned(P)
    if len(U) == 0: return (math.inf, None) if return_x else math.inf
    return eps_planes(U, m, return_x=return_x)

def self_test():
    rng = np.random.default_rng(0)
    for d, n, trials in ((2, 4, 40), (2, 6, 20), (3, 5, 15)):
        viol = gap = 0.0
        for _ in range(trials):
            P = rng.uniform(-1, 1, (n, d))
            U, m = spanned(P); e = eps_planes(U, m)
            X = rng.uniform(-1, 1, (200000, d))
            B = rng.uniform(-1, 1, (100000, d)); B[np.arange(100000), rng.integers(0, d, 100000)] = rng.choice([-1, 1], 100000)
            X = np.vstack([X, B])
            h = np.abs(U).sum(1)
            s = np.max(np.min(np.abs(X @ U.T - m) / h, axis=1))
            viol = max(viol, s - e); gap = max(gap, e - s)
        print('d=%d n=%d: %d random sets; max(sampled - exact) = %.2e, max(exact - sampled) = %.2e' % (d, n, trials, viol, gap))
    # sanity: two points (0,-1),(0,1): one central vertical line, the plank of relative width 1 is the whole square
    print('one central line, eps =', eps_points(np.array([[0, -1.0], [0, 1.0]])), '(expect 1)')

def clip(y, d):
    return np.clip(y.reshape(-1, d), -1, 1)

def search(d, n, starts, seed, maxfev=6000, central=False):
    rng = np.random.default_rng(seed)
    K = math.comb(n, d)
    if central:     # tiny cluster at the centre: hyperplanes through 0 with the normals of the d-subsets of Q
        def f(y):
            U, m = spanned(y.reshape(-1, d), tol=1e-9)
            if len(U) < K: return 9.0
            return eps_planes(U, np.zeros(len(U)))
    else:
        f = lambda y: eps_points(clip(y, d))
    best = (math.inf, None); vals = []; t0 = time.time()
    for s in range(starts):
        typ = s % 3
        if central or typ == 0: y = rng.uniform(-1, 1, n * d)
        elif typ == 1: y = rng.choice([-1.0, 1.0], n * d) * rng.uniform(0.6, 1.2, n * d)   # near the boundary
        else: y = rng.uniform(-0.3, 0.3, n * d)
        for _ in range(3):
            r = minimize(f, y, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxfev': maxfev, 'adaptive': True})
            y = r.x
        vals.append(r.fun)
        if r.fun < best[0]: best = (r.fun, r.x)
    P = best[1].reshape(-1, d) if central else clip(best[1], d)
    if central: P = P - P.mean(0); P /= np.abs(P).max()
    print('d=%d n=%d K=%d %s: best eps = %.6f, total K*eps = %.6f (Ball: >= 1); %d starts, %.0f s'
          % (d, n, K, 'CENTRAL (tiny cluster limit)' if central else 'general', best[0], K * best[0], starts, time.time() - t0))
    print('   sorted totals:', ' '.join('%.4f' % (K * v) for v in sorted(vals)[:10]))
    print('   best P:', np.array2string(P, precision=5, suppress_small=True).replace('\n', ''), flush=True)
    return dict(d=d, n=n, K=K, central=central, eps=best[0], total=K * best[0], P=P.tolist(), totals=sorted(K * v for v in vals))

def pencil_search(d, K, starts, seed, maxfev=20000):
    """d = 2 only: K free central lines (not necessarily spanned), minimise eps; a reference for tiny clusters."""
    rng = np.random.default_rng(seed)
    def f(phi):
        U = np.c_[np.cos(phi), np.sin(phi)]
        return eps_planes(U, np.zeros(K))
    best = (math.inf, None); t0 = time.time()
    for s in range(starts):
        phi = np.sort(rng.uniform(0, math.pi, K)) if s else (np.arange(K) + 0.5) * math.pi / K
        for _ in range(3):
            r = minimize(f, phi, method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-13, 'maxfev': maxfev, 'adaptive': True})
            phi = r.x
        if r.fun < best[0]: best = (r.fun, np.sort(np.mod(r.x, math.pi)))
    print('FREE CENTRAL PENCIL d=2 K=%d: best eps = %.6f, K*eps = %.6f; angles/pi = %s  (%.0f s)'
          % (K, best[0], K * best[0], np.array2string(best[1] / math.pi, precision=4), time.time() - t0), flush=True)
    return dict(K=K, eps=best[0], total=K * best[0], angles=list(best[1]))

if __name__ == '__main__':
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:], flush=True)
    if sys.argv[1] == 'selftest':
        self_test()
    elif sys.argv[1] == 'pencil':
        K, starts, seed = map(int, sys.argv[2:5])
        json.dump(pencil_search(2, K, starts, seed), open('res_pencil_K%d.json' % K, 'w'), indent=1)
    else:
        d, n, starts, seed = map(int, sys.argv[2:6])
        maxfev = int(sys.argv[6]) if len(sys.argv) > 6 else 6000
        central = sys.argv[1] == 'central'
        res = search(d, n, starts, seed, maxfev, central)
        fn = 'res_%s_d%d_n%d.json' % ('central' if central else 'general', d, n)
        json.dump(res, open(fn, 'w'), indent=1)
