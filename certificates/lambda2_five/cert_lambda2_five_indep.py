#!/usr/bin/env python3
"""
Independent EXACT checker (referee). Fractions only; no floats influence the verdict.

Claim: P = z/10^12 (five points), B closed unit disc, eps (default 341/2000):
every x in B has dist(x, L) <= eps for some line L through two points of P.

Method (different from the certificate):
 * lines represented as (P_i, d = P_j - P_i) in Fractions; dist(x,L) = |cross(d, x-P_i)| / |d|.
 * TERNARY subdivision of the closed square [-1,1]^2 (one root box; each box split into 3x3 closed sub-boxes).
 * box of side s, centre c: R = s*99/140 is a rational upper bound of the half-diagonal s/sqrt(2)
   ((99/140)^2 = 9801/19600 > 1/2, checked by assert). Every x in the box has |x-c| <= R.
 * discard if |c|^2 > (1+R)^2  (then |x| >= |c| - R > 1 for every x in the box).
 * accept if eps - R >= 0 and cross(d, c-P_i)^2 <= (eps-R)^2 |d|^2 for some line
   (then dist(x,L) <= dist(c,L) + |x-c| <= eps - R + R = eps).
 * else split; fail if depth > MAXDEPTH.
Also: checks P in B, distinctness, and that no three points are collinear (so there are 10 distinct lines).
"""
import sys, time
from fractions import Fraction as F
from itertools import combinations

t0 = time.perf_counter()
D = 10 ** 12
Z = [(0, 0), (1000000, 0), (686808, 111689), (134167, -477248), (619207, -873598)]
EPS = F(sys.argv[1]) if len(sys.argv) > 1 else F(341, 2000)
MAXDEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 25
P = [(F(x, D), F(y, D)) for x, y in Z]

if not (F(99, 140) ** 2 > F(1, 2)):
    raise SystemExit('bad sqrt2 bound')
for (x, y) in P:
    if not (x * x + y * y <= 1):
        raise SystemExit('point outside B')
if len(set(P)) != 5:
    raise SystemExit('not distinct')
for a, b, c in combinations(P, 3):
    if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0:
        raise SystemExit('three collinear points')
LINES = []
for A, Bp in combinations(P, 2):
    d = (Bp[0] - A[0], Bp[1] - A[1])
    LINES.append((A, d, d[0] * d[0] + d[1] * d[1]))
# distinct lines check (no two lines equal): follows from no three collinear, but double-check
for (A1, d1, _), (A2, d2, _) in combinations(LINES, 2):
    par = d1[0] * d2[1] - d1[1] * d2[0] == 0
    on = d1[0] * (A2[1] - A1[1]) - d1[1] * (A2[0] - A1[0]) == 0
    if par and on:
        raise SystemExit('two equal lines')


def accept(cx, cy, R):
    m = EPS - R
    if m < 0:
        return False
    m2 = m * m
    for (A, d, n2) in LINES:
        cr = d[0] * (cy - A[1]) - d[1] * (cx - A[0])
        if cr * cr <= m2 * n2:
            return True
    return False


level = [(F(-1), F(-1))]   # lower-left corners; side at depth k is 2/3^k
side = F(2)
k = 0
n_proc = n_acc = n_disc = n_split = 0
while level:
    R = side * F(99, 140)
    nxt = []
    for (x0, y0) in level:
        n_proc += 1
        cx, cy = x0 + side / 2, y0 + side / 2
        if cx * cx + cy * cy > (1 + R) ** 2:
            n_disc += 1
            continue
        if accept(cx, cy, R):
            n_acc += 1
            continue
        if k >= MAXDEPTH:
            print(f'FAIL at depth {k}: box corner ({x0}, {y0}) ~ ({float(x0):.6f},{float(y0):.6f}) [float for display only]')
            print(f'runtime {time.perf_counter() - t0:.2f} s')
            sys.exit(1)
        n_split += 1
        s3 = side / 3
        for a in range(3):
            for b in range(3):
                nxt.append((x0 + a * s3, y0 + b * s3))
    print(f'depth {k}: boxes {len(level)}')
    level = nxt
    side = side / 3
    k += 1
print(f'eps = {EPS}: processed {n_proc}, accepted {n_acc}, discarded {n_disc}, split {n_split}, max depth {k-1}')
print(f'runtime {time.perf_counter() - t0:.2f} s')
print(f'VERIFIED (exact): every point of B within {EPS} of one of the 10 lines')
