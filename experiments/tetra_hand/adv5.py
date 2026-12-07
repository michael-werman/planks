#!/usr/bin/env python3
"""FLOATING POINT. Product witness under the pairwise relaxation (P) of ../simplex_d3/NOTES.md (every two circles
H_i cap S^2 meet, i.e. every two planes meet inside B): minimise prod_value + 10 * (violation of (P)).
Usage: python3 adv5.py seeds maxiter"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from tools import *
import prodrule as PR
PR.GRID = PR.fib(1500)

def conf(z):
    th, ph, tt = z[:4], z[4:8], z[8:]
    U = np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]
    return U, np.cos(tt), tt

def viol(U, tt):
    v = 0.0
    for i in range(4):
        for j in range(i + 1, 4):
            A = math.acos(np.clip(U[i] @ U[j], -1, 1))
            v += max(0, abs(tt[i] - tt[j]) - A) + max(0, abs(tt[i] + tt[j] - math.pi) - (math.pi - A))
    return v

def f(z):
    U, m, tt = conf(z); return PR.prod_value(U, m) + 10 * viol(U, tt)

def run(a):
    seed, maxiter = a
    b = [(0, math.pi)] * 4 + [(0, 2 * math.pi)] * 4 + [(0, math.pi)] * 4
    res = differential_evolution(f, b, seed=seed, maxiter=maxiter, popsize=12, tol=1e-12, polish=False)
    r2 = minimize(f, res.x, method='Nelder-Mead', options=dict(maxfev=3000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    return seed, z

if __name__ == '__main__':
    seeds = [int(x) for x in sys.argv[1].split(',')]; maxiter = int(sys.argv[2]); t0 = time.time()
    with Pool(4) as pool:
        for seed, z in pool.imap_unordered(run, [(s_, maxiter) for s_ in seeds]):
            U, m, tt = conf(z)
            print(f'seed {seed}: prod witness - s {PR.prod_value(U, m) - S:+.4e}; violation {viol(U, tt):.2e}; '
                  f'rho_sphere - s {rho_planes(U, m, sphere_only=True) - S:+.4e}; m {np.round(m, 4)}', flush=True)
            print('   U =', np.array2string(U, precision=6, separator=',').replace('\n', ''), flush=True)
    print('time %.0f s' % (time.time() - t0))
