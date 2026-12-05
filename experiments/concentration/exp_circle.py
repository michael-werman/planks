#!/usr/bin/env python3
"""EVIDENCE (FLOATING POINT): points on one fixed circle (task item (b)).

Families on the circle of radius R about the origin: regular n-gon (n even / odd), i.i.d. uniform angles (seeded),
and the angle set of an additive basis (angles 2*theta_b, theta_b = pi(b+1/2)/N as in near_pencil O2, but on a
circle of FIXED radius R, i.e. not shrinking).  Prints n^2 L (rho in [L, L(1+tol)]).
Run: python3 -I exp_circle.py
"""
import sys, os, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from _load import rho_bb, rho_bb_mod


def two_ap_basis(m):
    a = (m + 1) // 2
    return np.array(list(range(a)) + [a * j for j in range(1, m - a + 1)]), a * (m - a + 1)


def on_circle(angles, R):
    return R * np.stack([np.cos(angles), np.sin(angles)], 1)


if __name__ == '__main__':
    tol = 0.01
    rows = []
    for R in (1.0, 0.5):
        for n in (16, 17, 32, 33, 64, 65, 96, 97):
            fams = [('regular', 2 * math.pi * np.arange(n) / n + 0.1234)]
            for seed in (1, 2):
                rng = np.random.default_rng(seed)
                fams.append((f'random{seed}', rng.uniform(0, 2 * math.pi, n)))
            b, N = two_ap_basis(n)
            fams.append(('additive', 2 * math.pi * (b + 0.5) / N))
            for name, ang in fams:
                L, x = rho_bb(on_circle(ang, R), tol=tol)
                print(f'R={R} n={n:3d} {name:9s} n^2L={n * n * L:9.2f}  nL={n * L:.4f}  x=({x[0]:+.3f},{x[1]:+.3f})',
                      flush=True)
