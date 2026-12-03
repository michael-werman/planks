#!/usr/bin/env python3
"""FLOATING POINT exploration (no certificate). Planar study for Conjecture 1 (liminf n^2 lambda_2(n) >= pi).

For n points in the unit disc with eps = rho(P) and lines H (unit normal u_H, offset m_H >= 0), two lower-bound
mechanisms hold for every covering:
  Bang:   S_B = eps * max_v sum_H |<u_H, v>|  >= 1        (tight for parallel, equally spaced lines)
  (D = S_B/(K eps) = max_v mean_H |<u_H,v>| lies in [2/pi, 1]: 2/pi for uniformly spread directions, 1 for parallel
   lines. Bang gives K eps >= 1/D, so K eps < pi/2 forces D > 2/pi, i.e. non-uniform directions.)
  Circle: S_C = sum_H w_H / (2 pi)            >= 1        (the eps-strips must cover the unit circle; tight for central
          lines),  w_H = 2 [arccos(max(m_H - eps, -1)) - arccos(min(m_H + eps, 1))]  (arc length of the circle in the strip).
A proof of Conjecture 1 in the plane must combine them. This script records (K rho, n^2 rho, S_B, S_C, line offsets) for
the best configurations found in scale-optimised families and after a short local polish.

Usage: python3 study.py [n ...]      (default n = 6 8 10 12 14 16 20 24 30)
"""
import sys, math, time, json
import numpy as np
from scipy.optimize import minimize, minimize_scalar
import rho_fast as R

def ring(k, r, cx=0.0, phase=0.0):
    t = phase + 2 * np.pi * np.arange(k) / k
    return np.stack([cx + r * np.cos(t), r * np.sin(t)], 1)

FAMILIES = {
    'ring':        (lambda n, x: ring(n, x[0]), 1),
    'ring+centre': (lambda n, x: np.vstack([ring(n - 1, x[0]), [[0, 0]]]), 1),
    # ring of radius r whose centre is at distance t*r from the origin (t=0 centred, t=1 through the origin, as the
    # moment-curve construction with equally spaced angles); points must stay in the disc: r(1+t) <= 1
    'offset ring': (lambda n, x: ring(n, x[0], cx=x[1] * x[0], phase=np.pi / (2 * n)), 2),
}

def feasible(P): return np.all(np.hypot(P[:, 0], P[:, 1]) <= 1 + 1e-12)

def F(P): return R.rho(P) if feasible(P) else 10.0

def opt_scale(n, name):
    make, k = FAMILIES[name]
    if k == 1:
        rs = np.geomspace(0.02, 1.0, 30); vals = [F(make(n, [r])) for r in rs]; i = int(np.argmin(vals))
        a, b = rs[max(i - 1, 0)], rs[min(i + 1, len(rs) - 1)]
        res = minimize_scalar(lambda r: F(make(n, [r])), bounds=(a, b), method='bounded', options={'xatol': 1e-6})
        return make(n, [res.x]), [float(res.x)]
    best = (math.inf, None)
    for t in (0.0, 0.5, 1.0):
        for r in np.geomspace(0.02, 1.0 / (1 + t), 15):
            v = F(make(n, [r, t])); best = min(best, (v, [r, t]), key=lambda z: z[0])
    res = minimize(lambda x: F(make(n, x)) if x[1] >= 0 else 10.0, best[1], method='Nelder-Mead',
                   options={'xatol': 1e-7, 'fatol': 1e-10, 'maxfev': 400})
    x = res.x if res.fun <= best[0] else best[1]
    return make(n, x), [float(v) for v in x]

def polish(P, maxfev):
    z0 = P.ravel().copy()
    res = minimize(lambda z: F(z.reshape(-1, 2)), z0, method='Nelder-Mead',
                   options={'maxfev': maxfev, 'xatol': 1e-9, 'fatol': 1e-12, 'adaptive': True})
    return res.x.reshape(-1, 2)

def diagnostics(P):
    eps = R.rho(P); U, m = R.lines(P)
    s = np.where(m < 0, -1.0, 1.0); U = U * s[:, None]; m = m * s
    K = len(m); n = len(P)
    th = np.linspace(0, np.pi, 7200, endpoint=False); V = np.stack([np.cos(th), np.sin(th)], 1)
    SB = eps * np.max(np.abs(V @ U.T).sum(1))
    w = 2 * (np.arccos(np.clip(m - eps, -1, 1)) - np.arccos(np.clip(m + eps, -1, 1)))
    SC = w.sum() / (2 * np.pi)
    ang = np.round(np.mod(np.arctan2(U[:, 1], U[:, 0]), np.pi), 6)
    return dict(n=n, K=K, rho=eps, Krho=K * eps, n2rho=n * n * eps, barrier_ratio=eps / math.sin(math.pi / (2 * K)),
                S_B=SB, S_C=SC, D_dir=SB / (K * eps), max_offset=float(m.max()), mean_offset=float(m.mean()),
                frac_offset_gt_5eps=float(np.mean(m > 5 * eps)), n_directions=int(len(np.unique(ang))),
                max_point_radius=float(np.hypot(P[:, 0], P[:, 1]).max()))

def fmt(d): return (f"Krho={d['Krho']:.4f} n2rho={d['n2rho']:.4f} barrier_ratio={d['barrier_ratio']:.4f} "
                    f"S_B={d['S_B']:.4f} S_C={d['S_C']:.4f} D={d['D_dir']:.4f} max|m|={d['max_offset']:.4f} mean|m|={d['mean_offset']:.4f} "
                    f"frac|m|>5eps={d['frac_offset_gt_5eps']:.2f} dirs={d['n_directions']} maxr={d['max_point_radius']:.4f}")

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or [6, 8, 10, 12, 14, 16, 20, 24, 30]
    out = {}
    for n in ns:
        K = n * (n - 1) // 2
        print(f"n={n} K={K} barrier sin(pi/2K)={math.sin(math.pi/(2*K)):.7f} (n^2*barrier={n*n*math.sin(math.pi/(2*K)):.4f}) "
              f"Bang 1/K", flush=True)
        best = None
        for name in FAMILIES:
            t0 = time.time(); P, x = opt_scale(n, name); d = diagnostics(P)
            print(f"  {name:12s} x={np.round(x, 5).tolist()} {fmt(d)} ({time.time()-t0:.0f}s)", flush=True)
            out[f"{n}/{name}"] = dict(params=x, points=P.tolist(), **d)
            if best is None or d['rho'] < best[0]['rho']: best = (d, P, name)
        if n <= 16:
            t0 = time.time(); P = polish(best[1], maxfev=300 * n); d = diagnostics(P)
            print(f"  polish({best[2]}) {fmt(d)} ({time.time()-t0:.0f}s)", flush=True)
            out[f"{n}/polish"] = dict(start=best[2], points=P.tolist(), **d)
        json.dump(out, open('results.json', 'w'), indent=1)
