#!/usr/bin/env python3
"""FLOATING POINT. d = 2, n = 4, 5: local search for small rho; for the local optima found, record the Bang
efficiency rho*R(Z) and lambda_1(M)/K, to see whether good configurations are 'Bang-tight' (rho*R = 1) and isotropic.
Points are kept in the disc by radial clipping. Local search only: says nothing about global optimality.
Usage: python3 small_n_bang.py n starts seed
"""
import math, sys
import numpy as np
from scipy.optimize import minimize
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'd2_small_n'))
from rho2 import rho as rho_fast  # vectorised planar rho (experiments/d2_small_n/rho2.py, read-only import)
from common import hyperplanes, rho_planes, zono_R, M_spectrum


def clip(P):
    r = np.linalg.norm(P, axis=1)
    return P / np.maximum(1, r)[:, None]


def f(x, n):
    P = clip(x.reshape(n, 2))
    r = rho_fast(P)
    return 10.0 if not math.isfinite(r) else r


def main():
    n, starts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    K = math.comb(n, 2)
    res = []
    for t in range(starts):
        scale = rng.choice([0.05, 0.3, 1.0])
        x0 = (clip(rng.uniform(-1, 1, (n, 2))) * scale).ravel()
        r = minimize(f, x0, args=(n,), method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-11, 'maxiter': 8000})
        r = minimize(f, r.x, args=(n,), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-13, 'maxiter': 8000})
        P = clip(r.x.reshape(n, 2))
        U, m, _ = hyperplanes(P)
        rho = rho_planes(U, m); R = zono_R(U); lam = M_spectrum(U)
        res.append((K * rho, rho * R, lam[0] / K, R / K, np.linalg.norm(P, axis=1).max()))
    res = np.array(sorted(res))
    print('# FLOATING POINT, d=2 n=%d K=%d, %d local searches (seed %d); best 15 local optima:' % (n, K, starts, seed))
    print('#   K*rho    rho*R   lam1/K   R/K   max|p|')
    for row in res[:15]:
        print('  %.5f  %.5f  %.4f  %.4f  %.4f' % tuple(row))
    good = res[res[:, 0] < res[0, 0] * 1.05]
    print('# among optima within 5%% of the best: rho*R in [%.4f, %.4f], lam1/K in [%.4f, %.4f]'
          % (good[:, 1].min(), good[:, 1].max(), good[:, 2].min(), good[:, 2].max()))
    print('# correlation over all optima: corr(K*rho, rho*R) = %.3f' % np.corrcoef(res[:, 0], res[:, 1])[0, 1])


if __name__ == '__main__':
    main()
