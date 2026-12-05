#!/usr/bin/env python3
"""Independent second implementation of the exact leaf checks of cert_lambda3_four.py (same domain D and the same
leaf types, NOTES.md Section 2; written separately from exact.py, with different bounds where possible).

EXACT ARITHMETIC (Python ints / fractions.Fraction) for every inequality. Floating point (proposals.py) only proposes.

Differences from exact.py:
  - normal perturbation from the exact chordal formula of the inverse stereographic projection,
      |St(p) - St(q)| = 2 |p - q| / sqrt((1+|p|^2)(1+|q|^2)),
    so on a cell |u - u^0|^2 <= R2 := 4 (ha^2 + hb^2) / ((1 + min |p|^2)(1 + |p^0|^2)) (a rational number);
  - WIT tested without square roots: A = |g^0| - hm - S_HI >= 0 and A^2 >= |x|^2 R2;
  - s bounded by a 40-digit decimal, checked by integer arithmetic against s^2 = (2 - sqrt 2)/4;
  - split rule: widest side, each normal coordinate weighted 2 (a different bisection tree);
  - square roots elsewhere rounded up via isqrt on a 2^-80 grid.
Usage: python3 verify_independent.py [NWORKERS] [NITEMS] [MINLOG2] [CAP]
"""
import sys, os, time
from collections import deque
from fractions import Fraction as F
from math import isqrt
from multiprocessing import Pool
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proposals as P            # untrusted proposals only

SCALE = 1 << 50
LO_D = [0, -SCALE, -SCALE, -SCALE, 0, -SCALE, 0, -SCALE, -SCALE]
HI_D = [SCALE] * 9

# s = sin(pi/8): decimal bounds checked exactly. s^2 = (2 - sqrt2)/4, so for y >= 0:
# y >= s  iff  2 - 4y^2 <= sqrt2  iff  (2 - 4y^2 <= 0 or (2 - 4y^2)^2 <= 2); y <= s iff 2 - 4y^2 >= 0 and (2-4y^2)^2 >= 2.
SDEC = F('0.3826834323650897717284599840303988667613')
S_HI = SDEC + F(1, 10 ** 39)
S_LO = SDEC - F(1, 10 ** 39)
_w = 2 - 4 * S_HI ** 2
if not (_w <= 0 or _w * _w < 2):
    sys.exit('FAIL: S_HI')
_w = 2 - 4 * S_LO ** 2
if not (_w > 0 and _w * _w > 2):
    sys.exit('FAIL: S_LO')


def sqrt_ceil(q):
    """rational >= sqrt(q)"""
    n, d = q.numerator, q.denominator
    K = 80
    return F(isqrt(n * d * (1 << (2 * K))) + 1, d * (1 << K))


def stp(a, b):
    n2 = a * a + b * b
    return [2 * a / (1 + n2), 2 * b / (1 + n2), (1 - n2) / (1 + n2)]


def sqmin(lo, hi):
    if lo > 0:
        return lo * lo
    if hi < 0:
        return hi * hi
    return F(0)


class Box:
    def __init__(self, lo, hi):
        L = [F(v, SCALE) for v in lo]; H = [F(v, SCALE) for v in hi]
        self.L, self.H = L, H
        c = [(L[k] + H[k]) / 2 for k in range(9)]
        h = [(H[k] - L[k]) / 2 for k in range(9)]
        self.m = c[:4]; self.hm = h[:4]
        self.u = [[F(0), F(0), F(1)], stp(c[4], F(0)), stp(c[5], c[6]), stp(c[7], c[8])]
        # squared radii R2 (rational) and radii R (rounded up)
        R2 = [F(0)]
        R2.append(4 * h[4] ** 2 / ((1 + sqmin(L[4], H[4])) * (1 + c[4] ** 2)))
        R2.append(4 * (h[5] ** 2 + h[6] ** 2) / ((1 + sqmin(L[5], H[5]) + sqmin(L[6], H[6])) * (1 + c[5] ** 2 + c[6] ** 2)))
        R2.append(4 * (h[7] ** 2 + h[8] ** 2) / ((1 + sqmin(L[7], H[7]) + sqmin(L[8], H[8])) * (1 + c[7] ** 2 + c[8] ** 2)))
        self.R2 = R2
        self.R = [F(0)] + [sqrt_ceil(q) for q in R2[1:]]


def ip(x, y):
    return sum(x[k] * y[k] for k in range(3))


def leaf_dom(B):
    return sqmin(B.L[5], B.H[5]) + sqmin(B.L[6], B.H[6]) > 1 or sqmin(B.L[7], B.H[7]) + sqmin(B.L[8], B.H[8]) > 1


def leaf_ord(B):
    t = B.H[4]
    base = (1 - t * t) / (1 + t * t)                     # min of <u_0,u_1> on the box (a2 >= 0)
    if B.L[4] < 0:
        return False
    for i, j in ((0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
        if abs(ip(B.u[i], B.u[j])) + B.R[i] + B.R[j] < base:
            return True
    lo1, hi1 = B.L[1], B.H[1]
    min_abs_m1 = F(0) if lo1 <= 0 <= hi1 else min(abs(lo1), abs(hi1))
    if min_abs_m1 > B.H[0]:
        return True
    max_abs_m2 = max(-B.L[2], B.H[2])
    lo3, hi3 = B.L[3], B.H[3]
    min_abs_m3 = F(0) if lo3 <= 0 <= hi3 else min(abs(lo3), abs(hi3))
    return max_abs_m2 < min_abs_m3


def leaf_inf(B, omit, lam):
    idx = [i for i in range(4) if i != omit]
    lhs = sum(lam[k] * B.m[i] - abs(lam[k]) * B.hm[i] for k, i in enumerate(idx))
    v = [sum(lam[k] * B.u[i][c] for k, i in enumerate(idx)) for c in range(3)]
    rhs = sqrt_ceil(ip(v, v)) + sum(abs(lam[k]) * B.R[i] for k, i in enumerate(idx))
    return lhs > rhs


def leaf_wit(B, x):
    nx2 = ip(x, x)
    if nx2 > 1:
        return False
    for i in range(4):
        A = abs(ip(x, B.u[i]) - B.m[i]) - B.hm[i] - S_HI
        if A < 0 or A * A < nx2 * B.R2[i]:
            return False
    return True


def leaf_win(B, perm, sg, ab):
    if any(B.L[i] < F(-3, 5) or B.H[i] > F(3, 5) for i in range(4)):
        return False
    if sorted(perm) != [0, 1, 2, 3] or any(z not in (1, -1) for z in sg):
        return False

    def capdata(k):
        k %= 8
        pl = perm[k % 4]
        z = sg[k % 4] if k < 4 else -sg[k % 4]
        return pl, z

    n = 0
    for k in range(8):
        for mid in (k + 1, k + 2):
            a, b = ab[n]; n += 1
            if a < 0 or b < 0:
                return False
            (i1, z1), (i2, z2), (i3, z3) = capdata(k), capdata(k + 3), capdata(mid)
            # lower bounds of t_k, t_{k+3}; upper bound of t_mid (t = s + z m)
            t1lo = z1 * B.m[i1] - B.hm[i1]; t2lo = z2 * B.m[i2] - B.hm[i2]; t3hi = z3 * B.m[i3] + B.hm[i3]
            w = [z3 * B.u[i3][c] - a * z1 * B.u[i1][c] - b * z2 * B.u[i2][c] for c in range(3)]
            normhi = sqrt_ceil(ip(w, w)) + B.R[i3] + a * B.R[i1] + b * B.R[i2]
            ssum = (a + b - 1)
            val = a * t1lo + b * t2lo - t3hi - normhi + ssum * (S_LO if ssum >= 0 else S_HI)
            if val < 0:
                return False
    return True


def to_frac(v, bits):
    return F(int(round(float(v) * (1 << bits))), 1 << bits)


def check(code, lo, hi, k, prop):
    inf_t, inf_lam, win_L, win_a, win_b, wit_x = prop
    B = Box(lo, hi)
    if code == 1:
        return leaf_dom(B)
    if code == 2:
        return leaf_ord(B)
    if code == 3:
        return leaf_inf(B, int(inf_t[k]), [F(float(t)) for t in inf_lam[k]])
    if code == 4:
        perm, sg = P.LABS[int(win_L[k])]
        return leaf_win(B, list(perm), list(sg), [(to_frac(win_a[k, n], 32), to_frac(win_b[k, n], 32)) for n in range(16)])
    if code == 5:
        return leaf_wit(B, [to_frac(t * (1 - 2.0 ** -32), 42) for t in wit_x[k]])
    return False


def bisect(lo, hi):
    w = (hi - lo).astype(float)
    w[:, 4:] *= 2.0
    d = w.argmax(axis=1); r = np.arange(len(lo))
    tot = lo[r, d] + hi[r, d]
    if np.any(tot & 1):
        sys.exit('FAIL: inexact midpoint')
    mid = tot >> 1
    lo2 = lo.copy(); hi1 = hi.copy(); hi1[r, d] = mid; lo2[r, d] = mid
    return np.vstack([lo, lo2]), np.vstack([hi1, hi])


def run_item(item):
    """depth-first on the given cells; at most CAP cells and a stack of 1e5 cells per task, leftovers returned"""
    stl, sth, minlog2, cap = item
    stl = np.array(stl, np.int64); sth = np.array(sth, np.int64)
    leaves = [0] * 6; internal = 0; bad = []; redo = 0; nodes = 0
    while len(stl) and nodes < cap and len(stl) < 100000 and len(bad) < 100:
        lo = stl[-2000:]; hi = sth[-2000:]; stl = stl[:-2000]; sth = sth[:-2000]
        nodes += len(lo)
        code, *prop = P.propose(lo / SCALE, hi / SCALE)
        need = []
        for k in range(len(lo)):
            c = int(code[k])
            if c and check(c, lo[k].tolist(), hi[k].tolist(), k, prop):
                leaves[c] += 1
            else:
                redo += c != 0
                need.append(k)
        if need:
            l = lo[need]; h = hi[need]
            tiny = (h - l).max(axis=1) < (SCALE >> minlog2)
            bad += [(a.tolist(), b.tolist()) for a, b in zip(l[tiny], h[tiny])]
            l = l[~tiny]; h = h[~tiny]
            internal += len(l)
            if len(l):
                cl, ch = bisect(l, h)
                stl = np.vstack([stl, cl]); sth = np.vstack([sth, ch])
    return leaves, internal, bad, redo, (stl, sth)


def main():
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    nit = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
    minlog2 = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    cap = int(float(sys.argv[4])) if len(sys.argv) > 4 else 500000
    t0 = time.time()
    lo = np.array([LO_D], np.int64); hi = np.array([HI_D], np.int64); internal = 0
    while len(lo) < nit:
        internal += len(lo)
        lo, hi = bisect(lo, hi)
    todo = deque((lo[k:k + 1], hi[k:k + 1], minlog2, cap) for k in range(len(lo)))
    leaves = [0] * 6; bad = []; redo = 0; tasks = 0; last = time.time()
    names = ['', 'DOM', 'ORD', 'INF', 'WIN', 'WIT']
    with Pool(nw) as pool:
        running = []
        while todo or running:
            while todo and len(running) < 2 * nw:
                running.append(pool.apply_async(run_item, (todo.popleft(),)))
            fin = [r for r in running if r.ready()]
            if not fin:
                time.sleep(0.02)
                continue
            for r in fin:
                running.remove(r)
                lv, it, bd, rd, (sl, sh) = r.get()
                for c in range(6):
                    leaves[c] += lv[c]
                internal += it; bad += bd; redo += rd; tasks += 1
                for st in range(0, len(sl), 20000):
                    todo.append((sl[st:st + 20000], sh[st:st + 20000], minlog2, cap))
            if len(bad) >= 100:
                pool.terminate()
                break
            if time.time() - last > 120:
                last = time.time()
                print('  %.0f s, tasks %d, queued %d, leaves %s' % (time.time() - t0, tasks, len(todo),
                                                                dict(zip(names[1:], leaves[1:]))), flush=True)
    nleaf = sum(leaves)
    print('leaves:', dict(zip(names[1:], leaves[1:])), 'total', nleaf, ' internal:', internal,
          ' proposals rejected by the exact check:', redo, ' tasks:', tasks)
    print('wall time %.1f s' % (time.time() - t0))
    if bad:
        print('FAIL: %d undecided cells' % len(bad)); sys.exit(1)
    if internal + 1 != nleaf:
        print('FAIL: tree count'); sys.exit(1)
    print('INDEPENDENT CHECK PASSED: the domain D is covered by exactly verified DOM/ORD/INF/WIN/WIT leaves.')


if __name__ == '__main__':
    main()
