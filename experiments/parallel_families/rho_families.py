#!/usr/bin/env python3
"""FLOATING POINT exploration (not a certificate).

rho(P) = max_{x in B} min_L dist(x, L), L over the lines spanned by the point set P in the closed unit disc B.
Question: do natural "parallel-rich" families of point sets have rho below the near-central barrier
sin(pi/(2N)), N = binom(n,2) (Paper I, Corollary barrier(a)), i.e. ratio r = rho / sin(pi/(2N)) < 1?
For comparison: Bang's bound gives rho >= 1/N, i.e. r >~ 2/pi = 0.637; Theorem A (d=2) gives liminf n^2 rho >= 32/15;
the bases construction gives limsup n^2 lambda_2(n) <= 9 pi/7 = 4.04 (r -> about 1.29).

Method for rho. f(x) = min_L dist(x, L) is 1-Lipschitz. On a square grid of spacing h covering [-1-h,1+h]^2 let
m = max of f over grid points within h/sqrt2 of B. Then rho <= m + h/sqrt2 (floating point), and if h < sqrt2 * rho, the
cell (of the line arrangement) containing a maximiser x* contains every grid point within h/sqrt2 of x* (the open disc of
radius rho about x* meets no line). So it suffices to solve, for every grid point g with f(g) >= m - h/sqrt2, the LP
    max t  s.t.  s_L (a_L.x - c_L) >= t  (s_L = sign at g),  x in Q
over the cell of g, with Q the circumscribed / inscribed regular 2048-gon (upper / lower value). Cells are deduplicated
by sign vector. h is chosen as min(0.9 * (lower bound from a coarse pass), 0.02).
"""
import sys, math, itertools, time
import numpy as np
from scipy.optimize import linprog

NPOLY = 2048
ANG = 2 * np.pi * np.arange(NPOLY) / NPOLY
POLY_A = np.stack([np.cos(ANG), np.sin(ANG)], 1)           # Q = {x : POLY_A x <= rhs}

def lines_of(P, tol=1e-12):
    """distinct lines a.x = c (|a| = 1, canonical sign) spanned by P."""
    out = []
    for i, j in itertools.combinations(range(len(P)), 2):
        d = P[j] - P[i]; nrm = np.hypot(*d)
        a = np.array([-d[1], d[0]]) / nrm
        if a[0] < -tol or (abs(a[0]) <= tol and a[1] < 0): a = -a
        c = a @ P[i]
        out.append((a[0], a[1], c))
    L = np.array(out)
    # deduplicate coincident lines (collinear triples)
    L = L[np.lexsort((L[:, 2], L[:, 1], L[:, 0]))]
    keep = [0]
    for k in range(1, len(L)):
        if np.max(np.abs(L[k] - L[keep[-1]])) > 1e-9: keep.append(k)
    return L[keep]

def fmin_grid(L, h):
    xs = np.arange(-1 - h, 1 + h + h / 2, h)
    X, Y = np.meshgrid(xs, xs, indexing='ij'); X = X.ravel(); Y = Y.ravel()
    keep = np.hypot(X, Y) <= 1 + h / math.sqrt(2)
    X = X[keep]; Y = Y[keep]
    f = np.full(X.shape, np.inf)
    for k0 in range(0, len(L), 64):
        Lk = L[k0:k0 + 64]
        D = np.abs(np.outer(X, Lk[:, 0]) + np.outer(Y, Lk[:, 1]) - Lk[:, 2])
        f = np.minimum(f, D.min(1))
    return X, Y, f

def cell_lp(L, g, outer):
    s = np.sign(L[:, 0] * g[0] + L[:, 1] * g[1] - L[:, 2]); s[s == 0] = 1
    # variables (x, y, t); maximise t: minimise -t
    A1 = np.column_stack([-s * L[:, 0], -s * L[:, 1], np.ones(len(L))]); b1 = -s * L[:, 2]
    rhs = 1.0 / math.cos(math.pi / NPOLY) if outer else 1.0
    A2 = np.column_stack([POLY_A, np.zeros(NPOLY)]); b2 = np.full(NPOLY, rhs)
    if not outer:  # inscribed polygon with vertices on the circle: support value cos(pi/NPOLY)
        b2 = np.full(NPOLY, math.cos(math.pi / NPOLY))
    r = linprog([0, 0, -1], A_ub=np.vstack([A1, A2]), b_ub=np.concatenate([b1, b2]),
                bounds=[(None, None), (None, None), (0, None)], method='highs')
    return -r.fun if r.status == 0 else 0.0, tuple(s.astype(int))

def rho(P):
    L = lines_of(np.asarray(P, float))
    X, Y, f = fmin_grid(L, 0.02)
    lo = f[np.hypot(X, Y) <= 1].max()
    h = min(0.9 * lo, 0.02)
    X, Y, f = fmin_grid(L, h)
    m = f.max(); cand = np.nonzero(f >= m - h / math.sqrt(2))[0]
    best_in = best_out = 0.0; seen = set()
    for k in cand[np.argsort(-f[cand])]:
        g = (X[k], Y[k])
        s = np.sign(L[:, 0] * g[0] + L[:, 1] * g[1] - L[:, 2]); key = s.tobytes()
        if key in seen: continue
        seen.add(key)
        vi, _ = cell_lp(L, g, outer=False); vo, _ = cell_lp(L, g, outer=True)
        best_in = max(best_in, vi); best_out = max(best_out, vo)
    return best_in, best_out, len(L), len(seen), h

# ---------------- families ----------------
def ngon(n, phase=0.0):
    t = phase + 2 * np.pi * np.arange(n) / n
    return np.stack([np.cos(t), np.sin(t)], 1)

def ngon_centre(n):
    return np.vstack([ngon(n - 1), [[0.0, 0.0]]])

def lattice(n, kind='square'):
    R = int(math.isqrt(4 * n)) + 4
    pts = []
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            if kind == 'square': pts.append((i, j))
            else: pts.append((i + j / 2, j * math.sqrt(3) / 2))
    pts = np.array(pts, float)
    pts += np.array([0.1234, 0.0567])           # generic centre, so the n nearest points are well defined
    d = np.hypot(pts[:, 0], pts[:, 1]); pts = pts[np.argsort(d)][:n]
    pts -= pts.mean(0)
    return pts / np.hypot(pts[:, 0], pts[:, 1]).max()

def parallel_rows(n, k, a):
    """n points on k horizontal chords y = a*(2i/(k-1)-1), equally spaced on each chord (end points on the circle)."""
    ys = [0.0] if k == 1 else [a * (2 * i / (k - 1) - 1) for i in range(k)]
    sizes = [n // k + (1 if i < n % k else 0) for i in range(k)]
    pts = []
    for y, m in zip(ys, sizes):
        w = math.sqrt(1 - y * y)
        xs = [0.0] if m == 1 else [w * (2 * i / (m - 1) - 1) for i in range(m)]
        pts += [(x, y) for x in xs]
    return np.array(pts)

def report(name, n, P):
    t0 = time.time()
    vi, vo, nl, nc, h = rho(P)
    N = n * (n - 1) // 2
    bar = math.sin(math.pi / (2 * N))
    print('%-26s n=%2d lines=%4d  rho in [%.6f, %.6f]  n^2 rho=%.3f  r=rho/sin(pi/2N)=%.3f  cells=%d h=%.1e %.1fs'
          % (name, n, nl, vi, vo, n * n * vi, vi / bar, nc, h, time.time() - t0), flush=True)
    return vi

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or [6, 8, 10, 12, 16, 20, 24, 30]
    for n in ns:
        report('regular n-gon', n, ngon(n))
        report('(n-1)-gon + centre', n, ngon_centre(n))
        report('square lattice', n, lattice(n, 'square'))
        report('triangular lattice', n, lattice(n, 'tri'))
        for k in (2, 3):
            best = None
            for a in (0.2, 0.4, 0.6, 0.8):
                v = rho(parallel_rows(n, k, a))[0]
                if best is None or v < best[0]: best = (v, a)
            report('%d rows, best a=%.1f' % (k, best[1]), n, parallel_rows(n, k, best[1]))
