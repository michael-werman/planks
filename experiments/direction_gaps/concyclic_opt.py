#!/usr/bin/env python3
"""FLOATING POINT: min over CONCYCLIC n-sets (points e^{i a_k}, chord directions (a_i+a_j)/2 + pi/2) of the largest
gap, by SLP in the angles (with the order frozen the gaps are LINEAR in the angles, so each LP step is exact
within its cell) + multistart.  Compare with pi/p_2(n): does any non-lattice circle beat the additive bases?
Usage: python3 -I concyclic_opt.py n starts seed"""
import sys, math, itertools
import numpy as np
from scipy.optimize import linprog
n, starts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
pairs = np.array(list(itertools.combinations(range(n), 2))); K = len(pairs)
Gd = np.zeros((K, n)); Gd[np.arange(K), pairs[:, 0]] = 0.5; Gd[np.arange(K), pairs[:, 1]] = 0.5
def dirs(a): return np.mod(Gd @ a, math.pi)
def maxgap(a):
    d = np.sort(dirs(a)); return np.diff(np.r_[d, d[0] + math.pi]).max()
def slp(a, r=0.1):
    best = maxgap(a)
    for it in range(500):
        d = dirs(a); o = np.argsort(d); ds = d[o]
        g = np.diff(np.r_[ds, ds[0] + math.pi]); Gs = Gd[o]; G = np.roll(Gs, -1, 0) - Gs
        res = linprog(np.r_[np.zeros(n), 1], A_ub=np.c_[G, -np.ones(K)], b_ub=-g,
                      bounds=[(-r, r)] * n + [(None, None)], method='highs')
        if res.status != 0: r /= 2; continue
        a2 = a + res.x[:n]; v = maxgap(a2)
        if v < best - 1e-15: a, best, r = a2, v, min(0.5, 2 * r)
        else:
            r /= 2
            if r < 1e-12: break
    return a, best
rng = np.random.default_rng(seed); bv = 9
for s in range(starts):
    a, v = slp(rng.uniform(0, 2 * math.pi, n))
    if v < bv - 1e-12: bv, ba = v, a
print(f"n={n}: best concyclic K*G/pi = {K*bv/math.pi:.9f}  (1/that * K = {math.pi/bv:.6f}; starts {starts}, seed {seed})")
