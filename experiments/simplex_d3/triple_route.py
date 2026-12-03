#!/usr/bin/env python3
"""FLOATING POINT. "Triple + move" route for (R) / the 4-slab statement. d_i(x) = min_eps [ d(x, eps u_i) - r_i(eps) ],
r_i(eps) = arccos(s + eps m_i): d_i(x) <= 0 iff dist(x, H_i) >= s; d_i is 1-Lipschitz on S^2. If for some triple T and
point x, max_{i in T} d_i(x) + d_j(x) <= 0 (j the fourth index), moving from x toward the nearer cap of H_j by d_j(x)^+
gives a point with all d_i <= 0. We take x = x_T, a minimiser of max_{i in T} d_i (computed by sampling + Nelder-Mead),
and report E = min_T [ R_T + d_j(x_T) ], R_T = max_{i in T} d_i(x_T). E <= 0 certifies the configuration.
Usage: python3 triple_route.py N Mmax seed
"""
import sys, math, itertools, numpy as np
from scipy.optimize import minimize
import relaxed as R
s = R.S8
rng0 = np.random.default_rng(12345)
G = rng0.normal(size=(6000, 3)); G /= np.linalg.norm(G, axis=1)[:, None]

def dvals(X, U, m):
    """(n,4) array of d_i at the rows of X."""
    C = np.clip(X @ U.T, -1, 1); A = np.arccos(C)            # angle to +u_i; angle to -u_i is pi - A
    rp = np.arccos(s + m); rm = np.arccos(s - m)
    return np.minimum(A - rp[None, :], (math.pi - A) - rm[None, :])

def best_center(U, m, T):
    f = lambda X: np.max(dvals(X, U, m)[:, T], axis=1)
    v = f(G); x0 = G[int(np.argmin(v))]
    def g(z):
        x = z / max(np.linalg.norm(z), 1e-12); return float(f(x[None, :])[0])
    z = minimize(g, x0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxfev': 4000}).x
    x = z / np.linalg.norm(z); return x, g(x)

def E_of(U, m):
    best = math.inf
    for j in range(4):
        T = [i for i in range(4) if i != j]
        x, RT = best_center(U, m, T)
        best = min(best, RT + float(dvals(x[None, :], U, m)[0, j]))
    return best

if __name__ == '__main__':
    N, Mmax, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
    rows = []
    for _ in range(N):
        U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; m = rng.uniform(-Mmax, Mmax, 4)
        rows.append((E_of(U, m), R.value(U, m) - s))
    rows = np.array(rows)
    print(f'N={N} Mmax={Mmax}: E <= 0 in {np.sum(rows[:, 0] <= 1e-9)}/{N}; max E = {rows[:, 0].max():.4f}; '
          f'F-s at the worst E: {rows[np.argmax(rows[:, 0]), 1]:.4f}; min F-s = {rows[:, 1].min():.4f}')
    bad = rows[rows[:, 0] > 1e-9]
    if len(bad): print('  failures: F-s range', bad[:, 1].min(), bad[:, 1].max())
