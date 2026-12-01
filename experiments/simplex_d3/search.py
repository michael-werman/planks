#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof). Global search for lambda_d(d+1) = min over simplices with vertices in B^d
of rho (rho_fast.rho, exact KKT enumeration up to rounding). Conjecture: sin(pi/(2(d+1))).
Each run: scipy differential_evolution (12 parameters for d = 3; vertex p = y if |y| <= 1, else y/|y|), then
Nelder-Mead polishing with restarts. Every final configuration is printed with invariants, so that all near-extremal
types can be catalogued.
Usage: python3 search.py d runs first_seed workers maxiter
"""
import sys, math, time, json
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from rho_fast import rho, facets

def to_pts(z, d):
    Y = np.asarray(z).reshape(d + 1, d)
    nr = np.linalg.norm(Y, axis=1)
    return Y / np.maximum(1.0, nr)[:, None]

def obj(z, d):
    r = rho(to_pts(z, d))
    return r if math.isfinite(r) else 10.0

def invariants(P):
    d = P.shape[1]
    U, m = facets(P)
    r, x = rho(P, return_x=True)
    E = [np.linalg.norm(P[i] - P[j]) for i in range(d + 1) for j in range(i + 1, d + 1)]
    c = P.mean(axis=0)
    return dict(rho=r, vert_norms=sorted(np.round(np.linalg.norm(P, axis=1), 4).tolist()),
                facet_offsets=sorted(np.round(np.abs(m), 4).tolist()),
                diam=round(max(E), 5), min_edge=round(min(E), 5), centroid_norm=round(float(np.linalg.norm(c)), 4),
                argmax_norm=round(float(np.linalg.norm(x)), 4), points=np.round(P, 6).tolist())

def run(args):
    d, seed, maxiter = args
    t0 = time.time()
    res = differential_evolution(obj, [(-1.0, 1.0)] * (d * (d + 1)), args=(d,), seed=seed, maxiter=maxiter,
                                 popsize=15, tol=1e-12, mutation=(0.5, 1.0), recombination=0.9, polish=False,
                                 init='sobol' if seed % 2 else 'latinhypercube')
    z, f = res.x, res.fun
    for _ in range(4):
        r2 = minimize(obj, z, args=(d,), method='Nelder-Mead',
                      options=dict(maxfev=20000, xatol=1e-10, fatol=1e-13, adaptive=True))
        if r2.fun < f - 1e-13: z, f = r2.x, r2.fun
        else: break
    inv = invariants(to_pts(z, d))
    inv.update(seed=seed, secs=round(time.time() - t0, 1), nfev=int(res.nfev))
    return inv

if __name__ == '__main__':
    d, runs, first, workers, maxiter = (int(a) for a in sys.argv[1:6])
    conj = math.sin(math.pi / (2 * (d + 1)))
    print('# FLOATING POINT. d=%d, conjecture sin(pi/(2(d+1))) = %.7f, Bang 1/(d+1) = %.4f' % (d, conj, 1 / (d + 1)), flush=True)
    print('# python3 search.py ' + ' '.join(sys.argv[1:]), flush=True)
    t0 = time.time(); results = []
    with Pool(workers) as pool:
        for inv in pool.imap_unordered(run, [(d, s, maxiter) for s in range(first, first + runs)]):
            results.append(inv)
            print('seed %4d rho=%.7f ratio=%.5f |v|=%s |m|=%s diam=%.4f minedge=%.4f |c|=%.3f |x*|=%.3f (%.0fs)' %
                  (inv['seed'], inv['rho'], inv['rho'] / conj, inv['vert_norms'], inv['facet_offsets'], inv['diam'],
                   inv['min_edge'], inv['centroid_norm'], inv['argmax_norm'], inv['secs']), flush=True)
    results.sort(key=lambda r: r['rho'])
    with open('results_d%d_seeds%d-%d.json' % (d, first, first + runs - 1), 'w') as fh:
        json.dump(results, fh, indent=1)
    print('# best %.7f (ratio %.5f); %d runs; wall %.0fs' % (results[0]['rho'], results[0]['rho'] / conj, runs, time.time() - t0))
