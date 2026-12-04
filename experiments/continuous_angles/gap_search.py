#!/usr/bin/env python3
"""FLOATING POINT exploration. Continuous version of the angle problem behind the Construction Theorem.

For angles theta_1..theta_n, let G_d(theta) be the largest gap mod pi of the sums sum_{k in F} theta_k over the d-subsets F
(the distinct values cut the circle R/piZ into arcs). The Construction Theorem gives lambda_d(n) <= sin(G_d/2) for any
distinct angles; additive bases (theta_k = pi b_k / N) give G = pi / p_d(n). This script minimises G_d over all angles
(random restarts + Nelder-Mead on n-1 angles, theta_1 = 0 by shift invariance; also restarts seeded from the best
additive basis, slightly perturbed) and compares Gamma_d(n) := min G found with pi/p_d(n) and with pi/binom(n,d).
p_d(n) for small n is computed by brute force (exact integer search).
Usage: python3 gap_search.py d n_min n_max restarts seed
Output: one line per n: G*K/pi for the best continuous angles found, for the additive basis (K/p_d(n)), and their ratio.
A local search: "not found" means not found. Nothing here is used in a proof.
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import minimize

def gap(th, d):
    s = np.sort(np.mod([sum(c) for c in itertools.combinations(th, d)], math.pi))
    return float(max(np.max(np.diff(s)), s[0] + math.pi - s[-1]))

def p_d(n, d):
    """Largest N such that some n-subset of Z_N has every residue as a sum of d distinct elements (brute force, 0 in set)."""
    K = math.comb(n, d); best = None
    for N in range(K, n - 1, -1):
        for rest in itertools.combinations(range(1, N), n - 1):
            A = (0,) + rest
            if len({sum(c) % N for c in itertools.combinations(A, d)}) == N:
                return N, A
    return None

if __name__ == '__main__':
    d, n0, n1, R, seed = (int(a) for a in sys.argv[1:6])
    rng = np.random.default_rng(seed)
    for n in range(n0, n1 + 1):
        K = math.comb(n, d)
        N, A = p_d(n, d)
        lat = np.array(A) * math.pi / N
        f = lambda z: gap(np.r_[0.0, z], d)
        best = (gap(lat, d), lat); rand_best = math.inf
        starts = [('random', rng.uniform(0, math.pi, n - 1)) for _ in range(R)] + \
                 [('seeded', lat[1:] + rng.normal(0, 0.3 * math.pi / N, n - 1)) for _ in range(R)]
        for kind, z in starts:
            for _ in range(3):
                r = minimize(f, z, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 4000 * n})
                z = r.x
            if kind == 'random':
                rand_best = min(rand_best, r.fun)
            if r.fun < best[0] - 1e-12:
                best = (r.fun, np.r_[0.0, r.x])
        print(f"d={d} n={n} K={K} p_d(n)={N}  continuous G*K/pi={best[0]*K/math.pi:.4f}  additive K/p_d={K/N:.4f}"
              f"  ratio={best[0]*N/math.pi:.4f}  random-starts-only G*K/pi={rand_best*K/math.pi:.4f}  angles/pi={np.round(np.sort(np.mod(best[1],math.pi))/math.pi,4).tolist()}",
              flush=True)
