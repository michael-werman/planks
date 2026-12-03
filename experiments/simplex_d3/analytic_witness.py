#!/usr/bin/env python3
"""FLOATING POINT exploration: which simple witness families give a good lower bound for rho (d = 3)?
Family SIGMA: x restricted to the three central sections Sigma_k = span(direction of e, direction of f) for the
three pairs (e, f) of opposite edges. In Sigma_k the facet traces are two pairs of parallel lines (every facet contains
e or f). Value: max_k max_{x in Sigma_k cap B} min_i dist(x, H_i) (dense sampling of the disc: a LOWER estimate).
Usage: python3 analytic_witness.py runs maxiter"""
import sys, math, numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho, facets
S = math.sin(math.pi / 8)
rng0 = np.random.default_rng(0)
_r = np.sqrt(rng0.uniform(0, 1, 6000)); _a = rng0.uniform(0, 2 * math.pi, 6000)
DISC = np.c_[_r * np.cos(_a), _r * np.sin(_a)]
_t = np.linspace(0, 2 * math.pi, 720, endpoint=False)
DISC = np.vstack([DISC, np.c_[np.cos(_t), np.sin(_t)]])
PAIRS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]

def pts(z):
    P = z.reshape(4, 3); return P / np.maximum(1, np.linalg.norm(P, axis=1))[:, None]

def sigma_value(P, U, m, pair):
    (i, j), (k, l) = pair
    a = P[j] - P[i]; b = P[l] - P[k]
    Q, _ = np.linalg.qr(np.c_[a, b])
    if abs(np.linalg.det(np.c_[a, b, np.cross(a, b)])) < 1e-14: return 0.0
    X = DISC @ Q.T
    return float(np.max(np.min(np.abs(X @ U.T - m), axis=1)))

def sigma_best(P):
    U, m = facets(P)
    if U is None: return 10.0
    return max(sigma_value(P, U, m, pr) for pr in PAIRS)

def obj(z): return sigma_best(pts(z))

def run(a):
    seed, maxiter = a
    res = differential_evolution(obj, [(-1, 1)] * 12, seed=seed, maxiter=maxiter, popsize=15, tol=1e-12, polish=False)
    r2 = minimize(obj, res.x, method='Nelder-Mead', options=dict(maxfev=6000, xatol=1e-9, fatol=1e-12))
    z = r2.x if r2.fun < res.fun else res.x; P = pts(z)
    return seed, obj(z), rho(P), np.round(P, 3).tolist()

if __name__ == '__main__':
    runs, maxiter = int(sys.argv[1]), int(sys.argv[2])
    print('# FLOATING POINT; family SIGMA; sin(pi/8) = %.6f' % S, flush=True)
    best = 9
    with Pool(4) as p:
        for seed, v, r, P in p.imap_unordered(run, [(s, maxiter) for s in range(runs)]):
            best = min(best, v)
            print('seed=%d sigma-family value=%.5f  (rho=%.5f)  P=%s' % (seed, v, r, P), flush=True)
    print('# best (min over simplices) of the SIGMA-family value: %.5f' % best)
