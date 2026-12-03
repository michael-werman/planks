#!/usr/bin/env python3
"""Exact check (Fractions) whether prop:uniform's numbers also work for d = 11 with the paper's parameters
eta = 1/50, s0 = 1/2, r = 3/20 (same bounds for c0 = sqrt(3)/2 as the certificate check_uniform_ball.py).
For d >= d0: K = C(n,d) >= d+1 >= d0+1, so eps <= (1+eta)/(d0+1); need t_* > 0 and gamma > 2^{-d0}."""
from fractions import Fraction as F
eta, s0, r = F(1, 50), F(1, 2), F(3, 20)
c_lo, c_hi = F(433, 500), F(8661, 10000)
assert c_lo**2 < 1 - s0**2 < c_hi**2
for d0 in (12, 11, 10):
    eps_max = (1 + eta) / (d0 + 1)
    tstar_lo = c_lo * (1 - r) - r - s0 - eps_max
    gamma_lo = (r - eta / (1 - c_hi)) / (1 + eta)
    print('d0=%d  eps_max=%s  t_*>=%s (%s)  gamma>=%s  gamma>2^-d0: %s' % (
        d0, eps_max, tstar_lo, tstar_lo > 0, gamma_lo, gamma_lo > F(1, 2**d0)))
