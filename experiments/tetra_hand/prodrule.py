#!/usr/bin/env python3
"""FLOATING POINT. The 'product' witness: x0 = argmax over S^2 of prod_i |<x,u_i> - m_i| (Bernstein-type potential;
for central planes, m = 0, the maximiser has |<x0,u_i>| >= sin(pi/8) by a Bernstein-Szego argument, see NOTES.md).
prod_value(U, m) = min_i |<x0,u_i> - m_i| at the (numerically) global maximiser x0 of the product.
Usage: python3 prodrule.py test N | adv seeds maxiter"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from tools import *

def fib(n):
    i = np.arange(n) + 0.5; z = 1 - 2 * i / n; r = np.sqrt(1 - z * z); t = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[r * np.cos(t), r * np.sin(t), z]
GRID = fib(3000)

def logprod(x, U, m):
    return np.sum(np.log(np.abs(x @ U.T - m) + 1e-300), axis=-1)

def prod_argmax(U, m, k=3):
    lp = logprod(GRID, U, m); top = np.argsort(lp)[-k:]
    best, bx = -np.inf, None
    for j in top:
        x0 = GRID[j]; th0 = [math.acos(np.clip(x0[2], -1, 1)), math.atan2(x0[1], x0[0])]
        f = lambda th: -logprod(np.array([math.sin(th[0]) * math.cos(th[1]), math.sin(th[0]) * math.sin(th[1]), math.cos(th[0])]), U, m)
        r = minimize(f, th0, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxfev=200))
        th = r.x; x = np.array([math.sin(th[0]) * math.cos(th[1]), math.sin(th[0]) * math.sin(th[1]), math.cos(th[0])])
        if -r.fun > best: best, bx = -r.fun, x
    return bx

def prod_value(U, m):
    x = prod_argmax(U, m); return float(np.min(np.abs(U @ x - m)))

if __name__ == '__main__':
    if sys.argv[1] == 'test':
        from families import sample, FAMS
        rng = np.random.default_rng(5); N = int(sys.argv[2])
        # central planes: the Bernstein claim
        worst = 9
        for _ in range(N):
            U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
            worst = min(worst, prod_value(U, np.zeros(4)))
        print(f'central planes, {N} random normal sets: min over samples of min_i |<x0,u_i>| = {worst:.6f} (s = {S:.6f})')
        for fam in FAMS:
            vals, rhos = [], []
            while len(vals) < N:
                P = sample(rng, fam); U, m = facets(P)
                if U is None: continue
                vals.append(prod_value(U, m)); rhos.append(rho_planes(U, m, sphere_only=True))
            vals = np.array(vals); rhos = np.array(rhos)
            print(f'{fam:10s}: prod witness >= s in {np.mean(vals >= S):.3f}; min {vals.min():.4f}; min rho {rhos.min():.4f}')
