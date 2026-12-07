"""Exact check of the one-case proof of Proposition prop:alld (Paper I) and of the
arithmetic facts of Corollary cor:bang-large-n.

Lemma lem:second-moment: K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3) / (6 (2 + theta)),
theta = (n-d)/(n(d-1)).  The proposition uses theta < 1/(d-1) <= 1 and K = C(n,d) >= 3:
if K eps < 46/45 then eps < r = 46/135, and the lemma would give
    46/45 - 45/46 > (1 - r^2 - 2 r^3) / 18,
which is false.  Exact arithmetic only (fractions.Fraction and ints).
"""
from fractions import Fraction as F
from math import comb

ok = True


def check(name, cond):
    global ok
    print(f"{name:<78} {cond}")
    ok = ok and bool(cond)


c = F(1, 45)
r = (1 + c) / 3
lhs = (1 + c) - 1 / (1 + c)
rhs = 1 - r**2 - 2 * r**3
check("r = 46/135", r == F(46, 135))
check("46/45 - 45/46 = 91/2070", lhs == F(91, 2070))
check("1 - r^2 - 2r^3 = 1980043/2460375", rhs == F(1980043, 2460375))
check("1 - r^2 - 2r^3 > 0 and r < 1", rhs > 0 and r < 1)
check("one case: 18 (46/45 - 45/46) < 1 - r^2 - 2 r^3", 18 * lhs < rhs)

# the next fraction fails the same comparison (theta_bar = 1, K = 3, r = (1+c)/3)
c2 = F(1, 44)
r2 = (1 + c2) / 3
check("c = 1/44 fails: 18 ((1+c)-1/(1+c)) > 1 - r^2 - 2 r^3",
      18 * ((1 + c2) - 1 / (1 + c2)) > 1 - r2**2 - 2 * r2**3)

# theta < 1/(d-1) <= 1 and C(n,d) >= d+1 >= 3 (general facts by hand; finite window here)
good = True
for d in range(2, 40):
    for n in range(d + 1, d + 60):
        theta = F(n - d, n * (d - 1))
        good = good and theta < F(1, d - 1) <= 1 and comb(n, d) >= d + 1 >= 3
check("theta < 1/(d-1) <= 1 and C(n,d) >= 3 for 2 <= d < 40, d < n < d+60", good)

# Main Theorem (a) and Remark rem:square
check("(46/45)/6 = 23/135 > 0.170", F(46, 45) / 6 == F(23, 135) and F(23, 135) > F(170, 1000))

# Corollary cor:bang-large-n
check("1297 > 36^2 (so (1+sqrt 1297)/36 > 37/36)", 1297 > 36**2)
check("577 > 24^2 (so (1+sqrt 577)/24 > 25/24)", 577 > 24**2)
check("K >= 4: 1 - 4/K^2 - 16/K^3 > 0 (at K = 4; increasing in K)",
      1 - F(4, 16) - F(16, 64) > 0)
check("g = (d-1)/(6(2d-1)) < 1/12 < 3/2 (so x_K < 2), 2 <= d < 1000",
      all(F(d - 1, 6 * (2 * d - 1)) < F(1, 12) < F(3, 2) for d in range(2, 1000)))

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
