#!/usr/bin/env python3
"""FLOATING POINT. rho(S) = max_{x in B^d} min_i |<x,u_i> - m_i| for the d+1 facet hyperplanes of a simplex S with
vertices in B^d, by batched enumeration of KKT candidates of max t s.t. sigma_i(<x,u_i>-m_i) >= t, |x| <= 1:
 interior points (all d+1 active, sphere inactive): a (d+1)x(d+1) linear system per sign vector;
 sphere points with active set A (|A| = k <= d): by KKT x = U_A^T y, the active equations give G y = sigma t + m_A
 (G = U_A U_A^T), so y = t a + b, and |x| = 1 is a quadratic in t.
The true objective is evaluated at every candidate in the ball and the maximum is returned (missed candidates could
only lower the value; cross-checked against ../generalise/simplex_ball.py and sampling in self_test()).
"""
import itertools, math
import numpy as np

def facets(P):
    n, d = P.shape
    U = np.empty((n, d)); m = np.empty(n)
    for i in range(n):
        Q = np.delete(P, i, axis=0)
        A = Q[1:] - Q[0]
        if d == 3:
            u = np.cross(A[0], A[1])
        elif d == 2:
            u = np.array([-A[0][1], A[0][0]])
        else:
            u = np.linalg.svd(A)[2][-1]
        nu = np.linalg.norm(u)
        if nu < 1e-14:
            return None, None
        u = u / nu
        U[i] = u; m[i] = u @ Q[0]
    return U, m

_PLAN = {}
def _plan(d, full=False):
    """KKT plan; first sign fixed to +1 (sigma -> -sigma symmetry) unless full (needed with a shift)."""
    if (d, full) in _PLAN: return _PLAN[(d, full)]
    n = d + 1
    first = [(1.0,), (-1.0,)] if full else [(1.0,)]
    groups = []
    for k in range(1, d + 1):
        idx, sg = [], []
        for A in itertools.combinations(range(n), k):
            for s in itertools.product([1.0, -1.0], repeat=k - 1):
                for f in first: idx.append(A); sg.append(f + s)
        groups.append((k, np.array(idx), np.array(sg)))
    sig_int = np.array([f + s for f in first for s in itertools.product([1.0, -1.0], repeat=d)])
    _PLAN[(d, full)] = (groups, sig_int)
    return _PLAN[(d, full)]

def rho(P, return_x=False, sphere_only=False):
    P = np.asarray(P, float)
    U, m = facets(P)
    if U is None:
        return (math.inf, None) if return_x else math.inf
    return rho_planes(U, m, return_x, sphere_only)

def rho_planes(U, m, return_x=False, sphere_only=False, shift=None):
    """The same quantity for any d+1 hyperplanes <x,u_i> = m_i (unit u_i), e.g. concurrent ones.
    With shift = r (r_i >= 0): max over x of min_i (|<x,u_i> - m_i| - r_i) instead (same KKT enumeration with the
    equalised constraints sigma_i (<x,u_i> - m_i) - r_i = t)."""
    U = np.asarray(U, float); m = np.asarray(m, float)
    sh = np.zeros(len(m)) if shift is None else np.asarray(shift, float)
    n, d = U.shape
    groups, sig_int = _plan(d, full=shift is not None)
    cands = []
    # interior candidates
    M = np.zeros((len(sig_int), n, n)); rhs = sig_int * m[None, :] + sh[None, :]
    M[:, :, :d] = sig_int[:, :, None] * U[None, :, :]; M[:, :, d] = -1.0
    ok = np.abs(np.linalg.det(M)) > 1e-12
    if ok.any() and not sphere_only:
        sol = np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0]
        cands.append(sol[:, :d])
    # sphere candidates
    for k, idx, sg in groups:
        UA = U[idx]                                  # (B, k, d)
        G = UA @ np.transpose(UA, (0, 2, 1))         # (B, k, k)
        good = np.abs(np.linalg.det(G)) > 1e-12
        if not good.any(): continue
        UA, G, sgk, mA = UA[good], G[good], sg[good], m[idx[good]] + sg[good] * sh[idx[good]]
        a = np.linalg.solve(G, sgk[..., None])[..., 0]
        b = np.linalg.solve(G, mA[..., None])[..., 0]
        Ga = np.einsum('bij,bj->bi', G, a); Gb = np.einsum('bij,bj->bi', G, b)
        qa = np.einsum('bi,bi->b', a, Ga); qb = np.einsum('bi,bi->b', a, Gb); qc = np.einsum('bi,bi->b', b, Gb) - 1.0
        disc = qb * qb - qa * qc
        r = disc >= 0
        if not r.any(): continue
        sq = np.sqrt(disc[r])
        for sgn in (1.0, -1.0):
            t = (-qb[r] + sgn * sq) / qa[r]
            y = t[:, None] * a[r] + b[r]
            cands.append(np.einsum('bi,bij->bj', y, UA[r]))
    X = np.concatenate(cands, axis=0)
    X = X[np.einsum('bi,bi->b', X, X) <= 1 + 1e-10]
    vals = np.min(np.abs(X @ U.T - m[None, :]) - sh[None, :], axis=1)
    j = int(np.argmax(vals))
    return (float(vals[j]), X[j]) if return_x else float(vals[j])

def self_test(trials=300, seed=1):
    rng = np.random.default_rng(seed)
    worst = 0.0
    for d in (2, 3):
        for _ in range(trials):
            P = rng.normal(size=(d + 1, d)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None] * rng.uniform(1, 3)
            r = rho(P)
            Y = rng.normal(size=(20000, d)); Y /= np.linalg.norm(Y, axis=1)[:, None]
            Y *= rng.uniform(0, 1, size=(20000, 1)) ** (1 / d)
            Y = np.vstack([Y, Y / np.linalg.norm(Y, axis=1)[:, None]])
            U, m = facets(P)
            samp = np.max(np.min(np.abs(Y @ U.T - m), axis=1))
            assert samp <= r + 1e-9, (d, samp, r)
            worst = max(worst, r - samp)
    return worst

if __name__ == '__main__':
    import time, sys
    sys.path.insert(0, '../generalise')
    from simplex_ball import rho as _rho_old, facets as _fac_old
    rho_old = lambda P: _rho_old(*_fac_old(P))
    rng = np.random.default_rng(0); mx = 0
    for _ in range(200):
        P = rng.normal(size=(4, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
        mx = max(mx, abs(rho(P) - rho_old(P)))
    print('max |new - old| over 200 random d=3 simplices:', mx)
    print('sampling never exceeds rho; max gap rho - sample (should be small):', self_test())
    P = rng.normal(size=(4, 3)); t0 = time.time()
    for _ in range(2000): rho(P)
    print('time per evaluation (d=3): %.1f us' % ((time.time() - t0) / 2000 * 1e6))
