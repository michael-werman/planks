#!/usr/bin/env python3
"""FLOATING POINT exploration: local minimisation of rho(P) over n-point sets in the closed unit disc, n = 5..8, to see
whether n^2 lambda_2(n) can fall below the near-central barrier pi (Paper I, Corollary barrier). rho is computed by
../parallel_families/rho_families.rho (exact per-cell LPs over inscribed/circumscribed 2048-gons; we use the inscribed
value). Nelder-Mead on 2n coordinates (points mapped into the disc by x -> x/max(1,|x|)), several starts per n.
Usage: python3 optimize_small.py n starts seed maxtime_s"""
import sys, math, time, random
import numpy as np
sys.path.insert(0, '../parallel_families')
from rho_families import rho
from scipy.optimize import minimize

def to_pts(z):
    P = z.reshape(-1, 2).copy()
    r = np.hypot(P[:, 0], P[:, 1]); s = np.maximum(1.0, r)
    return P / s[:, None]

def f(z):
    P = to_pts(z)
    try:
        return rho(P)[0]
    except Exception:
        return 10.0

def start(n, kind, rng):
    if kind == 'uniform':
        P = []
        while len(P) < n:
            x = rng.uniform(-1, 1, 2)
            if x @ x <= 1: P.append(x)
        return np.array(P)
    if kind == 'circle':
        t = np.sort(rng.uniform(0, 2 * np.pi, n)); return np.stack([np.cos(t), np.sin(t)], 1)
    if kind == 'cluster':
        return 0.05 * rng.normal(size=(n, 2))
    if kind == 'ngon_centre':
        t = 2 * np.pi * np.arange(n - 1) / (n - 1) + rng.uniform(0, 1)
        return np.vstack([np.stack([np.cos(t), np.sin(t)], 1) * rng.uniform(0.3, 1), [[0, 0]]]) + 0.02 * rng.normal(size=(n, 2))

if __name__ == '__main__':
    n, starts, seed, maxtime = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(seed); t0 = time.time(); best = (9, None)
    kinds = ['uniform', 'circle', 'cluster', 'ngon_centre']
    for s in range(starts):
        if time.time() - t0 > maxtime: break
        kind = kinds[s % 4]
        z0 = start(n, kind, rng).ravel()
        res = minimize(f, z0, method='Nelder-Mead', options=dict(maxfev=2500, xatol=1e-7, fatol=1e-9, adaptive=True))
        v = res.fun
        if v < best[0]: best = (v, to_pts(res.x))
        print('n=%d start %2d (%-11s) rho=%.6f n^2 rho=%.4f   best n^2 rho=%.4f  (%.0fs)' % (n, s, kind, v, n * n * v, n * n * best[0], time.time() - t0), flush=True)
    print('BEST n=%d rho=%.7f n^2 rho=%.4f (pi=3.1416)\npoints=%s' % (n, best[0], n * n * best[0], np.array2string(best[1], precision=5)))
