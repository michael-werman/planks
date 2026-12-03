#!/usr/bin/env python3
"""FLOATING POINT. Degenerate limits of simplices for d = 3 (feasibility study for a branch and bound).

The closure, in plane space, of the facet-plane quadruples of tetrahedra with vertices in B^3 consists of the genuine
tetrahedra plus quadruples of planes through ONE common point p in B^3 (every degeneration -- merging vertices, a triple
of planes sharing a line, coincident planes, needles -- ends there; derivation by hand in NOTES.md, NOT refereed).
So the degenerate regime is G(r) = min over four planes through p, |p| = r, of
    rho = max_{x in B^3} min_i |<x - p, u_i>|.
The central-line pencil (planes containing the line 0p, normals at angles pi/4) gives sin(pi/8) for every r.

Modes
  G  runs maxiter         : minimise rho over 4 planes through p = r e3, r in a grid
  H  runs maxiter         : pencils: four planes through a common line at distance delta from 0 (a planar problem:
                            four lines through a point at distance delta from the centre of the unit disc)
  W  runs maxiter         : the same with r free in [0,1], penalised to stay at window distance >= eta from the
                            extremal pencil (eta grid); window distance as in Proposition prop:window:
                            min over rotations/labels/signs of max_k |eps_k R u_k - q_k| + max_k |m_k|
                            (rotation from Procrustes, so this is an UPPER bound for the true distance: conservative).
"""
import sys, math, itertools, numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho_planes
S = math.sin(math.pi / 8)
E3 = np.array([0.0, 0.0, 1.0])
Q = np.array([[math.cos(k * math.pi / 4), math.sin(k * math.pi / 4), 0.0] for k in range(4)])
PERMS = np.array(list(itertools.permutations(range(4))))
SIGNS = np.array(list(itertools.product([1.0, -1.0], repeat=4)))

def normals(z):
    U = z[:12].reshape(4, 3); n = np.linalg.norm(U, axis=1)
    return None if n.min() < 1e-6 else U / n[:, None]

def rho_conc(U, p):
    return rho_planes(U, U @ p)

def window_dist(U, m):
    """max_k |eps_k R u_k - q_k| + max|m|, R from Procrustes per labelling/sign (upper bound for the min over R)."""
    A = (SIGNS[None, :, :, None] * U[PERMS][:, None, :, :]).reshape(-1, 4, 3)   # (384, 4, 3): eps_k u_{perm k}
    H = np.einsum('bki,kj->bij', A, Q)                                          # sum_k a_k q_k^T
    Uu, _, Vt = np.linalg.svd(H)
    D = np.ones((len(H), 3)); D[:, 2] = np.sign(np.linalg.det(Uu @ Vt))
    R = np.einsum('bij,bj,bjk->bki', Uu, D, Vt)                                 # R with R a_k ~ q_k
    err = np.linalg.norm(np.einsum('bij,bkj->bki', R, A) - Q[None], axis=2).max(axis=1)
    return float(err.min() + np.abs(m).max())

def diag(U, p):
    sv = np.linalg.svd(U, compute_uv=False); w = np.linalg.svd(U)[2][-1]
    line_dist = float(np.linalg.norm(np.cross(w, p)))       # distance of the line p + R w from 0
    B = np.linalg.svd(np.eye(3) - np.outer(w, w))[0][:, :2]       # basis of the plane orthogonal to w
    H = U @ B                                                       # horizontal parts of the normals
    ang = sorted(np.degrees(np.arctan2(H[:, 1], H[:, 0])) % 180)
    gaps = np.diff(list(ang) + [ang[0] + 180])
    return dict(smin=float(sv[-1]), line_dist=line_dist, gaps=[round(float(g), 1) for g in gaps])

def objG(z, r):
    U = normals(z); return 10.0 if U is None else rho_conc(U, r * E3)

def objW(z, eta):
    U = normals(z)
    if U is None: return 10.0
    r = min(1.0, abs(z[12])); p = r * E3
    return rho_conc(U, p) + 5.0 * max(0.0, eta - window_dist(U, U @ p))

def runG(a):
    r, seed, maxiter = a
    res = differential_evolution(objG, [(-1, 1)] * 12, args=(r,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                 polish=False)
    r2 = minimize(objG, res.x, args=(r,), method='Nelder-Mead', options=dict(maxfev=20000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    U = normals(z); p = r * E3
    return r, seed, rho_conc(U, p), window_dist(U, U @ p), diag(U, p)

def pencil(th):
    return np.c_[np.cos(th), np.sin(th), np.zeros(len(th))]

def objH(z, dl):
    return rho_conc(pencil(z), dl * np.array([1.0, 0.0, 0.0]))       # q on the e1 axis; 4 free angles

def runH(a):
    dl, seed, maxiter = a
    res = differential_evolution(objH, [(0, math.pi)] * 4, args=(dl,), seed=seed, maxiter=maxiter, tol=1e-14, polish=False)
    r2 = minimize(objH, res.x, args=(dl,), method='Nelder-Mead', options=dict(maxfev=5000, xatol=1e-12, fatol=1e-14))
    z = r2.x if r2.fun < res.fun else res.x
    ang = sorted(np.degrees(z) % 180)                    # directions of the normals relative to the direction of q
    return dl, seed, min(r2.fun, res.fun), [round(float(t), 2) for t in ang]

def runW(a):
    eta, seed, maxiter = a
    res = differential_evolution(objW, [(-1, 1)] * 13, args=(eta,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                 polish=False)
    r2 = minimize(objW, res.x, args=(eta,), method='Nelder-Mead', options=dict(maxfev=20000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    U = normals(z); r = min(1.0, abs(z[12])); p = r * E3
    return eta, seed, r, rho_conc(U, p), window_dist(U, U @ p), diag(U, p)

def self_test(n=200, seed=0):
    """rho_planes on concurrent planes vs dense sampling of the sphere (max is on the sphere by homogeneity about p)."""
    rng = np.random.default_rng(seed); worst = 0.0
    Y = rng.normal(size=(200000, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
    for _ in range(n):
        U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
        p = rng.normal(size=3); p *= rng.uniform(0, 1) / np.linalg.norm(p)
        r = rho_conc(U, p); samp = np.max(np.min(np.abs((Y - p) @ U.T), axis=1))
        assert samp <= r + 1e-9, (samp, r); worst = max(worst, r - samp)
    pen = rho_conc(Q[[0, 1, 2, 3]], 0.7 * E3)
    return worst, pen

if __name__ == '__main__':
    mode = sys.argv[1]
    print('# FLOATING POINT; sin(pi/8) = %.7f; argv %s' % (S, sys.argv), flush=True)
    if mode == 'test':
        print('self-test: max (rho - sampled) = %.2e, central pencil at r = 0.7: %.7f' % self_test()); sys.exit()
    runs, maxiter = int(sys.argv[2]), int(sys.argv[3])
    if mode == 'H':
        best = {}
        with Pool(4) as pool:
            for dl, sd, v, ang in pool.imap_unordered(runH, [(dl, sd, maxiter) for dl in np.round(np.linspace(0, 1, 11), 2)
                                                           for sd in range(runs)]):
                print('delta=%.2f seed=%d rho=%.7f (rho-s=%+.2e) normal angles (deg, from q) %s' % (dl, sd, v, v - S, ang),
                      flush=True)
                best[dl] = min(best.get(dl, 9), v)
        for k in sorted(best): print('# delta=%.2f best rho=%.7f  rho - sin(pi/8) = %+.2e' % (k, best[k], best[k] - S))
        sys.exit()
    if mode == 'G':
        jobs = [(r, s, maxiter) for r in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0) for s in range(runs)]
        f, best = runG, {}
    else:
        jobs = [(e, s, maxiter) for e in (0.16, 0.25, 0.4) for s in range(runs)]
        f, best = runW, {}
    with Pool(4) as pool:
        for out in pool.imap_unordered(f, jobs):
            if mode == 'G':
                r, s, v, wd, dg = out
                print('r=%.2f seed=%d rho=%.7f (rho-s=%+.2e) window_dist=%.3f %s' % (r, s, v, v - S, wd, dg), flush=True)
                best[r] = min(best.get(r, 9), v)
            else:
                e, s, r, v, wd, dg = out
                print('eta=%.2f seed=%d r=%.3f rho=%.7f (rho-s=%+.2e) window_dist=%.3f %s' % (e, s, r, v, v - S, wd, dg),
                      flush=True)
                best[e] = min(best.get(e, 9), v)
    for k in sorted(best): print('# %s=%.2f best rho=%.7f  rho - sin(pi/8) = %+.2e' % ('r' if mode == 'G' else 'eta', k,
                                                                                    best[k], best[k] - S))
