#!/usr/bin/env python3
"""Sanity and non-vacuity tests for cert_lambda3_four.py (not part of the proof).

1. FLOATING POINT test of the normalisation of NOTES.md, Section 2.2: 2000 random tetrahedra in B are normalised; the
   parameters lie in the box D, satisfy (N), (O1)-(O3), and the normalised planes have the same rho (floating point
   KKT enumeration) as the original ones.
2. EXACT: a small cell around the extremal pencil (m = 0, a2 = 1, (a3,b3) = (sqrt2-1, 0), (a4,b4) = (1-sqrt2, 0)) is a WIN
   leaf; with WIN switched off the branch and bound on that cell fails (as it must: rho = s at the pencil, so no witness
   test can close a cell containing it).
3. EXACT: four planes nearly containing a line at distance 10 from 0, evenly spaced across B (rho = 0.275 < s; their
   tetrahedron has vertices far outside B): a small cell around them is an INF leaf, and the floating-point best
   witness fails the exact WIT check.
4. EXACT: a small cell around the facet planes of the inscribed regular tetrahedron (rho >= 2/3) is a WIT leaf.
Exit status 0 iff all tests behave as stated.
"""
import sys, os, math
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact as E
import proposals as P
import cert_lambda3_four as M

DEN = E.DEN
ok_all = True


def report(name, cond):
    global ok_all
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok_all &= bool(cond)


def facets(V):
    U = []; m = []
    for i in range(4):
        Q = np.delete(V, i, axis=0)
        n = np.cross(Q[1] - Q[0], Q[2] - Q[0]); n /= np.linalg.norm(n)
        U.append(n); m.append(n @ Q[0])
    return np.array(U), np.array(m)


def rho_f(U, m):
    v, x = P.best_witness(U[None], m[None], np.zeros((1, 4)))
    return v[0]


def normalise(U, m):
    """NOTES.md 2.2, floating point. Returns the parameter vector p and the normalised (U', m')."""
    U = U.copy(); m = m.copy()
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    i, j = min(pairs, key=lambda q: abs(U[q[0]] @ U[q[1]]))
    if abs(m[i]) < abs(m[j]):
        i, j = j, i
    k, l = [t for t in range(4) if t not in (i, j)]
    if abs(m[k]) < abs(m[l]):
        k, l = l, k
    order = [i, j, k, l]
    U = U[order]; m = m[order]
    if m[0] < 0:
        U[0] = -U[0]; m[0] = -m[0]
    # rotation R with R u_1 = e3 (Householder reflection composed with a sign flip is fine: any orthogonal map)
    e3 = np.array([0, 0, 1.0])
    v = U[0] - e3
    R = np.eye(3) if np.linalg.norm(v) < 1e-14 else np.eye(3) - 2 * np.outer(v, v) / (v @ v)
    U = U @ R.T
    for t in (1, 2, 3):
        if U[t, 2] < 0:
            U[t] = -U[t]; m[t] = -m[t]
    phi = math.atan2(U[1, 1], U[1, 0])
    c, s_ = math.cos(-phi), math.sin(-phi)
    Rz = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])
    U = U @ Rz.T
    if U[2, 1] < 0:
        U[:, 1] = -U[:, 1]
    ab = U[:, :2] / (1 + U[:, 2:3])
    p = np.array([m[0], m[1], m[2], m[3], ab[1, 0], ab[2, 0], ab[2, 1], ab[3, 0], ab[3, 1]])
    return p, U, m


# ---- 1
rng = np.random.default_rng(7)
worst = 0; inD = True
for _ in range(2000):
    V = rng.normal(size=(4, 3)); V /= np.maximum(1, np.linalg.norm(V, axis=1))[:, None]
    V *= rng.uniform(0.05, 1)
    U, m = facets(V)
    p, U2, m2 = normalise(U, m)
    tol = 1e-12
    inD &= bool(np.all(p >= np.array(M.ROOT_LO) / DEN - tol) and np.all(p <= np.array(M.ROOT_HI) / DEN + tol))
    inD &= p[5] ** 2 + p[6] ** 2 <= 1 + tol and p[7] ** 2 + p[8] ** 2 <= 1 + tol
    c12 = U2[0] @ U2[1]
    inD &= all(abs(U2[a] @ U2[b]) >= c12 - tol for a, b in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    inD &= m2[0] >= abs(m2[1]) - tol and abs(m2[2]) >= abs(m2[3]) - tol
    Ust = np.array([[0, 0, 1.0], P.stereo(p[4], 0.0), P.stereo(p[5], p[6]), P.stereo(p[7], p[8])])
    inD &= np.max(np.abs(Ust - U2)) < 1e-9
    worst = max(worst, abs(rho_f(U, m) - rho_f(U2, m2)))
report('normalisation: 2000 random tetrahedra land in D with (N), (O1)-(O3); max |rho change| = %.1e' % worst,
       inD and worst < 1e-9)


def cell_around(p, w):
    c = np.round(np.array(p) * DEN).astype(np.int64)
    c -= c % 2
    h = np.int64(round(w * DEN)) // 2 * 2
    lo = np.maximum(c - h, M.ROOT_LO); hi = np.minimum(c + h, M.ROOT_HI)
    lo -= lo % 2; hi += hi % 2
    # make widths powers of two times 2 is not needed for a single exact check; for the B&B use a dyadic box
    return lo, hi


def dyadic_cell(p, k):
    """the dyadic cell of side 2^-k (in each coordinate, clipped to D) containing p"""
    lo = []; hi = []
    for t in range(9):
        L = M.ROOT_LO[t]; H = M.ROOT_HI[t]
        side = DEN >> k
        q = int(math.floor((p[t] * DEN - L) / side))
        q = min(max(q, 0), (H - L) // side - 1)
        lo.append(L + q * side); hi.append(L + (q + 1) * side)
    return np.array(lo, np.int64), np.array(hi, np.int64)


def classify_exact(lo, hi):
    code, *prop = P.propose(lo[None].astype(float) / DEN, hi[None].astype(float) / DEN)
    c = int(code[0])
    res = M.exact_check(c, lo.tolist(), hi.tolist(), 0, prop) if c else False
    return c, res, prop


# ---- 2
r2m1 = math.sqrt(2) - 1
pen = [0, 0, 0, 0, 1, r2m1, 0, -r2m1, 0]
lo, hi = dyadic_cell(pen, 12)
c, res, _ = classify_exact(lo, hi)
report('pencil cell (side 2^-12) is an exactly verified WIN leaf (code %d)' % c, c == 4 and res)


def bb_without_win(lo, hi, minlog2, maxnodes=20000):
    st = [(lo, hi)]; nodes = 0
    while st:
        l, h = st.pop(); nodes += 1
        if nodes > maxnodes:
            return 'gave up (node cap)'
        code, *prop = P.propose(l[None].astype(float) / DEN, h[None].astype(float) / DEN)
        c = int(code[0])
        if c == 4:
            # WIN switched off: try the witness test instead
            U0, m0, r, hm = P.geometry(l[None].astype(float) / DEN, h[None].astype(float) / DEN)
            val, x = P.best_witness(U0, m0, r + hm)
            c = 5 if val[0] - P.S > 1e-9 else 0
            prop[5] = x
        if c and M.exact_check(c, l.tolist(), h.tolist(), 0, prop):
            continue
        if np.max(h - l) < (DEN >> minlog2):
            return 'unresolved cell'
        cl, ch = M.split(l[None], h[None])
        st.append((cl[0], ch[0])); st.append((cl[1], ch[1]))
    return 'certified'


out = bb_without_win(lo, hi, 22)
report('pencil cell without WIN: branch and bound does not close it within 20000 cells (%s)' % out, out != 'certified')

# ---- 3
dd = 10.0
th = np.arcsin(np.array([-0.75, -0.25, 0.25, 0.75]) / dd)
A = np.array([[math.sin(t), math.cos(t), 0.003 * k] for k, t in enumerate(th)]); A /= np.linalg.norm(A, axis=1)[:, None]
mm = A @ np.array([dd, 0, 0])
print('   rho of the far pencil-like configuration (float): %.6f' % rho_f(A, mm))
p, U2, m2 = normalise(A, mm)
lo, hi = dyadic_cell(p, 24)
c, res, prop = classify_exact(lo, hi)
report('four planes nearly through a line at distance 10 (rho < s): cell is an exactly verified INF leaf (code %d)' % c,
       c == 3 and res)
U0, m0, r, hm = P.geometry(lo[None].astype(float) / DEN, hi[None].astype(float) / DEN)
val, x = P.best_witness(U0, m0, r + hm)
prop[5] = x
report('   ... and its best witness fails the exact WIT check', not M.exact_check(5, lo.tolist(), hi.tolist(), 0, prop))

# ---- 4
V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)   # inscribed regular tetrahedron
U, m = facets(V)
print('   rho of the inscribed regular tetrahedron (float): %.6f' % rho_f(U, m))
p, U2, m2 = normalise(U, m)
lo, hi = dyadic_cell(p, 16)
c, res, _ = classify_exact(lo, hi)
report('inscribed regular tetrahedron: cell is an exactly verified WIT leaf (code %d)' % c, c == 5 and res)

print('ALL PASS' if ok_all else 'SOME TEST FAILED')
sys.exit(0 if ok_all else 1)
