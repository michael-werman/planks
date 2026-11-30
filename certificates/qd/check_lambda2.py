"""Exact check of the lower bounds lambda_2(3) > 0.3511 and lambda_2(4) > 0.1770 (Paper I, Open problem 2).

For d = 2 the finite-n bound of Proposition A-quant reads K*rho >= 1 + g_2(rho) with K = binom(n,2) and
g_2(rho) = ((1 - rho^2)/3) / (5 + rho + 5 rho^2/6). F(K, r) = K r - 1 - g_2(r) is strictly increasing on [0, 1]
(g_2 is strictly decreasing there), so F(K, r0) < 0 forces rho > r0 for every admissible rho < 1, and rho >= 1 > r0
trivially; hence lambda_2(n) >= r0. Exact rational arithmetic (fractions.Fraction); exit status 0 iff all checks pass.
"""
from fractions import Fraction as Fr
import sys

def g2(r):
    return ((1 - r * r) / 3) / (5 + r + Fr(5, 6) * r * r)

def F(K, r):
    return K * r - 1 - g2(r)

checks = [  # (n, K, r0, claimed bound)
    (3, 3, Fr(35119, 100000), Fr(3511, 10000)),
    (4, 6, Fr(177009, 1000000), Fr(1770, 10000)),
]
ok = True
for n, K, r0, claim in checks:
    v = F(K, r0)
    good = v < 0 and r0 > claim
    ok &= good
    print(f"n={n} K={K} r0={r0} F={v} ({float(v):.3e}) => lambda_2({n}) >= {r0} > {claim}: {'PASS' if good else 'FAIL'}")
# monotonicity of g_2 on [0,1]: numerator decreasing, denominator increasing and positive (both exact facts); spot check
grid = [Fr(i, 100) for i in range(101)]
mono = all(g2(a) > g2(b) for a, b in zip(grid, grid[1:]))
ok &= mono
print("g_2 strictly decreasing on the grid 0,0.01,...,1:", "PASS" if mono else "FAIL")
sys.exit(0 if ok else 1)
