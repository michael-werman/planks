#!/usr/bin/env python3
"""FLOATING POINT toolkit for the d = 3 simplex problem (exploration only, nothing here is a proof).
rho_planes: KKT enumeration copied from ../simplex_d3/rho_fast.py (same algorithm, sphere-only option).
bang_beta(U) = max_xi |sum xi_i u_i| = max_{|v|=1} sum |<u_i,v>| (Bang's lemma gives rho >= 1/beta).
circle_value(U, m, n): max over the great circle S^2 cap n^perp of min_i |<x,u_i> - m_i| (exact candidate enumeration).
"""
import itertools, math, sys, os
import numpy as np
S = math.sin(math.pi / 8)

def facets(P):
    P = np.asarray(P, float)
    U = np.empty((4, 3)); m = np.empty(4)
    for i in range(4):
        Q = np.delete(P, i, axis=0)
        u = np.cross(Q[1] - Q[0], Q[2] - Q[0]); nu = np.linalg.norm(u)
        if nu < 1e-14: return None, None
        u = u / nu
        U[i] = u; m[i] = u @ Q[0]
    return U, m

def _plan(full=False):
    n, d = 4, 3
    first = [(1.0,), (-1.0,)] if full else [(1.0,)]
    groups = []
    for k in range(1, d + 1):
        idx, sg = [], []
        for A in itertools.combinations(range(n), k):
            for s in itertools.product([1.0, -1.0], repeat=k - 1):
                for f in first: idx.append(A); sg.append(f + s)
        groups.append((k, np.array(idx), np.array(sg)))
    sig_int = np.array([f + s for f in first for s in itertools.product([1.0, -1.0], repeat=d)])
    return groups, sig_int
_PL = {False: _plan(False), True: _plan(True)}

def rho_planes(U, m, return_x=False, sphere_only=False, shift=None):
    U = np.asarray(U, float); m = np.asarray(m, float)
    sh = np.zeros(len(m)) if shift is None else np.asarray(shift, float)
    n, d = U.shape
    groups, sig_int = _PL[shift is not None]
    cands = []
    if not sphere_only:
        M = np.zeros((len(sig_int), n, n)); rhs = sig_int * m[None, :] + sh[None, :]
        M[:, :, :d] = sig_int[:, :, None] * U[None, :, :]; M[:, :, d] = -1.0
        ok = np.abs(np.linalg.det(M)) > 1e-12
        if ok.any():
            sol = np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0]
            cands.append(sol[:, :d])
    for k, idx, sg in groups:
        UA = U[idx]
        G = UA @ np.transpose(UA, (0, 2, 1))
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

SIGNS4 = np.array([(1.0,) + s for s in itertools.product([1.0, -1.0], repeat=3)])
def bang_beta(U, return_v=False):
    W = SIGNS4 @ U
    nr = np.linalg.norm(W, axis=1); j = int(np.argmax(nr))
    return (float(nr[j]), W[j] / nr[j]) if return_v else float(nr[j])

def circle_value(U, m, n, return_x=False):
    """max over x in S^2, x perp n, of min_i |<x,u_i> - m_i|; exact up to rounding (finite candidate set)."""
    n = np.asarray(n, float); n = n / np.linalg.norm(n)
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - (a @ n) * n; e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
    A = U @ e1; B = U @ e2                     # <x,u_i> = A_i cos t + B_i sin t
    th = list(np.arctan2(B, A)); th += [t + math.pi for t in th]
    for i in range(4):
        for j in range(i + 1, 4):
            for sg in (1.0, -1.0):
                a_, b_, c_ = A[i] - sg * A[j], B[i] - sg * B[j], m[i] - sg * m[j]
                R = math.hypot(a_, b_)
                if R < 1e-15 or abs(c_) > R: continue
                ph = math.atan2(b_, a_); dd = math.acos(c_ / R)
                th += [ph + dd, ph - dd]
    th = np.array(th)
    X = np.outer(np.cos(th), e1) + np.outer(np.sin(th), e2)
    vals = np.min(np.abs(X @ U.T - m[None, :]), axis=1)
    j = int(np.argmax(vals))
    return (float(vals[j]), X[j]) if return_x else float(vals[j])

def to_ball(z):
    P = np.asarray(z, float).reshape(4, 3)
    return P / np.maximum(1, np.linalg.norm(P, axis=1))[:, None]

def g2_slack(U, m):
    """(G2') slack of Lemma G / lem:caps (max over labelings of min over windows); from ../simplex_d3/g2fast.py."""
    global _g2
    try: _g2
    except NameError:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'simplex_d3'))
        import g2fast as _g2
    return _g2.slack(U, m)
