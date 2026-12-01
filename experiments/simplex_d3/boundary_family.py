#!/usr/bin/env python3
"""FLOATING POINT. d = 3: minimise rho over simplices with all vertices in B^3 within distance delta of the boundary
point e = (0,0,1) (the d = 3 analogue of the planar boundary-cluster equality case), for decreasing delta.
Usage: python3 boundary_family.py runs maxiter"""
import sys, math, numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho
E = np.array([0.0, 0.0, 1.0])
def pts(z, delta):
    Z = z.reshape(4, 3); Z = Z / np.maximum(1, np.linalg.norm(Z, axis=1))[:, None]
    P = E + delta * Z
    return P / np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
def obj(z, delta):
    r = rho(pts(z, delta)); return r if math.isfinite(r) else 10.0
def run(a):
    delta, seed, maxiter = a
    res = differential_evolution(obj, [(-1, 1)] * 12, args=(delta,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                 polish=False)
    r2 = minimize(obj, res.x, args=(delta,), method='Nelder-Mead', options=dict(maxfev=20000, xatol=1e-10, fatol=1e-13))
    return delta, seed, min(res.fun, r2.fun)
if __name__ == '__main__':
    runs, maxiter = int(sys.argv[1]), int(sys.argv[2])
    print('# FLOATING POINT; conjecture sin(pi/8) = %.6f' % math.sin(math.pi / 8), flush=True)
    jobs = [(dl, s, maxiter) for dl in (0.5, 0.2, 0.05, 0.01, 0.002) for s in range(runs)]
    best = {}
    with Pool(4) as p:
        for dl, s, v in p.imap_unordered(run, jobs):
            best[dl] = min(best.get(dl, 9), v); print('delta=%g seed=%d rho=%.6f' % (dl, s, v), flush=True)
    for dl in sorted(best, reverse=True): print('# delta=%g best rho=%.6f ratio=%.4f' % (dl, best[dl], best[dl] / math.sin(math.pi / 8)))
