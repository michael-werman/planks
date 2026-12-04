#!/usr/bin/env python3
"""Two-pencil functionals of NOTES.md (all FLOATING POINT; nothing here is a certificate).

  Phi(c1, c2; D1, D2) = max_{x in B} min( |x-c1| sin ph_1(x), |x-c2| sin ph_2(x), dist(x, l12) )
                      = covering radius in B of the line family  Lambda_1 u Lambda_2 u {l12},
    Lambda_j = lines through c_j with directions in D_j (mod pi), l12 = line through c1, c2.
  Psi(c1, c2; a1, a2) = max_{x in B} min_j a_j |x - c_j|,   a_j = sin(G_j/2), G_j = largest gap of D_j.

rho_lines() is the branch and bound of ../near_pencil/rho_bb.py (same method, same guarantee up to rounding:
returns L attained at a point of B with L <= covering radius <= (1+tol) L), applied to an explicit list of lines
instead of the spanned lines of a point set. psi() maximises over the boundary circle and the Apollonius curve
{a1|x-c1| = a2|x-c2|} by sampling plus local refinement.
"""
import math
import sys
import os
import numpy as np

sys.dont_write_bytecode = True  # do not leave __pycache__ in ../near_pencil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'near_pencil'))
import rho_bb as RB  # noqa: E402  (read-only use of the near_pencil routine)

SQ2 = math.sqrt(2.0)


# ---------------------------------------------------------------- direction sets
def gaps(D):
    """D: array of directions (radians, any reals) -> sorted reps in [0,pi), gaps (cyclic, sum pi)."""
    s = np.unique(np.mod(np.asarray(D, float), math.pi))
    g = np.diff(np.concatenate([s, [s[0] + math.pi]]))
    return s, g


def largest_gap(D):
    return float(gaps(D)[1].max())


def phase(theta, D):
    """angular distance mod pi from directions theta (array) to the finite set D."""
    s, _ = gaps(D)
    t = np.mod(np.asarray(theta, float), math.pi)
    k = np.searchsorted(s, t)
    lo = s[(k - 1) % len(s)]
    hi = s[k % len(s)]
    d1 = np.mod(t - lo, math.pi)
    d2 = np.mod(hi - t, math.pi)
    return np.minimum(d1, d2)


def h_lambda(D, lam):
    """covering radius in R/piZ of M_lam(D) = {psi : dist(psi, D) >= lam G/2}. Exact formula: M_lam is the union over
    gaps g >= lam G of the closed arcs of half-length (g - lam G)/2 about the gap midpoints; the covering radius of a
    union of arcs is half the largest complementary arc."""
    s, g = gaps(D)
    G = g.max()
    w = lam * G / 2
    keep = g >= lam * G - 1e-15
    mids = s[keep] + g[keep] / 2
    half = (g[keep] - lam * G) / 2
    order = np.argsort(np.mod(mids, math.pi))
    mids, half = np.mod(mids, math.pi)[order], half[order]
    if len(mids) == 1:
        return (math.pi - 2 * half[0]) / 2
    nxt = np.roll(mids, -1); nxt[-1] += math.pi
    hole = (nxt - np.roll(half, -1)) - (mids + half)
    return float(max(hole.max(), 0.0) / 2)


def equally_spaced(N, rot=0.0):
    return rot + math.pi * np.arange(N) / N


def additive_directions(m):
    """spanned directions of the paper's additive cluster with the two-AP basis (../near_pencil/families.py):
    exactly the N = a(m-a+1) directions pi j/N (proved in ../near_pencil/NOTES.md, O2)."""
    a = (m + 1) // 2
    N = a * (m - a + 1)
    return equally_spaced(N), N


# ---------------------------------------------------------------- lines and covering radius
def pencil_lines(c, D):
    D = np.mod(np.asarray(D, float), math.pi)
    U = np.stack([-np.sin(D), np.cos(D)], 1)
    m = U @ np.asarray(c, float)
    return U, m


def line_through(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    v = q - p
    u = np.array([-v[1], v[0]]) / np.hypot(*v)
    return u[None, :], np.array([u @ p])


def rho_lines(U, m, tol=0.005, H=None):
    """branch and bound of rho_bb.rho_bb with explicit lines (U unit normals, m offsets)."""
    L, xL = RB._initial_lower(U, m)
    U0 = max(3 * L, 1e-12)
    K = len(U)
    if H is None:
        H = 1 / 16 if K < 3000 else 1 / 32
    while True:
        Lc, xc = L, xL
        ok = True
        ng = int(math.ceil(2 / H))
        cs = -1 + H * (np.arange(ng) + 0.5)
        CX, CY = np.meshgrid(cs, cs, indexing='ij')
        CC = np.stack([CX.ravel(), CY.ravel()], 1)
        CC = CC[np.hypot(CC[:, 0], CC[:, 1]) <= 1 + H / SQ2 + 1e-12]
        rad = U0 + H / SQ2
        lists, f0 = [], np.empty(len(CC))
        step = max(1, 2_000_000 // K)
        for a in range(0, len(CC), step):
            Dm = np.abs(CC[a:a + step] @ U.T - m[None, :])
            f0[a:a + step] = Dm.min(axis=1)
            lists += [np.nonzero(row <= rad)[0] for row in Dm]
        order = np.argsort(-f0)
        for ci in order:
            idx = lists[ci]
            Uc, mc = U[idx], m[idx]
            cells = CC[ci][None, :]
            s = H
            while len(cells):
                r = s / SQ2
                rr = np.hypot(cells[:, 0], cells[:, 1])
                keep = rr <= 1 + r + 1e-15
                cells, rr = cells[keep], rr[keep]
                if not len(cells):
                    break
                fc = RB.fmin(cells, Uc, mc)
                inB = rr <= 1
                if inB.any():
                    fb = fc[inB]
                    if fb.max() > U0:
                        ok = False
                        break
                    j = int(np.argmax(fb))
                    if fb[j] > Lc:
                        Lc, xc = fb[j], cells[inB][j]
                out = ~inB
                if out.any():
                    p = cells[out] / rr[out, None]
                    fp = RB.fmin(p, Uc, mc)
                    if fp.max() > U0:
                        ok = False
                        break
                    j = int(np.argmax(fp))
                    if fp[j] > Lc:
                        Lc, xc = fp[j], p[j]
                alive = fc + r > Lc * (1 + tol)
                cells = cells[alive]
                if s < 1e-13:
                    raise RuntimeError('no convergence')
                s /= 2
                if len(cells):
                    q = s / 2
                    cells = np.concatenate([cells + [q, q], cells + [q, -q], cells + [-q, q], cells + [-q, -q]])
            if not ok:
                break
        if ok:
            return Lc, xc
        U0 *= 2
        L, xL = Lc, xc


def phi(c1, c2, D1, D2, tol=0.005, with_l12=True):
    U1, m1 = pencil_lines(c1, D1)
    U2, m2 = pencil_lines(c2, D2)
    parts_U, parts_m = [U1, U2], [m1, m2]
    if with_l12:
        U3, m3 = line_through(c1, c2)
        parts_U.append(U3); parts_m.append(m3)
    return rho_lines(np.vstack(parts_U), np.concatenate(parts_m), tol=tol)


def value(x, c1, c2, D1, D2):
    """the function whose max over B is Phi, at points x (k,2)."""
    x = np.atleast_2d(x)
    out = []
    for c, D in ((c1, D1), (c2, D2)):
        v = x - np.asarray(c, float)
        out.append(np.hypot(v[:, 0], v[:, 1]) * np.sin(phase(np.arctan2(v[:, 1], v[:, 0]), D)))
    U3, m3 = line_through(c1, c2)
    out.append(np.abs(x @ U3[0] - m3[0]))
    return np.minimum.reduce(out)


# ---------------------------------------------------------------- Psi
def _wmin(X, c1, c2, a1, a2):
    return np.minimum(a1 * np.hypot(*(X - c1).T), a2 * np.hypot(*(X - c2).T))


def psi(c1, c2, a1, a2, nsamp=200000):
    """max_{x in B} min(a1|x-c1|, a2|x-c2|). The max lies on the unit circle or on the Apollonius curve
    a1|x-c1| = a2|x-c2| (off that curve the min is a convex function). Sampling + golden refinement."""
    c1, c2 = np.asarray(c1, float), np.asarray(c2, float)
    t = np.linspace(0, 2 * math.pi, nsamp, endpoint=False)
    S = np.stack([np.cos(t), np.sin(t)], 1)
    w = _wmin(S, c1, c2, a1, a2)
    k = int(np.argmax(w))
    best, xb = w[k], S[k]
    # refine on the circle
    lo, hi = t[k] - 2 * math.pi / nsamp, t[k] + 2 * math.pi / nsamp
    for _ in range(80):
        m1_, m2_ = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        f1 = _wmin(np.array([[math.cos(m1_), math.sin(m1_)]]), c1, c2, a1, a2)[0]
        f2 = _wmin(np.array([[math.cos(m2_), math.sin(m2_)]]), c1, c2, a1, a2)[0]
        if f1 < f2:
            lo = m1_
        else:
            hi = m2_
    xr = np.array([math.cos(lo), math.sin(lo)])
    fr = _wmin(xr[None], c1, c2, a1, a2)[0]
    if fr > best:
        best, xb = fr, xr
    # Apollonius curve: points x with a1|x-c1| = a2|x-c2|, parametrised by direction from c1 and solved radially
    th = np.linspace(0, 2 * math.pi, nsamp, endpoint=False)
    e = np.stack([np.cos(th), np.sin(th)], 1)
    dvec = c2 - c1
    # a1^2 s^2 = a2^2 |s e - d|^2  ->  (a2^2 - a1^2) s^2 - 2 a2^2 s <e,d> + a2^2 |d|^2 = 0
    A = a2 ** 2 - a1 ** 2
    Bq = -2 * a2 ** 2 * (e @ dvec)
    Cq = a2 ** 2 * (dvec @ dvec)
    for sgn in (1, -1):
        if abs(A) < 1e-300:
            s = np.where(np.abs(Bq) > 0, -Cq / Bq, -1.0)
        else:
            disc = Bq ** 2 - 4 * A * Cq
            ok = disc >= 0
            s = np.full(len(th), -1.0)
            s[ok] = (-Bq[ok] + sgn * np.sqrt(disc[ok])) / (2 * A)
        X = c1 + s[:, None] * e
        ok = (s > 0) & (np.hypot(X[:, 0], X[:, 1]) <= 1)
        if ok.any():
            v = a1 * s[ok]
            j = int(np.argmax(v))
            if v[j] > best:
                best, xb = v[j], X[ok][j]
    return float(best), xb


def R2(c1, c2):
    return psi(c1, c2, 1.0, 1.0)[0]


if __name__ == '__main__':
    # self-checks
    c1, c2 = np.array([-0.5, 0.0]), np.array([0.5, 0.0])
    print('R2(+-0.5 e1) =', R2(c1, c2), ' expected sqrt(1.25) =', math.sqrt(1.25))
    D = equally_spaced(10)
    print('h_lambda equally spaced N=10, lam=.7:', h_lambda(D, 0.7), ' expected', 0.7 * math.pi / 20)
    # Phi for a single line family equals rho of the point set when r -> 0? compare against rho_bb on points
    import importlib.util
    spec = importlib.util.spec_from_file_location('families', os.path.join(os.path.dirname(RB.__file__), 'families.py'))
    F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
    for m in (8, 16):
        P = F.tiny_clusters(2 * m, 2, 1e-9, [(-0.5, 0), (0.5, 0)])
        L, _ = RB.rho_bb(P, tol=1e-3)
        D1, N = additive_directions(m)
        Lp, xp = phi(c1, c2, D1, D1, tol=1e-3)
        print(f'm={m}: rho_bb(points) n^2 L = {(2*m)**2*L:.5f}   Phi(lines) n^2 L = {(2*m)**2*Lp:.5f}  at {xp}')
