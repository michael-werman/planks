#!/usr/bin/env python3
"""FLOATING POINT. Targeted search near the degenerate strata, where rho -> s: needles p_k = t_k e3 + r (x_k, y_k, 0)
(vertices clipped to the ball), r fixed per run; also off-centre needles p_k = c + t_k e3 + r(...), c = (cx,0,0).
Minimises max of a set of witness rules; prints the value, rho, and each rule.
Usage: python3 adv3.py rule1+rule2 r cx seeds maxiter"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from tools import *
from rules import RULES

def config(z, r, cx):
    t = z[:4]; xy = z[4:].reshape(4, 2)
    P = np.c_[cx + r * xy[:, 0], r * xy[:, 1], t]
    return to_ball(P)

def value(z, names, r, cx):
    P = config(z, r, cx); U, m = facets(P)
    if U is None: return 5.0
    return max(RULES[n](P, U, m) for n in names)

def run(args):
    names, r, cx, seed, maxiter = args
    f = lambda z: value(z, names, r, cx)
    res = differential_evolution(f, [(-1, 1)] * 12, seed=seed, maxiter=maxiter, popsize=15, tol=1e-12, polish=False)
    r2 = minimize(f, res.x, method='Nelder-Mead', options=dict(maxfev=6000, xatol=1e-11, fatol=1e-14))
    z = r2.x if r2.fun < res.fun else res.x
    return seed, float(min(res.fun, r2.fun)), config(z, r, cx)

if __name__ == '__main__':
    names = sys.argv[1].split('+'); r = float(sys.argv[2]); cx = float(sys.argv[3])
    seeds = [int(x) for x in sys.argv[4].split(',')]; maxiter = int(sys.argv[5]); t0 = time.time()
    with Pool(4) as pool:
        for seed, val, P in pool.imap_unordered(run, [(names, r, cx, s_, maxiter) for s_ in seeds]):
            U, m = facets(P); rho = rho_planes(U, m, sphere_only=True)
            parts = ' '.join(f'{k}={RULES[k](P, U, m) - S:+.2e}' for k in RULES)
            print(f'r={r} cx={cx} seed {seed}: value-s {val - S:+.3e}; rho-s {rho - S:+.3e}; [rule-s] {parts}', flush=True)
            print('   P =', np.array2string(P, precision=7, separator=',').replace('\n', ''), flush=True)
    print('time %.0f s' % (time.time() - t0))
