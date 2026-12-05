#!/usr/bin/env python3
"""EXACT ARITHMETIC (Python ints / fractions.Fraction). Re-check of the one numerical input of Step 1 of
prop:window for offsets up to 3/5 (experiments/simplex_d3/local_lemma.md, "Addendum: Step 1 for offsets up to 3/5",
refereed; there it was checked with mpmath interval arithmetic):

    h(3/5) > 0,   h(M) = pi - 3 arcsin(s + M) - 5 arcsin(s - M),   s = sin(pi/8).

Method: for y in [0,1], arcsin(s + 3/5) = pi/2 - arcsin(z1) with z1 = sqrt(1 - (s + 3/5)^2), and
arcsin(s - 3/5) = -arcsin(z2), z2 = 3/5 - s > 0, so h(3/5) = -pi/2 + 3 arcsin(z1) + 5 arcsin(z2).
Lower bounds: arcsin(z) >= sum_{n<=N} (2n)!/(4^n n!^2 (2n+1)) z^(2n+1) (all terms positive, z > 0), arcsin increasing,
z1 decreasing in s and z2 decreasing in s (so s is replaced by the rational upper bound S_HI);
upper bound for pi from Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239), the arctan series being alternating
with decreasing terms (partial sums ending with a + term are upper bounds, with a - term lower bounds).
Also checks s + 3/5 < 1 (all caps of Step 1 are defined).
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact as E


def arctan_bounds(x, N=30):
    lo = hi = None; S = Fr(0)
    for n in range(N):
        S += Fr((-1) ** n) * x ** (2 * n + 1) / (2 * n + 1)
        if n % 2 == 0:
            hi = S
        else:
            lo = S
    return lo, hi


def asin_lo(z, N=40):
    S = Fr(0); c = Fr(1)   # c_n = (2n)!/(4^n n!^2)
    for n in range(N):
        S += c * z ** (2 * n + 1) / (2 * n + 1)
        c = c * (2 * n + 1) / (2 * n + 2)
    return S


a5lo, a5hi = arctan_bounds(Fr(1, 5))
a239lo, a239hi = arctan_bounds(Fr(1, 239))
PI_HI = 16 * a5hi - 4 * a239lo
PI_LO = 16 * a5lo - 4 * a239hi
assert PI_LO < PI_HI
M = Fr(3, 5)
if not E.S_HI + M < 1:
    sys.exit('FAIL: s + 3/5 >= 1')
z1lo = E.sqrt_down(1 - (E.S_HI + M) ** 2)
z2lo = M - E.S_HI
assert z1lo > 0 and z2lo > 0
hlo = -PI_HI / 2 + 3 * asin_lo(z1lo) + 5 * asin_lo(z2lo)
print('pi in [%.15f, %.15f]' % (PI_LO, PI_HI))
print('h(3/5) >= %s = %.12f' % ('(exact rational lower bound)', float(hlo)))
if hlo <= 0:
    sys.exit('FAIL')
print('OK: h(3/5) > 0 (exact)')
