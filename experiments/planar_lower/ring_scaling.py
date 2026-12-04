#!/usr/bin/env python3
"""FLOATING POINT. Regular n-gon on a centred circle of radius alpha/n (scaling of the best rings in
../planar_study): for each n, minimise n^2 rho over alpha on a grid, to see where n^2 rho of rings goes as n grows.
Usage: python3 ring_scaling.py n1,n2,... alpha_lo alpha_hi steps"""
import sys, math, numpy as np
sys.path.insert(0, '../planar_study'); import rho_fast

def ring(n, r):
    k = np.arange(n); return r * np.stack([np.cos(2 * math.pi * k / n), np.sin(2 * math.pi * k / n)], 1)

if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1].split(',')]
    lo, hi, st = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    for n in ns:
        vals = [(n * n * rho_fast.rho(ring(n, al / n)), al) for al in np.linspace(lo, hi, st)]
        best = min(vals)
        print(f"n={n}: best n^2 rho = {best[0]:.4f} at alpha = {best[1]:.3f};  all: " +
              " ".join(f"{a:.2f}:{v:.3f}" for v, a in vals), flush=True)
