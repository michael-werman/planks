#!/usr/bin/env python3
"""FLOATING POINT. Which simple witness rules hold at the centres of the replayed WIT leaves, split by max|m|.
Rules computed from the planes only (no vertices needed): bang, poles, bpts (16 sign-sum points), cpair (the six great
circles span(u_i,u_j), i.e. perpendicular to the edges), fpole (the far poles -sign(m_i) u_i), prod (product maximiser).
Usage: python3 leaf_rules.py leaves.npz N"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tools import *
from rules import SIG16
import prodrule as PR
from analyze_leaves import planes
PR.GRID = PR.fib(2000)
L = np.load(sys.argv[1])['leaves']; N = int(sys.argv[2])
idx = np.where(L[:, 0] == 5)[0]; idx = np.random.default_rng(2).choice(idx, min(N, len(idx)), replace=False)
out = []
for i in idx:
    U, m = planes(L[i, 1:10])
    d = lambda X: np.min(np.abs(np.atleast_2d(X) @ U.T - m), axis=1)
    beta, v = bang_beta(U, True)
    W = SIG16 @ U; nr = np.linalg.norm(W, axis=1)
    cp = max(circle_value(U, m, np.cross(U[a], U[b])) for a in range(4) for b in range(a + 1, 4))
    fp = np.max(d(-np.sign(m + 1e-300)[:, None] * U))
    out.append((np.max(np.abs(m)), 1 / beta, np.max(d(np.array([v, -v]))), np.max(d(W / nr[:, None])), cp, fp,
                PR.prod_value(U, m), rho_planes(U, m, sphere_only=True)))
R = np.array(out); names = ['bang', 'poles', 'bpts', 'cpair', 'fpole', 'prod']
for lo, hi in ((0, 0.3), (0.3, 0.6), (0.6, 1.01)):
    sel = (R[:, 0] >= lo) & (R[:, 0] < hi)
    if not sel.any(): continue
    print(f'max|m| in [{lo},{hi}): {sel.sum()} WIT leaf centres; rule >= s in: ' +
          ', '.join(f'{n} {np.mean(R[sel, 1 + k] >= S):.3f}' for k, n in enumerate(names)) +
          f'; union of all {np.mean(np.max(R[sel, 1:7], axis=1) >= S):.4f}; bpts|cpair {np.mean(np.maximum(R[sel,3], R[sel,4]) >= S):.4f}')
