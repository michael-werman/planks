#!/usr/bin/env python3
"""FLOATING POINT. rho(P) = max_{x in closed unit disc} min_L dist(x, L), L over the lines spanned by P.

Method. f(x) = min_L |<u_L,x> - m_L| is 1-Lipschitz and its maximum is attained at a candidate of one of three kinds
(as in ../d2_small_n/rho2.py): (I) interior point equidistant from three lines, (B) circle point equidistant from two
lines, (S) a point +-u_L. A grid of spacing h over the disc gives M = max f(grid). A maximiser x* lies within h/sqrt2 of
some grid point g with f(g) >= M - h/sqrt2 (Lipschitz), and the lines active at x* are at distance rho <= M + h/sqrt2
from x*, hence within M + sqrt2*h of g. So it suffices to enumerate the candidates formed by the lines within that
radius of each such g, evaluate f at them against ALL lines, and take the max. Exact up to rounding, given h > 0.
"""
import itertools, math
import numpy as np

def lines(P, tol=1e-12):
    P = np.asarray(P, float); n = len(P)
    I, J = np.triu_indices(n, 1)
    D = P[J] - P[I]; nd = np.hypot(D[:, 0], D[:, 1]); ok = nd > tol
    D, I, nd = D[ok], I[ok], nd[ok]
    U = np.stack([-D[:, 1], D[:, 0]], 1) / nd[:, None]
    m = np.einsum('ij,ij->i', U, P[I])
    return U, m

def f_eval(X, U, m, chunk=200000):
    out = np.empty(len(X))
    for a in range(0, len(X), chunk):
        out[a:a+chunk] = np.min(np.abs(X[a:a+chunk] @ U.T - m[None, :]), axis=1)
    return out

def grid(h):
    xs = np.arange(-1, 1 + h / 2, h)
    X, Y = np.meshgrid(xs, xs, indexing='ij'); G = np.stack([X.ravel(), Y.ravel()], 1)
    G = G[np.hypot(G[:, 0], G[:, 1]) <= 1 + h]
    r = np.hypot(G[:, 0], G[:, 1]); out = r > 1; G[out] /= r[out, None]   # project the outer ring onto the circle
    return G

def local_candidates(U, m, idx):
    """candidates (I), (B), (S) from the lines idx."""
    C = []
    k = len(idx)
    for i in idx: C += [U[i], -U[i]]
    for i, j in itertools.combinations(idx, 2):          # (B)
        for s in (1.0, -1.0):
            w = U[i] - s * U[j]; c = m[i] - s * m[j]; w2 = w @ w
            if w2 < 1e-24: continue
            hh = 1 - c * c / w2
            if hh < 0: continue
            base = w * c / w2; perp = np.array([-w[1], w[0]]) / math.sqrt(w2)
            C += [base + math.sqrt(hh) * perp, base - math.sqrt(hh) * perp]
    for i, j, l in itertools.combinations(idx, 3):       # (I)
        for s2 in (1.0, -1.0):
            for s3 in (1.0, -1.0):
                A = np.array([U[i] - s2 * U[j], U[i] - s3 * U[l]]); b = np.array([m[i] - s2 * m[j], m[i] - s3 * m[l]])
                if abs(np.linalg.det(A)) < 1e-14: continue
                x = np.linalg.solve(A, b)
                if x @ x <= 1 + 1e-12: C.append(x)
    return np.array(C)

def rho(P, return_point=False, h0=0.02):
    U, m = lines(P)
    if len(m) == 0: return math.inf
    G = grid(h0); f = f_eval(G, U, m); lo = f.max()
    h = min(h0, max(lo / 2, 1e-4))
    if h < h0: G = grid(h); f = f_eval(G, U, m)
    M = f.max(); sel = np.nonzero(f >= M - h / math.sqrt(2) - 1e-15)[0]
    best, bx = -1.0, None; R = M + math.sqrt(2) * h + 1e-12; seen = set()
    for k in sel:
        g = G[k]
        idx = tuple(np.nonzero(np.abs(U @ g - m) <= R)[0])
        if idx in seen: continue
        seen.add(idx)
        C = local_candidates(U, m, list(idx))
        if len(C) == 0: continue
        r = np.hypot(C[:, 0], C[:, 1]); C = C[r <= 1 + 1e-12]
        fc = f_eval(C, U, m); j = int(np.argmax(fc))
        if fc[j] > best: best, bx = fc[j], C[j]
    best = max(best, M)
    return (best, bx) if return_point else best

if __name__ == '__main__':
    import sys, time
    sys.path.insert(0, '../d2_small_n'); import rho2
    rng = np.random.default_rng(1); worst = 0.0; t0 = time.time()
    for trial in range(60):
        n = rng.integers(3, 9); s = rng.choice([1.0, 0.3, 0.05])
        P = rng.normal(size=(n, 2)); P /= np.maximum(1, np.hypot(P[:, 0], P[:, 1]))[:, None]; P *= s
        a, b = rho(P), rho2.rho(P); worst = max(worst, abs(a - b))
    print(f"self-test vs rho2.py on 60 random sets: max |diff| = {worst:.2e}  ({time.time()-t0:.1f}s)")
    sq = 1 / math.sqrt(10 + 4 * math.sqrt(2)); Psq = sq * np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
    print("square (Remark rem:square):", rho(Psq), "expected h =", sq)
    tri = np.array([[math.cos(t), math.sin(t)] for t in (0, 2*math.pi/3, 4*math.pi/3)]); print("inscribed triangle:", rho(tri))
