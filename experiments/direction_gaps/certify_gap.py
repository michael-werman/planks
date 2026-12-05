#!/usr/bin/env python3
"""EXACT check (Python Fractions/ints only after reading the input): for an explicit planar point set Q with
rational coordinates, prove that the largest gap G(Q) (mod pi) of its C(n,2) spanned directions satisfies
G(Q) < c*pi/K, K = C(n,2), for a given rational c.

Input: a JSON file with "points" (floats; each float is converted to the EXACT binary rational it denotes, after
rounding to a 10^-digits grid if --digits is given).  Output: the exact rational coordinates used and PASS/FAIL.

Method.  Each pair gives an integer-free rational vector v = q_j - q_i != 0, normalised into the half-plane
{y > 0} u {y = 0, x > 0}; these are sorted exactly by angle in [0, pi) (v before w iff cross(v,w) > 0).  For two
consecutive vectors v, w (and for the wrap-around pair v_last, -v_first) the angle theta in [0, pi) between them
satisfies theta < c*pi/K if dot(v,w) > 0 and cross(v,w)/dot(v,w) < T, where
    T = x + x^3/3 + 2x^5/15 + 17x^7/315 + 62x^9/2835,   x = c*PI_LO/K,  PI_LO = 314159265358979/10^14 < pi,
since all Taylor coefficients of tan are positive (so T <= tan(x) <= tan(c*pi/K) for 0 < x < c*pi/K < pi/2) and
tan is increasing on [0, pi/2).  All tests exact.  Also checked: the n points are distinct.

Usage: python3 -I certify_gap.py file.json c_num/c_den [--digits D]
"""
import sys, json, time, itertools
from fractions import Fraction as F
from functools import cmp_to_key

PI_LO = F(314159265358979, 10 ** 14)


def tan_lower(x):
    return x + x ** 3 / 3 + 2 * x ** 5 / 15 + 17 * x ** 7 / 315 + 62 * x ** 9 / 2835


def cross(v, w):
    return v[0] * w[1] - v[1] * w[0]


def dot(v, w):
    return v[0] * w[0] + v[1] * w[1]


def certify(Q, c):
    n = len(Q)
    K = n * (n - 1) // 2
    if len(set(Q)) != n:
        return False, "points not distinct"
    vecs = []
    for i, j in itertools.combinations(range(n), 2):
        v = (Q[j][0] - Q[i][0], Q[j][1] - Q[i][1])
        if v[1] < 0 or (v[1] == 0 and v[0] < 0):
            v = (-v[0], -v[1])
        vecs.append(((i, j), v))

    def cmp(a, b):
        s = cross(a[1], b[1])
        return -1 if s > 0 else (1 if s < 0 else 0)
    vecs.sort(key=cmp_to_key(cmp))
    x = c * PI_LO / K
    T = tan_lower(x)
    worst = F(0)
    for k in range(K):
        v = vecs[k][1]
        w = vecs[(k + 1) % K][1]
        if k == K - 1:
            w = (-w[0], -w[1])
        cr, dt = cross(v, w), dot(v, w)
        if cr < 0:
            return False, "sorting error"
        if dt <= 0:
            return False, f"gap >= pi/2 at {k}"
        t = cr / dt
        worst = max(worst, t)
        if not t < T:
            return False, f"gap {k} between {vecs[k][0]} and {vecs[(k+1)%K][0]}: tan = {float(t)} >= {float(T)}"
    return True, f"max tan(gap) = {float(worst):.12f} < T = {float(T):.12f}"


def main():
    fn, cs = sys.argv[1], sys.argv[2]
    digits = None
    if '--digits' in sys.argv:
        digits = int(sys.argv[sys.argv.index('--digits') + 1])
    c = F(cs)
    P = json.load(open(fn))['points']
    if digits is None:
        Q = [(F(x), F(y)) for x, y in P]
    else:
        Q = [(F(round(x * 10 ** digits), 10 ** digits), F(round(y * 10 ** digits), 10 ** digits)) for x, y in P]
    t0 = time.time()
    ok, msg = certify(Q, c)
    n = len(Q)
    print(f"file {fn}; n = {n}, K = {n*(n-1)//2}; claim G(Q) < ({c}) * pi/K ; digits = {digits}")
    print("Q =", [(str(a), str(b)) for a, b in Q])
    print(("PASS: " if ok else "FAIL: ") + msg + f"   [{time.time()-t0:.3f}s]")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
