#!/usr/bin/env python3
"""EVIDENCE (FLOATING POINT): regular even n-gons on a circle of fixed radius R about the origin, larger n.
Run: python3 -I exp_circle_even.py"""
import sys, os, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from _load import rho_bb

if __name__ == '__main__':
    for R in (0.5, 0.3):
        for n in (32, 64, 96, 128, 160, 192):
            ang = 2 * math.pi * np.arange(n) / n + 0.1234
            P = R * np.stack([np.cos(ang), np.sin(ang)], 1)
            L, x = rho_bb(P, tol=0.01)
            print(f'R={R} n={n:3d} regular n^2L={n*n*L:8.2f} |x|={math.hypot(*x):.3f}', flush=True)
