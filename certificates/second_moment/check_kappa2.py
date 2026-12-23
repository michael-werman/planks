"""Exact check of the arithmetic in the proof of Main Theorem (a) of Paper I (main_lean.tex), version with the
constant kappa_2 = (1 + sqrt 1297)/36, and of the numerical facts quoted with it.

The proof (by hand) uses inequality eq:second-moment,
    K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3) / (6 (2 + theta)),   theta = (n-d)/(n(d-1)),  K = C(n,d),
and shows: if K eps <= kappa_2 then 1 - theta >= 3 (eps^2 + 2 eps^3), hence the right side is >= 1/18 and
K eps > kappa_2, a contradiction.  This script checks the numerical steps of that argument in exact arithmetic
(fractions.Fraction and ints); the general inequalities (monotonicity, n(n-1)^2 increasing) are by hand, and the
finite windows below are only a confirmation.  It does not replace the hand proof.
"""
from fractions import Fraction as F
from math import comb

ok = True


def check(name, cond):
    global ok
    print(f"{name:<86} {cond}")
    ok = ok and bool(cond)


def phi(e):
    return 3 * (e * e + 2 * e ** 3)


# kappa_2 bracket: kappa_2 = (1 + sqrt 1297)/36, root of x - 1/x = 1/18
check("36.01^2 < 1297 < 36.02^2", F(3601, 100) ** 2 < 1297 < F(3602, 100) ** 2)
lo, hi = (1 + F(3601, 100)) / 36, (1 + F(3602, 100)) / 36
check("1.028 < 37.01/36 and 37.02/36 < 1.03 (so 1.028 < kappa_2 < 1.03)", F(1028, 1000) < lo and hi < F(103, 100))
f = lambda x: x - 1 / x
check("x - 1/x at 37.01/36 < 1/18 < at 37.02/36 (root bracket)", f(lo) < F(1, 18) < f(hi))
check("kappa_2 > 46/45 (old constant)", lo > F(46, 45))

# case d >= 3: K >= 4, eps < 1.03/4 = 0.2575
e3 = F(103, 100) / 4
check("1.03/4 = 0.2575", e3 == F(2575, 10000))
check("3(eps^2 + 2 eps^3) < 0.31 < 1/2 at eps = 0.2575 (increasing in eps)", phi(e3) < F(31, 100) < F(1, 2))
check("1 - theta > 1/2 for d >= 3 (window 3 <= d < 60, d < n < d+200)",
      all(1 - F(n - d, n * (d - 1)) > F(1, 2) for d in range(3, 60) for n in range(d + 1, d + 200)))
check("C(n,d) >= 4 for d >= 3 (window)", all(comb(n, d) >= 4 for d in range(3, 60) for n in range(d + 1, d + 60)))

# case d = 2: 1 - theta = 2/n, eps < 2.06/(n(n-1)) <= 0.344
check("1 - theta_{n,2} = 2/n (window 3 <= n < 2000)", all(1 - F(n - 2, n) == F(2, n) for n in range(3, 2000)))
check("2.06/6 <= 0.344", F(206, 600) <= F(344, 1000))
check("1 + 2*0.344 <= 1.688", 1 + 2 * F(344, 1000) <= F(1688, 1000))
check("3 * 1.688 * 2.06^2 < 21.5", 3 * F(1688, 1000) * F(206, 100) ** 2 < F(215, 10))
check("21.5 <= 2 n (n-1)^2 at n = 3 (n(n-1)^2 = 12; increasing in n)", F(215, 10) <= 2 * 3 * 2 ** 2)
check("direct: 3(eps^2+2eps^3) <= 2/n at eps = 2.06/(n(n-1)), 3 <= n < 2000",
      all(phi(F(206, 100) / (n * (n - 1))) <= F(2, n) for n in range(3, 2000)))

# direct check of the claim at eps = 1.03/K for 2 <= d < 30, d < n < d+80 (window; the claim is monotone in eps)
check("direct: 1 - theta >= 3(eps^2+2eps^3) at eps = 1.03/C(n,d), window",
      all(1 - F(n - d, n * (d - 1)) >= phi(F(103, 100) / comb(n, d)) for d in range(2, 30) for n in range(d + 1, d + 80)))
check("1 - eps^2 - 2 eps^3 > 0 at eps = 0.344", 1 - F(344, 1000) ** 2 - 2 * F(344, 1000) ** 3 > 0)
check("identity 6(2+theta) = 18 - 6(1-theta) (symbolic; checked at theta = 1/3)",
      6 * (2 + F(1, 3)) == 18 - 6 * (1 - F(1, 3)))

# consequences quoted in the paper
check("Remark square: kappa_2/6 > 1.028/6 > 0.171", F(1028, 1000) / 6 > F(171, 1000))
check("Corollary: 577 > 24^2 and 577 < 24.03^2 ((1+sqrt577)/24 in (1.0416, 1.043))",
      24 ** 2 < 577 < F(2403, 100) ** 2 and F(25, 24) > F(10416, 10000) and (1 + F(2403, 100)) / 24 < F(1043, 1000))

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
