#!/usr/bin/env python3
"""EXACT rational check (Python Fractions) of the numerical conditions in Proposition II(b) of NOTES.md
(points in R B^d, d >= 9): t0 = 9/10, w0 = 1/100, r1 = 2/5, s0 = 2/(5R), eta = 4/(625 R^3), R >= 1.
Every condition is reduced to a statement that is monotone in R (checked symbolically below) and verified at R = 1.
c0 = sqrt(1 - s0^2) is only used through the rational bound c0 >= 4582/5000 (as (4582/5000)^2 < 21/25)."""
from fractions import Fraction as Fr

t0, w0, r1 = Fr(9, 10), Fr(1, 100), Fr(2, 5)
c0_low = Fr(4582, 5000)
assert c0_low ** 2 <= Fr(21, 25)          # c0^2 = 1 - s0^2 >= 1 - 4/25 = 21/25 for R >= 1
# (1) Z_+ inside the ball
assert (t0 + w0) ** 2 + r1 ** 2 <= 1, (t0 + w0) ** 2 + r1 ** 2
# (2) shallow hyperplanes avoid {t <= 0} in R B^d: need eps < c0 t0 - s0 (r1 + R), where
#     s0 (r1 + R) = 4/(25 R) + 2/5 <= 14/25 for R >= 1 (decreasing in R), and eps <= (1 + eta)/(d + 1) <= (1 + 4/625)/10.
margin = c0_low * t0 - Fr(14, 25)
eps_max = (1 + Fr(4, 625)) / 10
assert eps_max < margin, (eps_max, margin)
# (3) eta f_B <= 1/2: f_B = 1/(r1 s0 (1 - c0)) and 1 - c0 >= s0^2/2, so f_B <= 2/(r1 s0^3) = 625 R^3/8 (exact identity)
R = Fr(1)  # the product eta * 625 R^3 / 8 does not depend on R
s0 = Fr(2, 5) / R
fB_bound = 2 / (r1 * s0 ** 3)
assert fB_bound == Fr(625, 8) * R ** 3
eta = Fr(4, 625) / R ** 3
assert eta * fB_bound == Fr(1, 2)
# (4) beta0 = w0 c0 (1 - eta f_B) / (2 (1 + eta)) > 2^-9 (eta <= 4/625 for R >= 1, so this is the worst case)
beta0_low = w0 * c0_low * Fr(1, 2) / (2 * (1 + Fr(4, 625)))
assert beta0_low > Fr(1, 2 ** 9), (float(beta0_low), 2 ** -9)
print('all conditions hold; margin =', float(margin), 'eps_max =', float(eps_max), 'beta0 >=', float(beta0_low),
      '> 2^-9 =', 2 ** -9)
