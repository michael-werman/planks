#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof): lambda_d(d+1), i.e. the least covering radius of the unit ball B^d by the
d+1 facet hyperplanes of a simplex with vertices in B^d.  Compared with the conjecture sin(pi/(2(d+1))).

rho(H) = max_{x in B} min_i |<x,u_i> - m_i| is computed exactly up to rounding by enumerating KKT candidates:
 (a) interior points where all d+1 signed functions s_i(<x,u_i>-m_i) are equal (a linear system);
 (b) sphere points x = U_A^T y (A an active set of size k <= d) with the k signed functions equal, which gives a
     quadratic equation in the common value.
The maximum of the true objective over all candidates in the ball is rho (the maximiser satisfies KKT; we evaluate the
true objective at every candidate, so wrong candidates can only lower the result if KKT candidates were missed --
we cross-check against random sampling of the sphere).

Usage: python3 simplex_ball.py d starts seed
"""
import sys, itertools, math, time
import numpy as np
from scipy.optimize import minimize


def facets(P):
    """P: (d+1) x d vertices. Returns unit normals U (d+1 x d) and offsets m, facet i opposite vertex i."""
    n, d = P.shape
    U = np.zeros((n, d)); m = np.zeros(n)
    for i in range(n):
        Q = np.delete(P, i, axis=0)
        A = Q[1:] - Q[0]                      # (d-1) x d
        # normal = null vector of A
        _, s, vt = np.linalg.svd(A)
        u = vt[-1]
        U[i] = u; m[i] = u @ Q[0]
    return U, m


def F(x, U, m):
    return np.min(np.abs(U @ x - m))


SUBSETS = {}


def rho(U, m):
    n, d = U.shape
    best = 0.0
    if (n, d) not in SUBSETS:
        SUBSETS[(n, d)] = [list(A) for k in range(1, min(n, d) + 1) for A in itertools.combinations(range(n), k)]
    # (a) interior: all n equal (n = d+1 unknowns x (d) and s (1))
    for sig in itertools.product((1.0, -1.0), repeat=n):
        sig = np.array(sig)
        M = np.hstack([sig[:, None] * U, -np.ones((n, 1))])
        try:
            sol = np.linalg.solve(M, sig * m)
        except np.linalg.LinAlgError:
            continue
        x = sol[:d]
        if x @ x <= 1 + 1e-12:
            best = max(best, F(x / max(1.0, np.linalg.norm(x)), U, m))
    # (b) sphere candidates
    for A in SUBSETS[(n, d)]:
        UA = U[A]; G = UA @ UA.T
        try:
            Gi = np.linalg.inv(G)
        except np.linalg.LinAlgError:
            continue
        mA = m[A]
        for sig in itertools.product((1.0, -1.0), repeat=len(A) - 1):
            sig = np.array((1.0,) + sig)
            # y = Gi (mA + s sig); |x|^2 = (mA + s sig)^T Gi (mA + s sig) = 1
            a = sig @ Gi @ sig; b = 2 * sig @ Gi @ mA; c = mA @ Gi @ mA - 1
            disc = b * b - 4 * a * c
            if disc < 0 or a <= 0:
                continue
            for s in ((-b + math.sqrt(disc)) / (2 * a), (-b - math.sqrt(disc)) / (2 * a)):
                y = Gi @ (mA + s * sig)
                x = UA.T @ y
                nx = np.linalg.norm(x)
                if nx > 0:
                    best = max(best, F(x / nx, U, m))
    return best


def to_ball(z, d):
    P = z.reshape(-1, d)
    r = np.linalg.norm(P, axis=1, keepdims=True)
    return P * (np.tanh(r) / np.maximum(r, 1e-300))


def from_ball(P):
    r = np.linalg.norm(P, axis=1, keepdims=True)
    r = np.minimum(r, 1 - 1e-9)
    return P * (np.arctanh(r) / np.maximum(r, 1e-300))


def obj(z, d):
    P = to_ball(z, d)
    try:
        U, m = facets(P)
        # degenerate simplex: penalise
        vol = abs(np.linalg.det(P[1:] - P[0]))
        if vol < 1e-12:
            return 10.0
        return rho(U, m)
    except Exception:
        return 10.0


def sample_check(U, m, d, N=200000, seed=1):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(N, d)); X /= np.linalg.norm(X, axis=1, keepdims=True)
    X *= rng.uniform(0, 1, (N, 1)) ** (1.0 / d) * 0 + 1   # sphere points
    return np.max(np.min(np.abs(X @ U.T - m), axis=1))


def starts(d, rng, kind):
    n = d + 1
    if kind == 'uniform':
        P = rng.normal(size=(n, d)); P /= np.linalg.norm(P, axis=1, keepdims=True); P *= rng.uniform(0, 1, (n, 1)) ** (1 / d)
        return P
    if kind == 'sphere':
        P = rng.normal(size=(n, d)); return P / np.linalg.norm(P, axis=1, keepdims=True) * 0.999
    if kind == 'cluster':
        return 0.05 * rng.normal(size=(n, d))
    if kind == 'pencil':   # near-central construction of Theorem B type, perturbed
        th = np.pi * np.arange(n) / n + 0.1
        tau = -1 / np.tan(th)
        P = np.zeros((n, d))
        for k in range(n):
            P[k, :d - 2] = 0.3 * np.array([tau[k] ** e for e in range(1, d - 1)]) / (1 + np.abs(tau[k]) ** (d - 2))
            w = 0.2 / (1j - tau[k])
            P[k, d - 2] = w.real; P[k, d - 1] = w.imag
        return P + 0.01 * rng.normal(size=(n, d))


if __name__ == '__main__':
    d, nstarts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    conj = math.sin(math.pi / (2 * (d + 1)))
    # sanity: inscribed regular simplex and Bang
    print('d=%d  conjecture sin(pi/(2(d+1))) = %.6f   Bang 1/(d+1) = %.6f' % (d, conj, 1 / (d + 1)))
    best = (9, None); t0 = time.time()
    kinds = ['uniform', 'sphere', 'cluster', 'pencil'] if d >= 3 else ['uniform', 'sphere', 'cluster']
    for s in range(nstarts):
        kind = kinds[s % len(kinds)]
        z0 = from_ball(starts(d, rng, kind)).ravel()
        res = minimize(obj, z0, args=(d,), method='Nelder-Mead',
                       options=dict(maxfev=4000 * d, xatol=1e-9, fatol=1e-11, adaptive=True))
        res = minimize(obj, res.x, args=(d,), method='Nelder-Mead',
                       options=dict(maxfev=4000 * d, xatol=1e-10, fatol=1e-12, adaptive=True))
        P = to_ball(res.x, d)
        if res.fun < best[0]:
            best = (res.fun, P)
        print('start %3d %-8s rho=%.6f  max|p|=%.4f  ratio to conj=%.5f  (%.0fs)' %
              (s, kind, res.fun, np.max(np.linalg.norm(P, axis=1)), res.fun / conj, time.time() - t0), flush=True)
    U, m = facets(best[1])
    print('BEST rho=%.7f (conj %.7f, ratio %.5f); sampled sphere max=%.7f' % (best[0], conj, best[0] / conj,
                                                                            sample_check(U, m, d)))
    print('vertices:\n', np.array2string(best[1], precision=5))
    print('|vertices|:', np.array2string(np.linalg.norm(best[1], axis=1), precision=5))
    print('facet offsets |m|:', np.array2string(np.abs(m), precision=5))
