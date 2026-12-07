#!/usr/bin/env python3
"""FLOATING POINT. Adversarial search (differential evolution + Nelder-Mead) for tetrahedra minimising a witness rule.
rule in {rho, cedge, csvd, bangcedge}. Prints the best configurations found.
Usage: python3 adv1.py rule seeds maxiter"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from tools import *

def cedge(P, U, m):
    return max(circle_value(U, m, P[j] - P[i]) for i in range(4) for j in range(i + 1, 4))

def value(z, rule):
    P = to_ball(z); U, m = facets(P)
    if U is None: return 5.0
    if rule == 'rho': return rho_planes(U, m, sphere_only=True)
    if rule == 'cedge': return cedge(P, U, m)
    if rule == 'csvd': return circle_value(U, m, np.linalg.svd(U)[2][-1])
    if rule == 'bangcedge': return max(1 / bang_beta(U), cedge(P, U, m))
    raise ValueError(rule)

def run(args):
    rule, seed, maxiter = args
    f = lambda z: value(z, rule)
    res = differential_evolution(f, [(-1, 1)] * 12, seed=seed, maxiter=maxiter, popsize=15, tol=1e-12, polish=False)
    r2 = minimize(f, res.x, method='Nelder-Mead', options=dict(maxfev=8000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    P = to_ball(z); U, m = facets(P)
    return seed, float(min(r2.fun, res.fun)), rho_planes(U, m, sphere_only=True), P

if __name__ == '__main__':
    rule = sys.argv[1]; seeds = [int(x) for x in sys.argv[2].split(',')]; maxiter = int(sys.argv[3]); t0 = time.time()
    with Pool(4) as pool:
        for seed, val, rho, P in pool.imap_unordered(run, [(rule, s_, maxiter) for s_ in seeds]):
            U, m = facets(P)
            print(f'seed {seed}: {rule} = {val:.7f} (minus s: {val - S:+.2e}); rho = {rho:.7f}; 1/beta = {1/bang_beta(U):.4f}; '
                  f'|p| = {np.round(np.linalg.norm(P, axis=1), 3)}; m = {np.round(m, 3)}')
            print('   P =', np.array2string(P, precision=5, separator=',').replace('\n', ''))
    print('time %.0f s' % (time.time() - t0))
