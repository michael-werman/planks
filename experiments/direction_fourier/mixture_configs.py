"""FLOATING POINT exploration (not a certificate).

Finite configurations shaped like the F10 measures nu = (1-f) delta_0 + f sigma_eps: m points in a small cluster at
the centre and k points on the circle |x| = eps. Computes K rho(P), K = C(n,2), where rho(P) is the smallest plank
half-width such that the planks around all spanned lines cover the unit disc:
    rho(P) = max_{y in B} min_{pairs} dist(y, line pq)
(grid search, then local refinement of the best grid points; a lower estimate of the true max, accurate to ~1e-6
after refinement in tests). Conjecture: liminf K rho >= pi/2.
Usage: python3 -I -B mixture_configs.py
"""
import itertools
import numpy as np
from scipy.optimize import minimize


def lines(P):
    U, C = [], []
    for p, q in itertools.combinations(P, 2):
        d = q - p
        nd = np.hypot(*d)
        if nd < 1e-14:
            continue
        u = np.array([-d[1], d[0]]) / nd
        U.append(u); C.append(u @ p)
    return np.array(U), np.array(C)


def mindist(Y, U, C, chunk=256):
    out = np.full(len(Y), np.inf)
    for i in range(0, len(U), chunk):
        out = np.minimum(out, np.abs(Y @ U[i:i + chunk].T - C[i:i + chunk]).min(axis=1))
    return out


def rho(P, ngrid=500, nref=40):
    U, C = lines(P)
    xs = np.linspace(-1, 1, ngrid)
    X, Y = np.meshgrid(xs, xs)
    G = np.c_[X.ravel(), Y.ravel()]
    G = G[(G ** 2).sum(1) <= 1]
    # add boundary points (the max is often on the circle)
    th = np.linspace(0, 2 * np.pi, 8 * ngrid, endpoint=False)
    G = np.vstack([G, np.c_[np.cos(th), np.sin(th)]])
    m = mindist(G, U, C)
    best = m.max()
    for y0 in G[np.argsort(-m)[:nref]]:
        def neg(z):
            r = np.hypot(*z)
            z = z / max(r, 1.0)  # project into the disc
            return -mindist(z[None], U, C)[0]
        res = minimize(neg, y0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 2000})
        best = max(best, -res.fun)
    return best


def config(m, k, eps, delta, rot=0.0, shape='polygon'):
    """m cluster points: regular m-gon of radius delta (shape 'polygon') or on a segment of length 2 delta
    ('segment'); k points equally spaced on |x| = eps, rotated by rot."""
    if shape == 'polygon':
        a = 2 * np.pi * np.arange(m) / m
        Pc = delta * np.c_[np.cos(a), np.sin(a)]
    else:
        Pc = np.c_[np.linspace(-delta, delta, m), np.zeros(m)]
    b = 2 * np.pi * np.arange(k) / k + rot
    Pb = eps * np.c_[np.cos(b), np.sin(b)]
    return np.vstack([Pc, Pb])


def Krho(P):
    n = len(P)
    return n * (n - 1) / 2 * rho(P)


if __name__ == '__main__':
    print('pi/2 =', np.pi / 2)
    for n in [8, 12, 16]:
        a = 2 * np.pi * np.arange(n) / n
        print(f'regular {n}-gon: K rho = {Krho(np.c_[np.cos(a), np.sin(a)]):.4f}')


def hill_climb(P, iters=400, step=0.05, seed=0, ngrid=200, nref=5):
    """Random-perturbation descent on rho (points kept in the disc); returns the final P and K rho
    (re-evaluated at full resolution)."""
    rng = np.random.default_rng(seed)
    P = P.copy()
    cur = rho(P, ngrid, nref)
    for it in range(iters):
        Q = P.copy()
        i = rng.integers(len(P))
        Q[i] += rng.normal(scale=step, size=2)
        r = np.hypot(*Q[i])
        if r > 1:
            Q[i] /= r
        v = rho(Q, ngrid, nref)
        if v < cur:
            P, cur = Q, v
        if it % 100 == 99:
            step *= 0.7
    n = len(P)
    return P, n * (n - 1) / 2 * rho(P)
