#!/usr/bin/env python3
"""Exact confirmation (Python Fractions/ints; no floating point in any decision) of the rational comparisons in the
proof of Proposition prop:alld of Paper I (paper1/main_short.tex), from Lemma lem:second-moment:
    K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3) / (6 (2 + theta)),  theta = (n-d)/(n(d-1)).
For each case (c, theta_bar, K_min) of the table in the proof, with r = (1+c)/K_min, it checks
    6 (2 + theta_bar) ((1+c) - 1/(1+c)) <= 1 - r^2 - 2 r^3,
which gives K lambda_d(n) >= 1 + c in that case. It also checks the facts used to choose theta_bar and K_min
(on the stated ranges of d, n; theta is decreasing in d for fixed n - d and bounded by 1/(d-1)), that the next fractions
1/35, 1/29, 1/25, 1/24 fail the same comparison, and the two square-root facts of Corollary cor:bang-large-n.
The proofs are by hand; this script only confirms their arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
from math import comb
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
def crit(c, tb, Kmin):
    r = (1 + c) / Kmin
    return 6 * (2 + tb) * ((1 + c) - 1 / (1 + c)) <= 1 - r**2 - 2 * r**3
def theta(n, d): return F(n - d, n * (d - 1))
cases = [  # (name, c, theta_bar, K_min, r as printed in the paper)
 ('d=2, n=3',        F(1,36), F(1,3),  3,  F(37,108)),
 ('d=2, n=4',        F(1,36), F(1,2),  6,  F(37,216)),
 ('d=2, n>=5',       F(1,36), F(1),    10, F(37,360)),
 ('d>=3, n=d+1',     F(1,30), F(1,8),  4,  F(31,120)),
 ('d>=3, n>=d+2',    F(1,30), F(1,2),  10, F(31,300)),
 ('d>=8',            F(1,26), F(1,7),  9,  F(3,26)),
 ('d>=11',           F(1,25), F(1,10), 12, F(13,150)),
]
for name, c, tb, Km, r in cases:
    chk(f'{name}: r = (1+c)/K_min = {r}', (1 + c) / Km == r)
    chk(f'{name}: 6(2+theta_bar)((1+c)-1/(1+c)) <= 1 - r^2 - 2r^3  (c = {c})', crit(c, tb, Km))
# theta_bar and K_min are valid on the stated ranges (checked on a finite window; the general facts are by hand:
# theta = (n-d)/(n(d-1)) < 1/(d-1); theta = 1/((d+1)(d-1)) at n = d+1; C(n,d) >= d+1; C(n,d) >= C(d+2,2) if n >= d+2)
W = range(2, 60)
chk('theta(3,2) = 1/3, theta(4,2) = 1/2', theta(3, 2) == F(1, 3) and theta(4, 2) == F(1, 2))
chk('d=2, n>=5: theta < 1 and C(n,2) >= 10', all(theta(n, 2) < 1 and comb(n, 2) >= 10 for n in range(5, 200)))
chk('d>=3: theta <= 1/2 and C(n,d) >= 4', all(theta(n, d) <= F(1, 2) and comb(n, d) >= 4 for d in range(3, 60) for n in range(d + 1, d + 60)))
chk('d>=3, n=d+1: theta <= 1/8', all(theta(d + 1, d) <= F(1, 8) for d in range(3, 200)))
chk('d>=3, n>=d+2: C(n,d) >= 10', all(comb(n, d) >= 10 for d in range(3, 60) for n in range(d + 2, d + 60)))
chk('d>=8: theta <= 1/7 and C(n,d) >= 9', all(theta(n, d) <= F(1, 7) and comb(n, d) >= 9 for d in range(8, 60) for n in range(d + 1, d + 60)))
chk('d>=11: theta <= 1/10 and C(n,d) >= 12', all(theta(n, d) <= F(1, 10) and comb(n, d) >= 12 for d in range(11, 60) for n in range(d + 1, d + 60)))
# the next fractions fail
for name, c, tb, Km in [('d=2, n>=5', F(1,35), F(1), 10), ('d>=3, n>=d+2', F(1,29), F(1,2), 10),
                        ('d>=8', F(1,25), F(1,7), 9), ('d>=11', F(1,24), F(1,10), 12)]:
    chk(f'{name}: c = {c} fails the comparison', not crit(c, tb, Km))
# Corollary cor:bang-large-n
chk('1297 > 36^2 (so (1+sqrt 1297)/36 > 37/36)', 1297 > 36**2)
chk('577 > 24^2 (so (1+sqrt 577)/24 > 25/24)', 577 > 24**2)
chk('K >= 4: 1 - 4/K^2 - 16/K^3 > 0 (at K = 4; increasing in K)', 1 - F(4, 16) - F(16, 64) > 0)
for name, val in ok: print('%-90s %s' % (name, val))
allok = all(val for _, val in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
