#!/usr/bin/env python3
"""FLOATING POINT exploration. Bang's bound for a tetrahedron: rho >= 1/N, N = max_xi |sum xi_i u_i| (unit facet
normals). For beta in a grid, minimise rho over simplices with 1/N <= beta (penalty), to see how large rho must be when
Bang's bound is weak. Usage: python3 bang_tradeoff.py runs maxiter"""
import sys, math, itertools, numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho, facets
XI = np.array([(1.0,) + s for s in itertools.product([1.0, -1.0], repeat=3)])
def pts(z):
    P = z.reshape(4, 3); return P / np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
def bangN(U): return float(np.max(np.linalg.norm(XI @ U, axis=1)))
def obj(z, beta):
    P = pts(z); U, m = facets(P)
    if U is None: return 10.0
    r = rho(P); return (r if math.isfinite(r) else 10.0) + 10 * max(0.0, 1 / bangN(U) - beta)
def run(a):
    beta, seed, maxiter = a
    res = differential_evolution(obj, [(-1, 1)] * 12, args=(beta,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                 polish=False)
    r2 = minimize(obj, res.x, args=(beta,), method='Nelder-Mead', options=dict(maxfev=10000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x; P = pts(z); U, m = facets(P)
    return beta, seed, rho(P), 1 / bangN(U), np.round(np.abs(m), 3).tolist()
if __name__ == '__main__':
    runs, maxiter = int(sys.argv[1]), int(sys.argv[2])
    print('# FLOATING POINT; min rho subject to Bang bound 1/N <= beta', flush=True)
    best = {}
    with Pool(4) as p:
        for beta, s, r, b, am in p.imap_unordered(run, [(b, s, maxiter) for b in (0.26, 0.28, 0.30, 0.32, 0.34, 0.36, 0.38)
                                                         for s in range(runs)]):
            print('beta=%.2f seed=%d rho=%.5f bang=%.5f |m|=%s' % (beta, s, r, b, am), flush=True)
            if b <= beta + 1e-6: best[beta] = min(best.get(beta, 9), r)
    for k in sorted(best): print('# beta=%.2f: min rho found %.5f' % (k, best[k]))
