#!/usr/bin/env python3
"""FLOATING POINT. Adversarial search for tetrahedra minimising max of a set of witness rules (rules.py).
Usage: python3 adv2.py rule1+rule2+... seeds maxiter [popsize]"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from tools import *
from rules import RULES

def value(z, names):
    P = to_ball(z); U, m = facets(P)
    if U is None: return 5.0
    return max(RULES[n](P, U, m) for n in names)

def run(args):
    names, seed, maxiter, pop = args
    f = lambda z: value(z, names)
    res = differential_evolution(f, [(-1, 1)] * 12, seed=seed, maxiter=maxiter, popsize=pop, tol=1e-12, polish=False)
    r2 = minimize(f, res.x, method='Nelder-Mead', options=dict(maxfev=8000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    return seed, float(min(r2.fun, res.fun)), to_ball(z)

if __name__ == '__main__':
    names = sys.argv[1].split('+'); seeds = [int(x) for x in sys.argv[2].split(',')]; maxiter = int(sys.argv[3])
    pop = int(sys.argv[4]) if len(sys.argv) > 4 else 15
    t0 = time.time()
    with Pool(4) as pool:
        for seed, val, P in pool.imap_unordered(run, [(names, s_, maxiter, pop) for s_ in seeds]):
            U, m = facets(P)
            rho = rho_planes(U, m, sphere_only=True)
            parts = ' '.join(f'{k}={RULES[k](P, U, m):.4f}' for k in RULES)
            print(f'seed {seed}: value {val:.7f} (minus s {val - S:+.2e}); rho {rho:.5f}; {parts}; |p| {np.round(np.linalg.norm(P, axis=1), 3)}; m {np.round(m, 3)}')
            print('   P =', np.array2string(P, precision=6, separator=',').replace('\n', ''), flush=True)
    print('time %.0f s' % (time.time() - t0))
