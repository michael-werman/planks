#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof). d = 3 stability profile of the simplex conjecture rho >= sin(pi/8).
Modes (each: differential evolution + Nelder-Mead, penalty for the constraint, several seeds):
  S        min over simplices of rho_sphere = max over the unit SPHERE of min_i |<x,u_i> - m_i|
  O delta  min rho subject to max_i |m_i| >= delta            (some facet plane at distance >= delta from 0)
  L eta    min rho subject to Lrms >= eta, Lrms = sqrt(mean_k dist(p_k, best line through 0)^2)
Usage: python3 stability.py runs maxiter
"""
import sys, math, json, numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho, facets
CONJ = math.sin(math.pi / 8)
def pts(z):
    Y = np.asarray(z).reshape(4, 3); return Y / np.maximum(1.0, np.linalg.norm(Y, axis=1))[:, None]
def lrms(P):
    s = np.linalg.svd(P, compute_uv=False)
    return math.sqrt(max(0.0, (np.sum(P * P) - s[0] ** 2) / 4))
def obj(z, mode, par):
    P = pts(z)
    r = rho(P, sphere_only=(mode == 'S'))
    if not math.isfinite(r): return 10.0
    if mode == 'O':
        U, m = facets(P); r += 10 * max(0.0, par - np.max(np.abs(m)))
    elif mode == 'L':
        r += 10 * max(0.0, par - lrms(P))
    return r
def run(a):
    mode, par, seed, maxiter = a
    res = differential_evolution(obj, [(-1, 1)] * 12, args=(mode, par), seed=seed, maxiter=maxiter, popsize=15,
                                 tol=1e-12, polish=False, init='sobol' if seed % 2 else 'latinhypercube')
    z, f = res.x, res.fun
    r2 = minimize(obj, z, args=(mode, par), method='Nelder-Mead',
                  options=dict(maxfev=20000, xatol=1e-10, fatol=1e-13, adaptive=True))
    if r2.fun < f: z, f = r2.x, r2.fun
    P = pts(z); U, m = facets(P)
    return dict(mode=mode, par=par, seed=seed, obj=f, rho=rho(P), rho_sphere=rho(P, sphere_only=True),
                maxm=float(np.max(np.abs(m))), lrms=lrms(P), points=np.round(P, 6).tolist())
if __name__ == '__main__':
    runs, maxiter = int(sys.argv[1]), int(sys.argv[2])
    jobs = [('S', 0.0, s, maxiter) for s in range(runs)]
    jobs += [('O', dl, s, maxiter) for dl in (0.05, 0.1, 0.2, 0.3, 0.5) for s in range(runs)]
    jobs += [('L', et, s, maxiter) for et in (0.02, 0.05, 0.1, 0.2) for s in range(runs)]
    print('# FLOATING POINT; conjecture sin(pi/8) = %.7f; python3 stability.py %s' % (CONJ, ' '.join(sys.argv[1:])), flush=True)
    out = []
    with Pool(4) as p:
        for r in p.imap_unordered(run, jobs):
            out.append(r)
            print('%s par=%.3f seed=%d obj=%.6f rho=%.6f (ratio %.4f) rho_sphere=%.6f max|m|=%.4f Lrms=%.4f' %
                  (r['mode'], r['par'], r['seed'], r['obj'], r['rho'], r['rho'] / CONJ, r['rho_sphere'], r['maxm'],
                   r['lrms']), flush=True)
    json.dump(out, open('results_stability.json', 'w'), indent=1)
    print('# summary (best objective per mode/parameter; for O and L only runs meeting the constraint to 1e-9 count)')
    keys = sorted({(r['mode'], r['par']) for r in out})
    for k in keys:
        rs = [r for r in out if (r['mode'], r['par']) == k]
        if k[0] == 'O': rs = [r for r in rs if r['maxm'] >= k[1] - 1e-9]
        if k[0] == 'L': rs = [r for r in rs if r['lrms'] >= k[1] - 1e-9]
        if not rs: print('#', k, 'no feasible run'); continue
        b = min(rs, key=lambda r: r['rho_sphere'] if k[0] == 'S' else r['rho'])
        v = b['rho_sphere'] if k[0] == 'S' else b['rho']
        print('# %s %.3f: best %.6f ratio %.4f (excess %.4f) max|m|=%.4f Lrms=%.4f' % (k[0], k[1], v, v / CONJ, v - CONJ, b['maxm'], b['lrms']))
