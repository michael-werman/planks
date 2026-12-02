#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof): small-n planar configurations, Paper I, Conjecture 1 evidence.
For given n, minimise rho(P) (rho2.rho, exact candidate enumeration up to rounding) over n-point P in the unit disc:
 (1) structured families, each optimised over its few parameters by Nelder-Mead from a grid:
     ring(k=n): regular n-gon of radius R; ring+centre(k=n-1); two rings k1+k2(+centre), radii R1,R2, twist phi;
 (2) Nelder-Mead on all 2n coordinates (points mapped into the disc by x -> x/max(1,|x|)) from the best structured
     configurations (perturbed) and from random starts (uniform in disc, on circle, small clusters), until the time
     budget is spent.
Reports rho, C(n,2) rho, n^2 rho, and the reference values: Construction Theorem sin(pi/(2 p_2(n))) (p_2 from OEIS
A004131 / Haanpaa n'_ss), near-central barrier sin(pi/(2 C(n,2))), Bang 1/C(n,2).
Usage: python3 search.py n budget_seconds seed  -> prints log; writes result_n<n>.json"""
import sys, json, math, time
import numpy as np
from scipy.optimize import minimize
from rho2 import rho

P2 = {3: 3, 4: 6, 5: 9, 6: 13, 7: 17, 8: 24, 9: 30, 10: 36, 11: 42, 12: 56}

def to_pts(z):
    P = np.asarray(z, float).reshape(-1, 2)
    r = np.hypot(P[:, 0], P[:, 1]); return P / np.maximum(1.0, r)[:, None]

def ring(k, R, phi=0.0):
    t = phi + 2 * np.pi * np.arange(k) / k
    return np.stack([R * np.cos(t), R * np.sin(t)], 1)

def fam(n, kind, x):
    if kind == 'ring': return ring(n, x[0])
    if kind == 'ring+c': return np.vstack([ring(n - 1, x[0]), [[0, 0]]])
    if kind.startswith('two'):
        k1 = int(kind.split(':')[1].replace('+c', '')); c = kind.endswith('+c'); k2 = n - k1 - (1 if c else 0)
        Q = np.vstack([ring(k1, x[0]), ring(k2, x[1], x[2])])
        return np.vstack([Q, [[0, 0]]]) if c else Q
    raise ValueError(kind)

def F(P):
    try: return rho(P)
    except Exception: return 10.0

def opt_family(n, kind, rng):
    dim = 1 if kind in ('ring', 'ring+c') else 3
    best = (10.0, None)
    grid = np.linspace(0.05, 1.0, 12)
    starts = [[g] for g in grid[::2]] if dim == 1 else [[a, b, rng.uniform(0, np.pi)] for a in (0.3, 0.7) for b in (0.15, 0.6)]
    for x0 in starts:
        f = lambda x: F(fam(n, kind, np.clip(x, [1e-3] * min(dim, 2) + [-10] * (dim - 2), [1] * min(dim, 2) + [10] * (dim - 2))))
        r = minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxfev=200))
        if r.fun < best[0]: best = (r.fun, fam(n, kind, np.clip(r.x, [1e-3] * min(dim, 2) + [-10] * (dim - 2), [1] * min(dim, 2) + [10] * (dim - 2))))
    return best

def polish(z0, maxfev):
    r = minimize(lambda z: F(to_pts(z)), np.ravel(z0), method='Nelder-Mead',
                 options=dict(maxfev=maxfev, xatol=1e-10, fatol=1e-13, adaptive=True))
    return r.fun, to_pts(r.x)

def rand_start(n, kind, rng):
    if kind == 'uniform':
        P = rng.uniform(-1, 1, (4 * n, 2)); P = P[np.hypot(P[:, 0], P[:, 1]) <= 1][:n]; return P
    if kind == 'circle':
        t = np.sort(rng.uniform(0, 2 * np.pi, n)); return np.stack([np.cos(t), np.sin(t)], 1) * rng.uniform(0.3, 1)
    return rng.normal(size=(n, 2)) * rng.uniform(0.02, 0.3)

if __name__ == '__main__':
    n, budget, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed); t0 = time.time(); K = n * (n - 1) // 2
    ref = dict(construction=math.sin(math.pi / (2 * P2[n])) if n in P2 else None,
               barrier=math.sin(math.pi / (2 * K)), bang=1 / K)
    def line(tag, v):
        print('n=%2d %-22s rho=%.7f  K*rho=%.4f  n^2*rho=%.4f  (%.0fs)' % (n, tag, v, K * v, n * n * v, time.time() - t0), flush=True)
    print('n=%d K=%d references: construction sin(pi/2p2)=%s  barrier sin(pi/2K)=%.7f  Bang 1/K=%.7f  [K*: %s, %.4f, 1]'
          % (n, K, ref['construction'], ref['barrier'], ref['bang'],
             None if ref['construction'] is None else round(K * ref['construction'], 4), K * ref['barrier']), flush=True)
    h = n // 2
    kinds = ['ring', 'ring+c', 'two:%d' % h, 'two:%d+c' % ((n - 1) // 2)]
    kinds += [k for k in ['two:%d' % k1 for k1 in range(2, n - 1)] + ['two:%d+c' % k1 for k1 in range(2, n - 2)] if k not in kinds]
    results = []
    for kind in kinds:
        if time.time() - t0 > 0.4 * budget: print('  (remaining families skipped: time)', flush=True); break
        v, P = opt_family(n, kind, rng); line('family ' + kind, v); results.append((v, kind, P))
    results.sort(key=lambda t: t[0])
    best = (results[0][0], results[0][1], results[0][2])
    for v, kind, P in results[:4]:
        if time.time() - t0 > budget: break
        for rep in range(2):
            w, Q = polish(P + 0.003 * rng.normal(size=P.shape), 3000 if n <= 8 else 1200); line('polish ' + kind, w)
            if w < best[0]: best = (w, 'polish ' + kind, Q)
    s = 0
    while time.time() - t0 < budget:
        kind = ['uniform', 'circle', 'cluster'][s % 3]; s += 1
        w, Q = polish(rand_start(n, kind, rng), 4000 if n <= 8 else 1500); line('random ' + kind, w)
        if w < best[0]: best = (w, 'random ' + kind, Q)
    v, tag, P = best
    print('BEST n=%d rho=%.7f K*rho=%.4f n^2*rho=%.4f via %s; vs construction %s, barrier %.7f\npoints=%s'
          % (n, v, K * v, n * n * v, tag, ref['construction'], ref['barrier'], np.array2string(P, precision=5)), flush=True)
    json.dump(dict(n=n, rho=v, how=tag, points=P.tolist(), refs=ref, budget=budget, seed=seed,
                   families=[(float(a), b) for a, b, _ in results]), open('result_n%d.json' % n, 'w'), indent=1)
