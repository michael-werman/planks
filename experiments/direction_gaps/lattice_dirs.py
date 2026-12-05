#!/usr/bin/env python3
"""EXACT search (integer arithmetic in Z[zeta_{2N}]; floats only to locate the unique candidate, see below).

Question: is there an n-point set Q in the plane, no three points collinear, all of whose C(n,2) spanned
directions are integer multiples of pi/N and which realises every one of the N multiples?  If yes, its largest
gap is exactly pi/N, so g(n) <= pi/N.  'perfect' mode: N = K = C(n,2) and the directions must be pairwise distinct
(a perfect configuration).  'cover' mode: repetitions allowed (parallel chords), every residue must occur.

Method (NOTES.md, Section 2).  Label pair {i,j} by d_ij in Z_N (direction pi*d_ij/N).  WLOG d_12 = 0 (rotation).
Given d_12, d_1j, d_2j (distinct), triangle 12j is determined up to scale; with p_1, p_2 fixed, p_j is the
intersection of the lines through p_1, p_2 with directions d_1j, d_2j.  For j < k the direction of p_j p_k is the
unique x mod pi with
      sin(d2j-d1j) sin(x-d1k) sin(d2k-d12) = sin(d2j-d12) sin(x-d1j) sin(d2k-d1k)          (Q_jk)
(all angles times pi/N).  Uniqueness: x -> sin(x-a)/sin(x-b) is injective mod pi for a != b.  So a lattice value
for d_jk exists iff the lattice point nearest to the real solution x* satisfies (Q_jk) EXACTLY; the float x* is
used only to pick that nearest lattice point (float error ~1e-12 << pi/(2N)), and the decision is exact:
a product of three sines is (2i)^{-3} * (sum of 8 signed powers of zeta = e^{i pi/N}), reduced modulo the
cyclotomic polynomial Phi_{2N} with integer coefficients.  Hence a "no" answer is a proof (up to the correctness
of this program), and each "yes" is an exact certificate of the label assignment.

No-three-collinear: d_1j pairwise distinct and != d_12 (same for d_2j); triangles {i,j,k} with i,j,k >= 3 must
have three distinct labels.

Usage: python3 -I lattice_dirs.py n N mode [maxsol] [--canon]
(--canon: only labellings with d_13 < d_14 < ... < d_1n, which is WLOG since these labels are distinct;
 it divides the work by about (n-2)!; counts of labelled sets are then counts up to relabelling of points 3..n)     mode in {perfect, cover, all}
('all': every labelled set with all directions in (pi/N)Z, no coverage requirement; used by lattice_classify.py)
"""
import sys, math, time
from functools import lru_cache
import numpy as np


def cyclotomic(m):
    """Integer coefficients (low degree first) of Phi_m, by exact polynomial division of x^m - 1."""
    def polydiv(a, b):  # exact division of integer polys, b monic
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            c = a[i + len(b) - 1]
            q[i] = c
            for j in range(len(b)):
                a[i + j] -= c * b[j]
        assert all(v == 0 for v in a[:len(b) - 1])
        return q
    p = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            p = polydiv(p, cyclotomic(d))
    return p


class Cyclo:
    def __init__(self, N):
        self.N = N
        M = 2 * N
        phi = cyclotomic(M)
        deg = len(phi) - 1
        self.deg = deg
        # reduction of x^e modulo phi for e = 0..M-1
        red = []
        cur = [0] * deg
        cur[0] = 1
        for e in range(M):
            red.append(tuple(cur))
            # multiply by x
            top = cur[-1]
            nxt = [0] + cur[:-1]
            if top:
                for i in range(deg):
                    nxt[i] -= top * phi[i]
            cur = nxt
        self.red = red

    @lru_cache(maxsize=None)
    def V(self, a, b, c):
        """8i * sin(pi a/N) sin(pi b/N) sin(pi c/N), as an integer vector (exact)."""
        M = 2 * self.N
        out = [0] * self.deg
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    sg = s1 * s2 * s3
                    r = self.red[(s1 * a + s2 * b + s3 * c) % M]
                    for i in range(self.deg):
                        out[i] += sg * r[i]
        return tuple(out)

    def prod_eq(self, A, B):
        M = 2 * self.N
        ka = tuple(sorted(x % M for x in A))
        kb = tuple(sorted(x % M for x in B))
        return self.V(*ka) == self.V(*kb)


def selftest():
    rng = np.random.default_rng(1)
    for _ in range(200):
        P = rng.normal(size=(4, 2))
        d = lambda i, j: math.atan2(*(P[j] - P[i])[::-1]) % math.pi
        d12, d13, d23, d14, d24, d34 = d(0, 1), d(0, 2), d(1, 2), d(0, 3), d(1, 3), d(2, 3)
        lhs = math.sin(d23 - d13) * math.sin(d34 - d14) * math.sin(d24 - d12)
        rhs = math.sin(d23 - d12) * math.sin(d34 - d13) * math.sin(d24 - d14)
        assert abs(lhs - rhs) < 1e-9, (lhs, rhs)
    C = Cyclo(10)
    # sin(pi/10) sin(3pi/10) = 1/4 = sin(pi/6)^2 ... check a true identity with N=30:
    C30 = Cyclo(30)
    # sin(3pi/30)*sin(9pi/30)*sin(15pi/30) = sin(5pi/30)^2 * sin(15pi/30)  (1/4 = 1/4)
    assert C30.prod_eq((3, 9, 15), (5, 5, 15))
    assert not C30.prod_eq((3, 9, 15), (5, 6, 15))
    return True


def solve_x(N, d12, d1j, d2j, d1k, d2k):
    f = math.pi / N
    A = math.sin((d2j - d1j) * f) * math.sin((d2k - d12) * f)
    B = math.sin((d2j - d12) * f) * math.sin((d2k - d1k) * f)
    a, b = d1k * f, d1j * f
    x = math.atan2(A * math.sin(a) - B * math.sin(b), A * math.cos(a) - B * math.cos(b)) % math.pi
    return int(round(x / f)) % N


def search(n, N, mode, maxsol=10**9, verbose=True):
    C = Cyclo(N)
    K = n * (n - 1) // 2
    perfect = (mode == 'perfect')
    lab = {}
    lab[(1, 2)] = 0
    sols = []
    nodes = [0]
    t0 = time.time()

    def used_set():
        return set(lab.values())

    def rec(k):
        if len(sols) >= maxsol:
            return
        if k > n:
            vals = set(lab.values())
            if len(vals) == N or mode == 'all':
                sols.append(dict(lab))
            return
        nodes[0] += 1
        d12 = 0
        used = used_set()
        prev1 = {lab[(1, j)] for j in range(2, k)}
        prev2 = {lab[(2, j)] for j in range(3, k)} | {0}
        for d1k in range(N):
            if d1k in prev1 or (perfect and d1k in used):
                continue
            if CANON and k >= 4 and d1k <= lab[(1, k - 1)]:
                continue  # points 3..n ordered by the direction from p_1 (these are distinct): WLOG
            for d2k in range(N):
                if d2k in prev2 or d2k == d1k or (perfect and (d2k in used)):
                    continue
                newl = {(1, k): d1k, (2, k): d2k}
                ok = True
                usedloc = set(used) | {d1k, d2k}
                for j in range(3, k):
                    d1j, d2j = lab[(1, j)], lab[(2, j)]
                    x = solve_x(N, d12, d1j, d2j, d1k, d2k)
                    if not C.prod_eq((d2j - d1j, x - d1k, d2k - d12), (d2j - d12, x - d1j, d2k - d1k)):
                        ok = False
                        break
                    if perfect and x in usedloc:
                        ok = False
                        break
                    # no three collinear among {i,j,k}, i,j >= 3
                    for i in range(3, j):
                        if len({lab[(i, j)], newl[(i, k)], x}) < 3:
                            ok = False
                            break
                    if not ok:
                        break
                    newl[(j, k)] = x
                    usedloc.add(x)
                if not ok:
                    continue
                # coverage pruning
                remaining = K - len(lab) - len(newl)
                if mode != 'all' and len(usedloc) + remaining < N:
                    continue
                lab.update(newl)
                rec(k + 1)
                for key in newl:
                    del lab[key]

    # third point: d13, d23
    for d13 in range(1, N):
        for d23 in range(1, N):
            if d23 == d13:
                continue
            lab[(1, 3)] = d13
            lab[(2, 3)] = d23
            rec(4)
            del lab[(1, 3)], lab[(2, 3)]
            if len(sols) >= maxsol:
                break
        if len(sols) >= maxsol:
            break
    if verbose:
        print(f"n={n} N={N} mode={mode}: solutions found {len(sols)} (cap {maxsol}); nodes {nodes[0]}; "
              f"{time.time()-t0:.1f}s", flush=True)
    return sols


def realise(n, N, lab):
    """Float coordinates from labels (p1=0, p2=1)."""
    f = math.pi / N
    P = {1: np.array([0.0, 0.0]), 2: np.array([1.0, 0.0])}
    for k in range(3, n + 1):
        a, b = lab[(1, k)] * f, lab[(2, k)] * f
        u, v = np.array([math.cos(a), math.sin(a)]), np.array([math.cos(b), math.sin(b)])
        # P1 + s u = P2 + t v
        M = np.array([u, -v]).T
        s, t = np.linalg.solve(M, P[2] - P[1])
        P[k] = P[1] + s * u
    pts = np.array([P[k] for k in range(1, n + 1)])
    err = 0.0
    for (i, j), d in lab.items():
        w = pts[j - 1] - pts[i - 1]
        ang = math.atan2(w[1], w[0]) % math.pi
        e = abs(((ang - d * f) + math.pi / 2) % math.pi - math.pi / 2)
        err = max(err, e)
    return pts, err


CANON = False

if __name__ == '__main__':
    selftest()
    if '--canon' in sys.argv:
        CANON = True
        sys.argv.remove('--canon')
    n, N, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    maxsol = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    sols = search(n, N, mode, maxsol)
    for s in sols[:5]:
        pts, err = realise(n, N, s)
        print("labels", sorted(s.items()))
        print("points", np.round(pts, 6).tolist(), "max float direction error", err)
