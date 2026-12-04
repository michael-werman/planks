#!/usr/bin/env python3
"""FLOATING POINT. Does local search from a SPREAD start (uniform random points in B) drift towards a cluster?
Random-perturbation hill climbing on rho (rho_bb, tol 1e-3): move one random point by N(0, sigma^2 I), project
into B, accept if rho decreases; sigma decays geometrically. Reports n^2 rho and the half-mass radius R_half (radius
of the smallest disc, centred at a point of P or at the midpoint of two points, containing ceil(n/2) points), at the
start and at the end.
Usage: python3 -I local_search.py n seed steps"""
import sys, os, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rho_bb import rho_bb
import families as F


def r_half(P):
    n = len(P); h = (n + 1) // 2
    I, J = np.triu_indices(n, 1)
    C = np.vstack([P, (P[I] + P[J]) / 2])
    D = np.hypot(C[:, None, 0] - P[None, :, 0], C[:, None, 1] - P[None, :, 1])
    return float(np.sort(D, axis=1)[:, h - 1].min())


def main():
    n, seed, steps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(1000 + seed)
    P = F.random_disc(n, seed)
    rho = rho_bb(P, tol=1e-3)[0]
    print(f"# n={n} seed={seed} steps={steps} numpy={np.__version__}")
    print(f"start: n^2 rho = {n*n*rho:.4f}, R_half = {r_half(P):.4f} (n R_half = {n*r_half(P):.3f})", flush=True)
    sigma, t0 = 0.1, time.time()
    for it in range(steps):
        Q = P.copy(); k = rng.integers(n)
        Q[k] += sigma * rng.normal(size=2)
        r = math.hypot(*Q[k])
        if r > 1: Q[k] /= r
        rq = rho_bb(Q, tol=1e-3)[0]
        if rq < rho:
            P, rho = Q, rq
        sigma = max(5e-4, sigma * 0.9985)
        if (it + 1) % 500 == 0:
            print(f"  step {it+1}: n^2 rho = {n*n*rho:.4f}, R_half = {r_half(P):.4f}, sigma = {sigma:.1e}, "
                  f"{time.time()-t0:.0f}s", flush=True)
    print(f"end: n^2 rho = {n*n*rho:.4f}, R_half = {r_half(P):.4f} (n R_half = {n*r_half(P):.3f})")
    np.save(f"ls_n{n}_seed{seed}.npy", P)


if __name__ == '__main__':
    main()
