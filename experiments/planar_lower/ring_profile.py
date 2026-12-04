#!/usr/bin/env python3
"""FLOATING POINT. n^2 rho for the regular n-gon on a centred circle of radius r, for fixed r and growing n
(asymptotic profile of centred rings), and the maximiser location. Uses ../planar_study/rho_fast.py.
Usage: python3 ring_profile.py n1,n2,... r1,r2,..."""
import sys, math, numpy as np
sys.path.insert(0, '../planar_study'); import rho_fast

def ring(n, r, centre=False):
    P = [(r*math.cos(2*math.pi*k/n), r*math.sin(2*math.pi*k/n)) for k in range(n)]
    if centre: P.append((0.0, 0.0))
    return np.array(P)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1].split(',')]; rs = [float(a) for a in sys.argv[2].split(',')]
    for r in rs:
        row = []
        for n in ns:
            rho, x = rho_fast.rho(ring(n, r), return_point=True)
            row.append(f"n={n}: n^2rho={n*n*rho:.4f} |x*|={np.hypot(*x):.3f}")
        print(f"r={r:.3f}  " + "  ".join(row), flush=True)
