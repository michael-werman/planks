#!/usr/bin/env python3
"""FLOATING POINT. Line pencils: four planes through a common line at distance delta from 0 (equivalently, four lines
through q = (delta, 0) in the plane). H(delta) = min over directions of max over the unit circle of min distance.
Usage: python3 pencil2d.py"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import differential_evolution, minimize
from tools import circle_value, S

def val(phi, d):
    U = np.c_[np.cos(phi), np.sin(phi), np.zeros(4)]; m = U[:, 0] * d
    return circle_value(U, m, [0, 0, 1])

if __name__ == '__main__':
    for d in [0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.0]:
        best = 9
        for seed in range(3):
            r = differential_evolution(lambda p: val(p, d), [(0, math.pi)] * 4, seed=seed, maxiter=200, tol=1e-12, polish=False)
            r2 = minimize(lambda p: val(p, d), r.x, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14))
            best = min(best, r.fun, r2.fun)
        print(f'delta {d:4.2f}: H = {best:.6f}, H - s = {best - S:+.5f}, (H - s)/delta = {(best - S)/d if d else float("nan"):.4f}', flush=True)
