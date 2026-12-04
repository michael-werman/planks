#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof).

Planar clusters: for an n-point set Q in R^2, G(Q) is the largest gap (mod pi) of the directions of
the binom(n,2) lines through two points of Q. By Theorem 3.2 of NOTES.md, a sequence of n-point sets
whose spanned lines tend to the centre has rho -> sin(pi/(2K)), K = binom(n,2), only if some Q has
G(Q) = pi/K exactly. We minimise G(Q) (a) over all Q and (b) over concyclic Q (points e^{i a_k}, where
the chord direction is (a_k + a_l)/2 + pi/2), and report K*G/pi (= 1 iff the directions are regular).

Usage: python3 directions_d2.py n_min n_max starts
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import minimize


def maxgap(angles):
    a = np.sort(np.mod(angles, math.pi))
    g = np.diff(np.concatenate([a, [a[0] + math.pi]]))
    return float(np.max(g))


def G_general(z, n):
    Q = np.asarray(z).reshape(n, 2)
    ang = []
    for i, j in itertools.combinations(range(n), 2):
        d = Q[j] - Q[i]
        if d @ d < 1e-14:
            return math.pi
        ang.append(math.atan2(d[1], d[0]))
    return maxgap(np.array(ang))


def G_circle(a, n):
    ang = [(a[i] + a[j]) / 2 + math.pi / 2 for i, j in itertools.combinations(range(n), 2)]
    return maxgap(np.array(ang))


def run(fun, dim, n, starts, rng):
    best, bx = 9.0, None
    for _ in range(starts):
        x0 = rng.uniform(-1, 1, dim) * (math.pi if fun is G_circle else 1)
        r = minimize(fun, x0, args=(n,), method='Nelder-Mead',
                     options={'maxiter': 20000, 'xatol': 1e-12, 'fatol': 1e-14})
        for _ in range(3):
            r = minimize(fun, r.x, args=(n,), method='Nelder-Mead',
                         options={'maxiter': 20000, 'xatol': 1e-13, 'fatol': 1e-15})
        if r.fun < best:
            best, bx = r.fun, r.x
    return best, bx


def main():
    n0, n1, starts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(2026)
    for n in range(n0, n1 + 1):
        K = n * (n - 1) // 2
        g, x = run(G_general, 2 * n, n, starts, rng)
        gc, xc = run(G_circle, n, n, starts, rng)
        print(f"n={n} K={K}: general min K*G/pi = {K*g/math.pi:.6f}; concyclic min K*G/pi = {K*gc/math.pi:.6f}")
        print("   general best Q =", np.round(np.asarray(x).reshape(n, 2), 5).tolist())
        sys.stdout.flush()


if __name__ == '__main__':
    main()
