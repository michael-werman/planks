#!/usr/bin/env python3
"""FLOATING POINT adversarial sanity check of Corollary 3C (proof.md): in each box {|c_k - q_k| <= alpha1,
|m_k| <= M1}, minimise the great-circle (V2) slack over all windows whose extreme caps meet (neighbourhood.v2_slacks);
Proposition 3B says it is >= 0 there. Also reports max over the sphere of min distance minus s at the minimiser.
Usage: python3 -I -B box_adversarial.py seeds maxiter
"""
import os, sys, math, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402
import neighbourhood as NB  # noqa: E402
from scipy.optimize import differential_evolution, minimize  # noqa: E402

BOXES = [(0.06, 0.10), (0.044, 0.15), (0.029, 0.20), (0.012, 0.25)]
K = NB.K; s = NB.s


def cfg(z, a1, M1):
    z = np.array(z, float); z[-1] = 0.0
    r = a1 + M1
    NB.FIXLAM = a1 / r
    return NB.config(z, r)


def obj(z, a1, M1):
    U, m, _, _ = cfg(z, a1, M1)
    C, T = P.caps(U, m, *NB.NAT)
    v = NB.v2_slacks(C, T)
    return min(v) if v else 1.0


def run(args):
    a1, M1, seed, maxiter = args; t0 = time.time()
    bounds = [(-1.2, 1.2)] * (3 * K) + [(-1.0, 1.0)] * K + [(0, 0)]
    res = differential_evolution(obj, bounds, args=(a1, M1), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                 polish=False)
    r2 = minimize(obj, res.x, args=(a1, M1), method='Nelder-Mead', options=dict(maxfev=6000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    U, m, _, _ = cfg(z, a1, M1)
    return a1, M1, seed, float(min(r2.fun, res.fun)), P.rho_planes(U, m, sphere_only=True) - s, time.time() - t0


if __name__ == '__main__':
    seeds, maxiter = int(sys.argv[1]), int(sys.argv[2])
    print('# FLOATING POINT. python3 -I -B box_adversarial.py %d %d' % (seeds, maxiter), flush=True)
    with Pool(4) as pool:
        for a1, M1, sd, v, F, dt in pool.imap_unordered(run, [(a, M, sd, maxiter) for a, M in BOXES for sd in range(seeds)]):
            print('box alpha<=%.3f M<=%.2f seed %d: min V2 slack = %+.5f (>= 0 by Prop. 3B); F - s there = %+.5f (%.0fs)'
                  % (a1, M1, sd, v, F, dt), flush=True)
