#!/usr/bin/env python3
"""Exact certificate for the six-arc lemma in the proof of Proposition prop:three (lambda_2(3) = 1/2) of Paper I
(paper1/main_short.tex). Pure Python integers and Fractions; no floating point in any decision.

Coordinates: t = (t_0, ..., t_5) in units of pi, t >= 0, t_0 + ... + t_5 = 1 (arc i has angle 2 pi t_i).

Window sums w_i = t_i + t_{i+1} + t_{i+2}; (p, q, r, x, y, z) = (t_0, ..., t_5); h = 3p + 2(y + z) - 1.
The normalised set P = {w_0 >= w_i (i = 1..5), p >= r} is the union of the regions
    I   q >= p                  candidate k = 1
    II  p >= q, h >= 0          candidate k = 0
    III p >= q >= r, h <= 0     candidate k = 1
    IV  p >= r >= q, h <= 0     candidate k = 2
(a case split, see the paper).
For each region the script
  1. lists all vertices exactly: points of the region at which 5 of its constraints are active such that these 5
     together with the equation sum t = 1 form a nonsingular 6x6 system; the region lies in the simplex, so it is
     the convex hull of these;
  2. at each vertex, for the candidate k, forms the three sine arguments pairs (a, b) (units of pi) of
         F1 = sin(t_k/2) sin(t_k/2 + t_{k+1} + t_{k+2}),  F2 = sin(t_k/2) sin(t_k/2 + t_{k-1} + t_{k-2}),
         F3 = sin(t_k/2 + t_{k-1}) sin(t_k/2 + t_{k+1}),
     replaces each argument u in [0, 1] by min(u, 1 - u) (sin(pi u) = sin(pi (1 - u))), and checks F >= 1/4:
       - if the normalised pair is one of {1/12, 5/12}, {1/10, 3/10}, {1/6, 1/6}, then F = 1/4 exactly by the hand
         identities in the paper;
       - otherwise a rational lower bound must exceed 1/4: for 0 <= u <= 1/2, sin(pi u) >= sin(pi_lo u) >=
         T(pi_lo u), with pi_lo = 333/106 < pi (sin increases on [0, pi/2]) and T(x) = x - x^3/6 + x^5/120 - x^7/5040
         <= sin x for x >= 0.
The proofs of the other steps are by hand. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
from itertools import combinations
import sys

PI_LO = F(333, 106)                     # 3.14150... < pi (pi > 3.1415926 > 333/106 = 3.1415094...)
assert PI_LO < F(31415926, 10**7)
EQUAL = {(F(1, 12), F(5, 12)), (F(1, 10), F(3, 10)), (F(1, 6), F(1, 6))}


def sin_lower(u):
    """Rational lower bound for sin(pi u), 0 <= u <= 1/2."""
    assert 0 <= u <= F(1, 2)
    x = PI_LO * u
    return x - x**3 / 6 + x**5 / 120 - x**7 / 5040


def unit(i): return tuple(1 if j == i else 0 for j in range(6))
def win(i): return tuple(1 if (j - i) % 6 in (0, 1, 2) else 0 for j in range(6))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def neg(a): return tuple(-x for x in a)


def solve6(rows, rhs):
    """Exact solution of a 6x6 linear system, or None if it is singular."""
    M = [[F(x) for x in r] + [F(b)] for r, b in zip(rows, rhs)]
    for c in range(6):
        piv = next((i for i in range(c, 6) if M[i][c] != 0), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        for i in range(6):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return tuple(M[i][6] / M[i][i] for i in range(6))


def vertices(ineqs):
    """All vertices of {t : a.t >= 0 for a in ineqs, t >= 0, sum t = 1}."""
    cons = list(dict.fromkeys(list(ineqs) + [unit(i) for i in range(6)]))
    V = set()
    for S in combinations(cons, 5):
        x = solve6(list(S) + [(1,) * 6], [0] * 5 + [1])
        if x is not None and all(sum(a * xi for a, xi in zip(c, x)) >= 0 for c in cons):
            V.add(x)
    return sorted(V)


def pairs(t, k):
    T = lambda i: t[i % 6]
    hk = T(k) / 2
    return [(hk, hk + T(k + 1) + T(k + 2)), (hk, hk + T(k - 1) + T(k - 2)), (hk + T(k - 1), hk + T(k + 1))]


def check_pair(a, b):
    assert 0 <= a <= 1 and 0 <= b <= 1
    a, b = sorted((min(a, 1 - a), min(b, 1 - b)))
    if (a, b) in EQUAL:
        return '=', (a, b)
    if a > 0 and sin_lower(a) * sin_lower(b) > F(1, 4):
        return '>', (a, b)
    return 'FAIL', (a, b)


p, q, r = unit(0), unit(1), unit(2)
h = (2, -1, -1, -1, 1, 1)                # 3p + 2(y+z) - sum(t), i.e. h on the simplex
winmax = [sub(win(0), win(i)) for i in range(1, 6)]
regions = [('I',   winmax + [sub(p, r), sub(q, p)],                    1),
           ('II',  winmax + [sub(p, r), sub(p, q), h],                 0),
           ('III', winmax + [sub(p, r), sub(p, q), sub(q, r), neg(h)], 1),
           ('IV',  winmax + [sub(p, r), sub(p, q), sub(r, q), neg(h)], 2)]

ok = True
n_checks = 0
values = set()
for name, ineqs, k in regions:
    V = vertices(ineqs)
    print(f'Region {name}: candidate k = {k}, {len(V)} vertices')
    for v in V:
        res = [check_pair(a, b) for a, b in pairs(v, k)]
        n_checks += len(res)
        values.update(pr for _, pr in res)
        good = all(s in ('=', '>') for s, _ in res)
        ok &= good
        print('  t = (' + ', '.join(str(x) for x in v) + ')  ' +
              ' ; '.join(f'sin({a}pi)sin({b}pi) {s} 1/4' if s != 'FAIL' else f'sin({a}pi)sin({b}pi) FAIL'
                         for s, (a, b) in res))
print('normalised argument pairs that occur:', ', '.join(f'({a}, {b})' for a, b in sorted(values)))
print(f'sine-product checks: {n_checks}')
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
