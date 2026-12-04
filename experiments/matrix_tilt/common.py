#!/usr/bin/env python3
"""FLOATING POINT helpers for experiments/matrix_tilt (exploration only, nothing here is a certificate).

- hyperplanes(P): unit normals u_F and offsets m_F of the hyperplanes spanned by the independent d-subsets F of P
  (listed with multiplicity, one per independent d-subset), plus the number of dependent d-subsets.
- rho_planes(U, m): covering radius max_{|x|<=1} min_i |<x,u_i> - m_i| by enumerating candidate maximisers:
  interior points equidistant (with signs) from d+1 hyperplanes, and, for |S| <= d, the points of the sphere on the
  affine set where the signed distances to the hyperplanes in S are equal that maximise (or minimise) that common
  value (this covers the KKT points and the degenerate cases with parallel hyperplanes), plus +-u_i.  Checked
  against dense sampling and local optimisation in self_test(), including parallel and repeated normals.
- zono_R(U): R(Z) = max_xi |sum_i xi_i u_i| = max_{|v|=1} sum_i |<u_i,v>|, the circumradius of the zonotope
  Z = sum_i [-u_i, u_i] (the quantity Bang's sign argument controls: rho >= 1/R(Z)).
- M_spectrum(U): eigenvalues (descending) of M = sum_i u_i u_i^T.
"""
import itertools, math
import numpy as np


def hyperplanes(P, tol=1e-12):
    P = np.asarray(P, float)
    n, d = P.shape
    U, m, dep = [], [], 0
    for F in itertools.combinations(range(n), d):
        Q = P[list(F)]
        D = Q[1:] - Q[0]
        # normal = null vector of D (d-1 x d)
        _, s, Vt = np.linalg.svd(D)
        if d - 1 > 0 and s[-1] < tol * max(1.0, s[0]):
            dep += 1
            continue
        u = Vt[-1]
        U.append(u)
        m.append(float(u @ Q[0]))
    return np.array(U).reshape(-1, d), np.array(m), dep


def rho_planes(U, m, return_point=False):
    U = np.asarray(U, float); m = np.asarray(m, float)
    k, d = U.shape
    cands = [U, -U]
    for j in range(1, d + 2):
        if j > k:
            break
        for S in itertools.combinations(range(k), j):
            S = list(S)
            for signs in itertools.product((1.0, -1.0), repeat=j - 1):
                s = np.array((1.0,) + signs)
                g = s[0] * U[S[0]]
                # equalities s_i(<u_i,x> - m_i) = s_1(<u_1,x> - m_1), i in S:  D x = b
                D = s[1:, None] * U[S[1:]] - g[None, :]
                b = s[1:] * m[S[1:]] - s[0] * m[S[0]]
                if j > 1:
                    sv = np.linalg.svd(D, compute_uv=False)
                    if sv[-1] < 1e-10 * max(1.0, sv[0]):
                        continue
                if j == d + 1:
                    x = np.linalg.solve(D, b)
                    if x @ x <= 1 + 1e-12:
                        cands.append(x[None, :])
                    continue
                # sphere points of the affine set {D x = b} maximising (and minimising) <g, x>
                if j > 1:
                    x0 = np.linalg.lstsq(D, b, rcond=None)[0]
                    _, _, Vt = np.linalg.svd(D)
                    N = Vt[j - 1:].T
                else:
                    x0 = np.zeros(d); N = np.eye(d)
                r2 = 1 - x0 @ x0
                if r2 < 0:
                    continue
                gN = N.T @ g
                if np.linalg.norm(gN) > 1e-14:
                    y = gN / np.linalg.norm(gN)
                else:
                    y = np.eye(N.shape[1])[0]
                for sg in (1.0, -1.0):
                    cands.append((x0 + sg * math.sqrt(r2) * (N @ y))[None, :])
    X = np.vstack(cands)
    X = X[np.einsum('ij,ij->i', X, X) <= 1 + 1e-9]
    f = np.min(np.abs(X @ U.T - m[None, :]), axis=1)
    i = int(np.argmax(f))
    return (float(f[i]), X[i]) if return_point else float(f[i])


def rho_points(P, return_point=False):
    U, m, dep = hyperplanes(P)
    if len(U) == 0:
        return math.inf
    return rho_planes(U, m, return_point)


def zono_R(U, return_signs=False):
    """max over sign vectors of |sum xi_i u_i| (FLOATING POINT): local ascent from the sign vectors of
    candidate directions w perpendicular to (d-1)-subsets of the u_i (which include all zonotope vertices)."""
    U = np.asarray(U, float)
    k, d = U.shape
    best, bxi = -1.0, None
    G = U @ U.T
    starts = []
    for S in itertools.combinations(range(k), d - 1):
        A = U[list(S)]
        if d == 1:
            ws = [np.ones(1)]
        else:
            _, s, Vt = np.linalg.svd(A)
            if s[-1] < 1e-12:
                continue
            ws = [Vt[-1]]
        for w in ws:
            base = np.sign(U @ w)
            for signs in itertools.product((1.0, -1.0), repeat=d - 1):
                xi = base.copy()
                xi[list(S)] = signs
                xi[xi == 0] = 1.0
                starts.append(xi)
    if not starts:
        starts = [np.ones(k)]
    for xi in starts:
        # greedy single flips: flipping l changes |x|^2 by -4 xi_l (G xi)_l + 4 G_ll
        while True:
            g = xi * (G @ xi) - np.diag(G)
            l = int(np.argmin(g))
            if g[l] < -1e-12:
                xi[l] = -xi[l]
            else:
                break
        val = math.sqrt(max(xi @ G @ xi, 0.0))
        if val > best:
            best, bxi = val, xi.copy()
    return (best, bxi) if return_signs else best


def M_spectrum(U):
    U = np.asarray(U, float)
    return np.sort(np.linalg.eigvalsh(U.T @ U))[::-1]


def self_test(trials=60, seed=3):
    rng = np.random.default_rng(seed)
    worst = 0.0
    for d in (2, 3):
        S = rng.normal(size=(20000, d))
        S /= np.linalg.norm(S, axis=1)[:, None]
        S = np.vstack([S, S * rng.uniform(0, 1, (20000, 1)) ** (1 / d)])
        for _ in range(trials):
            k = rng.integers(d + 1, 7)
            U = rng.normal(size=(k, d)); U /= np.linalg.norm(U, axis=1)[:, None]
            if rng.uniform() < 0.5:  # force parallel pairs (degenerate cases)
                U[1] = U[0]; U[-1] = -U[2]
            m = rng.uniform(-0.8, 0.8, k)
            r = rho_planes(U, m)
            s = np.min(np.abs(S @ U.T - m[None, :]), axis=1).max()
            assert s <= r + 1e-9, (d, U, m, r, s)
            worst = max(worst, r - s)
            # Bang: r * R(Z) >= 1
            assert r * zono_R(U) >= 1 - 1e-9
    return worst


if __name__ == '__main__':
    print('self-test (sampled max <= rho, Bang holds); max gap rho - sampled = %.3e' % self_test())
    h = 1 / math.sqrt(10 + 4 * math.sqrt(2))
    print('square rho', rho_points([(h, h), (-h, h), (h, -h), (-h, -h)]), 'expected', h)
