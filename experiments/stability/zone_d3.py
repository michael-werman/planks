#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof).

Stability of the zone bound for K central planes in R^3.
cov(U) = max_{x in S^2} min_i |<x,u_i>| for unit normals u_1..u_K, computed by enumerating the
candidate maximisers (u_i; normalised u_i + s u_j; normalised cross products of u_i - s u_j and
u_i - t u_k), which contain a global maximiser.
nonplanarity(U) = smallest eigenvalue of (1/K) sum_i u_i u_i^T (0 iff the planes form a pencil).

For each K and each threshold delta, we minimise cov(U) subject to nonplanarity(U) >= delta by
multistart Nelder-Mead (alternating random starts and perturbed regular pencils) on a penalised objective, and report  cov / sin(pi/(2K)) - 1.

Usage:  python3 zone_d3.py K_min K_max starts
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import minimize


def cov(U):
    K = len(U)
    C = [U]
    for i, j in itertools.combinations(range(K), 2):
        for s in (1, -1):
            w = U[i] + s * U[j]
            nw = np.linalg.norm(w)
            if nw > 1e-12:
                C.append((w / nw)[None, :])
    for i, j, k in itertools.combinations(range(K), 3):
        for s in (1, -1):
            for t in (1, -1):
                for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
                    w = np.cross(U[a] - s * U[b], U[a] - t * U[c])
                    nw = np.linalg.norm(w)
                    if nw > 1e-12:
                        C.append((w / nw)[None, :])
    X = np.vstack(C)
    return float(np.max(np.min(np.abs(X @ U.T), axis=1)))


def normals(z):
    z = np.asarray(z).reshape(-1, 2)
    th, ph = z[:, 0], z[:, 1]
    return np.stack([np.cos(th) * np.cos(ph), np.sin(th) * np.cos(ph), np.sin(ph)], axis=1)


def nonplanarity(U):
    return float(np.linalg.eigvalsh(U.T @ U / len(U))[0])


def obj(z, delta):
    U = normals(z)
    return cov(U) + 20 * max(0.0, delta - nonplanarity(U))


def best(K, delta, starts, rng):
    bestv, bestU = 9.0, None
    for st in range(starts):
        if st % 2 == 0:   # random start
            z0 = rng.uniform(-math.pi, math.pi, 2 * K)
            z0[1::2] *= 0.5
        else:             # perturbed regular pencil, with out-of-plane tilts of size about sqrt(delta)
            z0 = np.zeros(2 * K); z0[0::2] = np.arange(K) * math.pi / K
            z0 += rng.normal(0, 0.05, 2 * K); z0[1::2] += rng.normal(0, 2 * math.sqrt(delta) + 1e-3, K)
        r = minimize(obj, z0, args=(delta,), method='Nelder-Mead',
                     options={'maxiter': 4000 * K, 'xatol': 1e-10, 'fatol': 1e-12})
        r = minimize(obj, r.x, args=(delta,), method='Nelder-Mead',
                     options={'maxiter': 4000 * K, 'xatol': 1e-12, 'fatol': 1e-14})
        U = normals(r.x)
        if nonplanarity(U) >= delta - 1e-9 and cov(U) < bestv:
            bestv, bestU = cov(U), U
    return bestv, bestU


def main():
    k0, k1, starts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(12345)
    # sanity: regular pencil
    for K in range(k0, k1 + 1):
        z = np.zeros(2 * K); z[0::2] = np.arange(K) * math.pi / K
        print(f"K={K} regular pencil cov={cov(normals(z)):.10f} sin(pi/2K)={math.sin(math.pi/(2*K)):.10f}")
    for K in range(k0, k1 + 1):
        s = math.sin(math.pi / (2 * K))
        print(f"\nK={K}: min cov subject to nonplanarity >= delta (excess = cov/sin(pi/2K) - 1)")
        for delta in (0.0, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.2, 1 / 3 - 1e-6):
            if delta > 1 / 3:
                continue
            v, U = best(K, delta, starts, rng)
            print(f"  delta={delta:8.5f}  cov={v:.6f}  excess={v/s-1:+.5f}  "
                  f"excess/delta={(v/s-1)/delta if delta>0 else float('nan'):8.3f}")


if __name__ == '__main__':
    main()
