#!/usr/bin/env python3
"""FLOATING POINT. Growth of n^2 rho for spread (non-concentrated) families at larger n.
rho by rho_bb with tol 1% (printed: lower bound L; rho <= 1.01 L). Seeds explicit.
Usage: python3 -I run_large.py"""
import sys, os, time, math, json, platform
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rho_bb import rho_bb
import families as F

NS = [32, 64, 128, 192, 256]
fams = {}
for sd in (1, 2, 3, 4):
    fams[f'uniform random in B (seed {sd})'] = (lambda sd: (lambda n: F.random_disc(n, sd)))(sd)
fams['square grid filling B'] = F.grid
fams['jittered grid sigma=0.2h (seed 1)'] = lambda n: F.jittered_grid(n, 0.2, 1)
fams['inscribed regular n-gon'] = lambda n: F.ring(n, 1.0)
fams['two concentric rings R=1/2,1'] = lambda n: np.vstack([F.ring(n // 2, 0.5), F.ring(n - n // 2, 1.0, phase=0.1)])

print(f"# python={platform.python_version()} numpy={np.__version__} (FLOATING POINT), tol=0.01")
out = []
for name, gen in fams.items():
    for n in NS:
        P = gen(n); t0 = time.time(); r, x = rho_bb(P, tol=0.01); dt = time.time() - t0
        print(f"{name:40s} | {n:4d} | n^2 rho = {n*n*r:9.3f} | n^2 rho/log n = {n*n*r/math.log(n):7.3f} | "
              f"n^2 rho/sqrt n = {n*n*r/math.sqrt(n):7.3f} | {dt:6.1f}s", flush=True)
        out.append(dict(family=name, n=n, n2rho_lower=n * n * r, time=dt))
json.dump(out, open('results_large.json', 'w'), indent=1)
