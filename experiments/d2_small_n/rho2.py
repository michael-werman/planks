#!/usr/bin/env python3
"""FLOATING POINT. rho(P) = max_{x in B^2} min_L dist(x, L) over the lines L spanned by a finite P in the unit disc.
f(x) = min_L |<x,u_L> - m_L| is piecewise linear, so its maximum over the disc is attained at a candidate of one of
three kinds, all enumerated here (vectorised):
  (I) interior points where three distance functions are equal (each sign pattern of the three affine forms);
  (B) points of the unit circle where two distance functions are equal;
  (S) the points +-u_L of the circle (where a single distance function is largest on the circle).
f is evaluated at every candidate in the closed disc and the maximum is returned. Checked against dense sampling in
self_test()."""
import itertools, math
import numpy as np

def lines(P, tol=1e-12):
    P = np.asarray(P, float); n = len(P)
    I, J = np.triu_indices(n, 1)
    D = P[J] - P[I]; nd = np.hypot(D[:, 0], D[:, 1])
    ok = nd > tol
    if not ok.any(): return None, None
    D, I = D[ok], I[ok]; nd = nd[ok]
    U = np.stack([-D[:, 1], D[:, 0]], 1) / nd[:, None]
    m = np.einsum('ij,ij->i', U, P[I])
    return U, m

def _f(X, U, m):
    return np.min(np.abs(X @ U.T - m[None, :]), axis=1)

def rho(P, return_point=False):
    U, m = lines(P)
    if U is None: return math.inf
    L = len(m); cands = [U, -U]
    # (B) circle points equidistant from two lines
    if L >= 2:
        I, J = np.triu_indices(L, 1)
        for s in (1.0, -1.0):
            W = U[I] - s * U[J]; c = m[I] - s * m[J]
            w2 = np.einsum('ij,ij->i', W, W); ok = w2 > 1e-24
            W, c, w2 = W[ok], c[ok], w2[ok]
            h = 1 - c * c / w2; ok = h >= 0
            W, c, w2, h = W[ok], c[ok], w2[ok], np.sqrt(h[ok])
            base = W * (c / w2)[:, None]; perp = np.stack([-W[:, 1], W[:, 0]], 1) / np.sqrt(w2)[:, None]
            cands += [base + h[:, None] * perp, base - h[:, None] * perp]
    # (I) interior points equidistant from three lines
    if L >= 3:
        T = np.array(list(itertools.combinations(range(L), 3)))
        for sj in (1.0, -1.0):
            for sk in (1.0, -1.0):
                A = np.empty((len(T), 3, 3)); b = np.empty((len(T), 3))
                A[:, 0, :2] = U[T[:, 0]]; b[:, 0] = m[T[:, 0]]
                A[:, 1, :2] = sj * U[T[:, 1]]; b[:, 1] = sj * m[T[:, 1]]
                A[:, 2, :2] = sk * U[T[:, 2]]; b[:, 2] = sk * m[T[:, 2]]
                A[:, :, 2] = -1.0
                det = np.linalg.det(A); ok = np.abs(det) > 1e-12
                if ok.any():
                    sol = np.linalg.solve(A[ok], b[ok][..., None])[..., 0]
                    X = sol[:, :2]; X = X[np.einsum('ij,ij->i', X, X) <= 1 + 1e-12]
                    cands.append(X)
    X = np.vstack(cands)
    X = X[np.einsum('ij,ij->i', X, X) <= 1 + 1e-9]
    v = _f(X, U, m); k = int(np.argmax(v))
    return (float(v[k]), X[k]) if return_point else float(v[k])

def self_test(trials=200, seed=1):
    rng = np.random.default_rng(seed); worst = 0.0
    th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    C = np.stack([np.cos(th), np.sin(th)], 1)
    g = np.linspace(-1, 1, 161); G = np.array([(x, y) for x in g for y in g if x * x + y * y <= 1])
    S = np.vstack([C, G])
    for t in range(trials):
        n = rng.integers(3, 8)
        P = rng.uniform(-1, 1, (n, 2)) * rng.uniform(0.02, 1)
        P = P / np.maximum(1, np.hypot(P[:, 0], P[:, 1]))[:, None]
        r = rho(P); U, m = lines(P); s = _f(S, U, m).max()
        assert s <= r + 1e-9, (P, r, s)
        worst = max(worst, r - s)
    return worst

if __name__ == '__main__':
    print('self-test: sampled max never exceeds rho; largest gap sampled vs exact = %.2e' % self_test())
    h = 1 / math.sqrt(10 + 4 * math.sqrt(2)); print('square', rho([(h, h), (-h, h), (h, -h), (-h, -h)]), h)
    r = 1 / math.sqrt(14 + 4 * math.sqrt(3))
    hexa = [(r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for k in range(6)]
    print('hexagon', rho(hexa), r / 2)
    tri = [(math.cos(2 * k * math.pi / 3), math.sin(2 * k * math.pi / 3)) for k in range(3)]
    print('inscribed triangle', rho(tri))
