#!/usr/bin/env python3
"""FLOATING POINT covering radius of spanned lines in the closed unit disc B, by branch and bound.

rho(P) = max_{x in B} f(x),  f(x) = min_L dist(x, L), L over the lines through two distinct points of P.

Method (rigorous up to floating-point rounding):
 * f is 1-Lipschitz on R^2. For a square cell with centre c and half-diagonal r, f <= f(c) + r on the cell.
 * Lower bounds L come only from points of B (cell centres in B, and radial projections onto the unit circle of
   centres outside B).
 * Coarse cells of side H carry the list of lines within U0 + H/sqrt2 of their centre. For x in the coarse cell, every
   line within U0 of x is in the list, so the restricted minimum equals f(x) whenever it is <= U0, and is >= f(x)
   always. If some point of B has restricted value > U0, then rho > U0: U0 is doubled and everything is redone.
 * Cells meeting B with f(c) + r <= L(1+tol) are discarded (L only grows); the others are split in four.
 * On termination every point of B lies in a discarded cell, so  L <= rho <= L(1+tol).
Returns (L, x_L): the lower bound and a point of B where it is attained.
"""
import math
import numpy as np

SQ2 = math.sqrt(2.0)


def spanned_lines(P, tol=1e-13):
    P = np.asarray(P, float)
    n = len(P)
    I, J = np.triu_indices(n, 1)
    D = P[J] - P[I]
    nd = np.hypot(D[:, 0], D[:, 1])
    ok = nd > tol
    D, I, nd = D[ok], I[ok], nd[ok]
    U = np.stack([-D[:, 1], D[:, 0]], 1) / nd[:, None]
    m = np.einsum('ij,ij->i', U, P[I])
    # canonical sign (u_x > 0, or u_x = 0 and u_y > 0), then remove exact/near duplicates (harmless but costly)
    s = np.where((U[:, 0] < -1e-15) | ((np.abs(U[:, 0]) <= 1e-15) & (U[:, 1] < 0)), -1.0, 1.0)
    U = U * s[:, None]
    m = m * s
    key = np.round(np.stack([U[:, 0], U[:, 1], m], 1) * 1e11)
    _, idx = np.unique(key, axis=0, return_index=True)
    return U[idx], m[idx]


def fmin(X, U, m, chunk=1_000_000):
    if len(U) == 0:
        return np.full(len(X), np.inf)
    out = np.empty(len(X))
    step = max(1, chunk // len(U))
    for a in range(0, len(X), step):
        out[a:a + step] = np.min(np.abs(X[a:a + step] @ U.T - m[None, :]), axis=1)
    return out


def _initial_lower(U, m, g=0.01, ncirc=8192):
    xs = np.arange(-1, 1 + g / 2, g)
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    G = np.stack([X.ravel(), Y.ravel()], 1)
    G = G[np.hypot(G[:, 0], G[:, 1]) <= 1]
    t = np.linspace(0, 2 * math.pi, ncirc, endpoint=False)
    G = np.vstack([G, np.stack([np.cos(t), np.sin(t)], 1)])
    f = fmin(G, U, m)
    k = int(np.argmax(f))
    return f[k], G[k]


def rho_bb(P, tol=0.005, H=None, verbose=False):
    U, m = spanned_lines(P)
    if len(U) == 0:
        return math.inf, None
    L, xL = _initial_lower(U, m)
    U0 = max(3 * L, 1e-9)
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
        for a in range(0, len(CC), step):            # line lists of the coarse cells, in chunks (memory)
            D = np.abs(CC[a:a + step] @ U.T - m[None, :])
            f0[a:a + step] = D.min(axis=1)
            lists += [np.nonzero(row <= rad)[0] for row in D]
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
                fc = fmin(cells, Uc, mc)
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
                    fp = fmin(p, Uc, mc)
                    if fp.max() > U0:
                        ok = False
                        break
                    j = int(np.argmax(fp))
                    if fp[j] > Lc:
                        Lc, xc = fp[j], p[j]
                alive = fc + r > Lc * (1 + tol)
                cells = cells[alive]
                if s < 1e-12:
                    raise RuntimeError('no convergence')
                s /= 2
                if len(cells):
                    q = s / 2
                    cells = np.concatenate([cells + [q, q], cells + [q, -q], cells + [-q, q], cells + [-q, -q]])
            if not ok:
                break
        if ok:
            return Lc, xc
        if verbose:
            print('  U0 too small, doubling', U0)
        U0 *= 2
        L, xL = Lc, xc


if __name__ == '__main__':
    import time
    # self-tests against values stated in paper1/main_short.tex
    sq = 1 / math.sqrt(10 + 4 * math.sqrt(2))
    Psq = sq * np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
    print('square (Remark rem:square), expected', sq, 'got', rho_bb(Psq, tol=1e-4)[0])
    tri = np.array([[math.cos(t), math.sin(t)] for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)])
    print('inscribed triangle, expected 0.5, got', rho_bb(tri, tol=1e-4)[0])
    # inscribed regular n-gons: values quoted in the task (n^2 rho ~ 6.8, 11.9, 16.4, 19.7)
    for n in (8, 16, 32, 64):
        t = 2 * math.pi * np.arange(n) / n
        P = np.stack([np.cos(t), np.sin(t)], 1)
        t0 = time.time()
        r, x = rho_bb(P)
        print(f'inscribed {n}-gon: n^2 rho in [{n*n*r:.4f}, {n*n*r*1.005:.4f}]  ({time.time()-t0:.1f}s)')
