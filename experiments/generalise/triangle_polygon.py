#!/usr/bin/env python3
"""FLOATING POINT exploration (not a proof): three points in a centrally symmetric convex polygon K, covering radius in
the norm of K (relative widths, Ball's normalisation):
    rho_K(T) = max_{x in K} min_i |<x,u_i> - m_i| / h_K(u_i),
over the three side lines of a triangle T with vertices in K; lambda_K(3) = inf_T rho_K(T).  For the disc
lambda(3) = 1/2 (Paper I, Prop. three).  Ball's theorem gives lambda_K(3) >= 1/3.

rho_K(T) is computed exactly up to rounding: F(x) = min_i |f_i(x)| is linear on every cell of the arrangement of the
lines f_i = 0, f_i = +-f_j and the edges of K, so its maximum over K is attained at a vertex of that arrangement; we
evaluate F at all pairwise intersections of these lines that lie in K, and at the vertices of K.

Usage: python3 triangle_polygon.py body starts seed      (body in: square, hexagon, octagon, disc256)
"""
import sys, math, itertools, time
import numpy as np
from scipy.optimize import minimize


def regular(k, phase=0.0):
    t = phase + 2 * np.pi * np.arange(k) / k
    return np.stack([np.cos(t), np.sin(t)], 1)


BODIES = {
    'square': np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]], float),
    'hexagon': regular(6),
    'octagon': regular(8, np.pi / 8),
    'disc256': regular(256),
}


def lines_of_polygon(V):
    """edges as (a, b, c) with a x + b y = c, normal outward, and the inequality description a x + b y <= c."""
    L = []
    k = len(V)
    for i in range(k):
        p, q = V[i], V[(i + 1) % k]
        a, b = q[1] - p[1], -(q[0] - p[0])
        c = a * p[0] + b * p[1]
        if c < 0:
            a, b, c = -a, -b, -c
        L.append((a, b, c))
    return np.array(L)


def h(V, u):
    return np.max(V @ u)


def rho(T, V, E):
    """T: 3x2 triangle vertices, V polygon vertices, E polygon edge lines. Returns the K-norm covering radius."""
    fs = []
    for i in range(3):
        p, q = T[(i + 1) % 3], T[(i + 2) % 3]
        u = np.array([q[1] - p[1], -(q[0] - p[0])])
        nu = np.linalg.norm(u)
        if nu < 1e-14:
            return 10.0
        u /= nu
        hk = h(V, u)
        fs.append((u / hk, (u @ p) / hk))   # f(x) = <x, a> - b, K-normalised
    lines = [(a[0], a[1], b) for a, b in fs]
    for i, j in itertools.combinations(range(3), 2):
        for s in (1.0, -1.0):
            a = fs[i][0] - s * fs[j][0]; b = fs[i][1] - s * fs[j][1]
            lines.append((a[0], a[1], b))
    lines += [tuple(e) for e in E]
    A = np.array(lines)
    best = 0.0
    Fa = np.array([f[0] for f in fs]); Fb = np.array([f[1] for f in fs])
    pts = [v for v in V]
    for i, j in itertools.combinations(range(len(A)), 2):
        M = A[[i, j], :2]
        det = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
        if abs(det) < 1e-14:
            continue
        x = np.linalg.solve(M, A[[i, j], 2])
        pts.append(x)
    X = np.array(pts)
    inside = np.all(X @ E[:, :2].T <= E[:, 2] + 1e-12, axis=1)
    X = X[inside]
    vals = np.min(np.abs(X @ Fa.T - Fb), axis=1)
    return float(np.max(vals))


def to_K(z, V, E):
    """map R^6 into K: radial squashing p -> p * tanh(g(p)) / g(p), g the gauge of K."""
    P = z.reshape(3, 2)
    g = np.max(P @ (E[:, :2] / E[:, 2:3]).T, axis=1, keepdims=True)
    g = np.maximum(g, 1e-300)
    return P * (np.tanh(g) / g)


def obj(z, V, E):
    T = to_K(z, V, E)
    area = abs((T[1, 0] - T[0, 0]) * (T[2, 1] - T[0, 1]) - (T[1, 1] - T[0, 1]) * (T[2, 0] - T[0, 0]))
    if area < 1e-12:
        return 10.0
    return rho(T, V, E)


if __name__ == '__main__':
    body, nstarts, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    V = BODIES[body]; E = lines_of_polygon(V)
    rng = np.random.default_rng(seed)
    best = (9, None); t0 = time.time()
    for s in range(nstarts):
        kind = ['uniform', 'boundary', 'cluster'][s % 3]
        if kind == 'uniform':
            z = rng.normal(size=6)
        elif kind == 'boundary':
            z = 4 * rng.normal(size=6)
        else:
            z = 0.05 * rng.normal(size=6)
        res = minimize(obj, z, args=(V, E), method='Nelder-Mead',
                       options=dict(maxfev=6000, xatol=1e-10, fatol=1e-12, adaptive=True))
        res = minimize(obj, res.x, args=(V, E), method='Nelder-Mead',
                       options=dict(maxfev=6000, xatol=1e-11, fatol=1e-13, adaptive=True))
        T = to_K(res.x, V, E)
        if res.fun < best[0]:
            best = (res.fun, T)
        print('start %3d %-8s rho=%.7f   (%.0fs)' % (s, kind, res.fun, time.time() - t0), flush=True)
    print('BODY %s BEST rho_K = %.8f' % (body, best[0]))
    print('triangle:\n', np.array2string(best[1], precision=6))
