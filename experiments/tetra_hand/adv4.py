#!/usr/bin/env python3
"""FLOATING POINT. Adversarial search against the product witness (prodrule.py): minimise
min_i |<x0,u_i> - m_i| (x0 = argmax_{S^2} prod_i |<x,u_i> - m_i|) over tetrahedra in B^3.
mode 'free': 12 vertex coordinates (clipped to the ball); mode 'needle r': p_k = t_k e3 + r (x_k, y_k, 0).
Usage: python3 adv4.py free seeds maxiter | python3 adv4.py freemu MU seeds maxiter | python3 adv4.py needle r seeds maxiter
(freemu: penalty 10 * max(0, max|m_i| - MU), i.e. facet planes within about MU of the centre)"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import differential_evolution, minimize
from tools import *
import prodrule as PR
PR.GRID = PR.fib(1500)

def config(z, mode, r):
    if mode == 'free': return to_ball(z)
    t = z[:4]; xy = z[4:].reshape(4, 2)
    return to_ball(np.c_[r * xy[:, 0], r * xy[:, 1], t])

MU = None   # optional bound on max|m| (penalty), set from the command line: free MU seeds maxiter

def f(z, mode, r):
    P = config(z, mode, r); U, m = facets(P)
    if U is None: return 5.0
    pen = 0.0 if MU is None else 10 * max(0.0, float(np.max(np.abs(m))) - MU)
    return PR.prod_value(U, m) + pen

def run(a):
    global MU
    mode, r, seed, maxiter, MU = a
    g = lambda z: f(z, mode, r)
    res = differential_evolution(g, [(-1, 1)] * 12, seed=seed, maxiter=maxiter, popsize=12, tol=1e-12, polish=False)
    r2 = minimize(g, res.x, method='Nelder-Mead', options=dict(maxfev=3000, xatol=1e-10, fatol=1e-13))
    z = r2.x if r2.fun < res.fun else res.x
    return seed, float(min(res.fun, r2.fun)), config(z, mode, r)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'free': r = 0.0; seeds = sys.argv[2]; maxiter = int(sys.argv[3])
    elif mode == 'freemu': MU = float(sys.argv[2]); mode = 'free'; r = 0.0; seeds = sys.argv[3]; maxiter = int(sys.argv[4])
    else: r = float(sys.argv[2]); seeds = sys.argv[3]; maxiter = int(sys.argv[4])
    seeds = [int(x) for x in seeds.split(',')]; t0 = time.time()
    with Pool(4) as pool:
        for seed, val, P in pool.imap_unordered(run, [(mode, r, s_, maxiter, MU) for s_ in seeds]):
            U, m = facets(P); rho = rho_planes(U, m, sphere_only=True)
            PR.GRID = PR.fib(6000); v2 = PR.prod_value(U, m); PR.GRID = PR.fib(1500)
            print(f'{mode} r={r} seed {seed}: prod witness - s = {val - S:+.4e} (fine grid {v2 - S:+.4e}); rho - s = {rho - S:+.4e}; '
                  f'|p| {np.round(np.linalg.norm(P, axis=1), 3)}; m {np.round(m, 4)}', flush=True)
            print('   P =', np.array2string(P, precision=8, separator=',').replace('\n', ''), flush=True)
    print('time %.0f s' % (time.time() - t0))
