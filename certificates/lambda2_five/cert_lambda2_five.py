#!/usr/bin/env python3
"""
EXACT-ARITHMETIC CERTIFICATE (Python ints and fractions.Fraction only; no floating point anywhere in this script).

Statement checked.  Let D = 10^12 and P = {z_1/D, ..., z_5/D} with the integer points
      z_1 = (0, 0),  z_2 = (1000000, 0),  z_3 = (686808, 111689),  z_4 = (134167, -477248),  z_5 = (619207, -873598).
Let B be the closed unit disc and eps = 341/2000.  Then P is contained in B, the five points are distinct, and every x in B
lies within distance eps of at least one of the 10 lines through two points of P.  Hence
      rho(P) = max_{x in B} min_L dist(x, L) <= 341/2000 = 0.1705,   so  lambda_2(5) <= 0.1705 < sin(pi/18) = 0.17364...

Method.  The line through z_i/D, z_j/D is {a X + b Y + c = 0} with integers a = D(y_j-y_i), b = D(x_i-x_j),
c = x_j y_i - x_i y_j (z = (x, y)); (a, b) != (0, 0) because z_i != z_j.  For a point w, dist(w, L) <= eps iff
(a w_X + b w_Y + c)^2 <= eps^2 (a^2 + b^2), which is tested exactly in integers.  The square [-1,1]^2, which contains B,
is covered by a quadtree of closed dyadic boxes [i/2^k, (i+1)/2^k] x [j/2^k, (j+1)/2^k], starting from the four boxes
with k = 0.  A box is
  (D) discarded if it misses B: the point of the box nearest to the origin has squared norm > 1 (exact);
  (A) accepted if its four corners all lie in the closed eps-slab of one line L; the slab is convex, so then the whole
      box lies in it;
  otherwise it is split into its four children.  The run fails (exit status 1) if a box of level > MAXDEPTH would have to
be split.  If the run succeeds, every point of B lies in some accepted box (the boxes of every level cover [-1,1]^2 and
discarded boxes contain no point of B), hence within eps of some line.
Run with certificates/run_logged.py, which records command, date, Python version, commit and sha256.
Usage: python3 cert_lambda2_five.py [MAXDEPTH [EPS]]   (defaults 40 and 341/2000; EPS is read as an exact fraction,
e.g. 170443/1000000, and the statement above is then checked with that eps)
"""
import sys, time
from fractions import Fraction as Fr
from itertools import combinations

D = 10 ** 12
Z = [(0, 0), (1000000, 0), (686808, 111689), (134167, -477248), (619207, -873598)]
MAXDEPTH = int(sys.argv[1]) if len(sys.argv) > 1 else 40
EPS = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(341, 2000)   # Fraction('a/b') parses exactly
if not EPS > 0:
    sys.exit('eps must be positive')


def main():
    t0 = time.perf_counter()
    print(f'command: python3 cert_lambda2_five.py {" ".join(sys.argv[1:])}')
    print(f'P = {{z/D}}, D = {D}, z = {Z}')
    print(f'eps = {EPS}, maxdepth = {MAXDEPTH}')
    # P in B and points distinct (exact)
    # explicit checks (not assert, so that python3 -O cannot switch them off)
    for (x, y) in Z:
        if not x * x + y * y <= D * D:
            sys.exit('point outside the disc')
    if len(set(Z)) != 5:
        sys.exit('points not distinct')
    for (x1, y1), (x2, y2), (x3, y3) in combinations(Z, 3):
        if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0:
            sys.exit('three collinear points')
    print('P in closed unit disc (x^2+y^2 <= D^2 checked exactly): True; points distinct: True; '
          'no three collinear (so 10 distinct lines): True')
    # lines a X + b Y + c = 0 (actual coordinates X = x/D), integer coefficients
    L = []
    for (xi, yi), (xj, yj) in combinations(Z, 2):
        a, b, c = D * (yj - yi), D * (xi - xj), xj * yi - xi * yj
        if (a, b) == (0, 0):
            sys.exit('degenerate line')
        # sanity: both points satisfy the equation exactly (a x/D + b y/D + c = 0  <=>  a x + b y + c D = 0)
        if not (a * xi + b * yi + c * D == 0 and a * xj + b * yj + c * D == 0):
            sys.exit('line equation check failed')
        L.append((a, b, c))
    p, q = EPS.numerator, EPS.denominator
    # corner (u/2^k, v/2^k) in slab of (a,b,c):  q^2 (a u + b v + c 2^k)^2 <= p^2 (a^2+b^2) 4^k
    W = [(a, b, c, p * p * (a * a + b * b)) for (a, b, c) in L]

    def in_slab(line, corners, k):
        a, b, c, w = line
        s = 1 << k; rhs = w * s * s
        for (u, v) in corners:
            t = a * u + b * v + c * s
            if q * q * t * t > rhs:
                return False
        return True

    def misses_disc(i, j, k):
        # nearest point of [i,i+1] x [j,j+1] (units 2^-k) to 0, squared norm compared with 4^k
        nx = 0 if i <= 0 <= i + 1 else min(abs(i), abs(i + 1))
        ny = 0 if j <= 0 <= j + 1 else min(abs(j), abs(j + 1))
        return nx * nx + ny * ny > (1 << (2 * k))

    stack = [(i, j, 0) for i in (-1, 0) for j in (-1, 0)]
    n_proc = n_acc = n_disc = n_split = 0
    deepest = 0
    acc_by_level = {}
    use = [0] * len(L)
    last = 0  # index of the line that accepted the previous box (tried first; any order is valid)
    while stack:
        i, j, k = stack.pop()
        n_proc += 1
        deepest = max(deepest, k)
        if misses_disc(i, j, k):
            n_disc += 1
            continue
        corners = ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1))
        hit = None
        for t in [last] + [m for m in range(len(W)) if m != last]:
            if in_slab(W[t], corners, k):
                hit = t
                break
        if hit is not None:
            n_acc += 1; use[hit] += 1; last = hit
            acc_by_level[k] = acc_by_level.get(k, 0) + 1
            continue
        if k >= MAXDEPTH:
            print(f'FAIL: box ({i},{j}) at level {k} undecided')
            print(f'runtime {time.perf_counter() - t0:.3f} s')
            sys.exit(1)
        n_split += 1
        for di in (0, 1):
            for dj in (0, 1):
                stack.append((2 * i + di, 2 * j + dj, k + 1))
    print(f'boxes processed {n_proc}: accepted {n_acc}, discarded (miss disc) {n_disc}, split {n_split}; '
          f'deepest level {deepest} (smallest box side 2^-{deepest})')
    print('accepted boxes by level:', dict(sorted(acc_by_level.items())))
    print('accepted boxes per line (pairs in order (1,2),(1,3),...,(4,5)):', use)
    print(f'runtime {time.perf_counter() - t0:.3f} s')
    print(f'RESULT: every box accepted or discarded; rho(P) <= {EPS} CERTIFIED in exact arithmetic'
          f', hence lambda_2(5) <= {EPS}.')


if __name__ == '__main__':
    main()
