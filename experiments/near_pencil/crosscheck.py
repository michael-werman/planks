#!/usr/bin/env python3
"""FLOATING POINT. Cross-check rho_bb against ../planar_study/rho_fast.py (independent method) on random sets."""
import sys, os, time, math
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
sys.path.insert(0, os.path.join(here, '..', 'planar_study'))
from rho_bb import rho_bb
import rho_fast
rng = np.random.default_rng(20261204)
worst = 0.0
for trial in range(40):
    n = int(rng.integers(4, 16)); s = rng.choice([1.0, 0.3, 0.05])
    P = rng.normal(size=(n, 2)); P /= np.maximum(1, np.hypot(P[:, 0], P[:, 1]))[:, None]; P *= s
    a = rho_bb(P, tol=1e-6)[0]; b = rho_fast.rho(P)
    worst = max(worst, abs(a - b) / b)
print(f"40 random sets, n in [4,15]: max relative difference rho_bb(tol=1e-6) vs rho_fast = {worst:.2e}")
for n in (128,):
    t = 2 * math.pi * np.arange(n) / n; P = np.stack([np.cos(t), np.sin(t)], 1)
    t0 = time.time(); r = rho_bb(P)[0]
    print(f"inscribed {n}-gon: n^2 rho in [{n*n*r:.3f}, {n*n*r*1.005:.3f}] ({time.time()-t0:.1f}s)")
