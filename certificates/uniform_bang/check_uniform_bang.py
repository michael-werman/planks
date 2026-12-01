#!/usr/bin/env python3
"""EXACT certificate (Python Fractions/ints only) for the parameter conditions of the uniform improvement of Bang's
bound (Paper I, Proposition prop:uniform): with the cylinder Z = {a <= t <= a+h, |x_perp| <= r} and split
s0 = sin psi0, the conditions
  (Z in B)      (a+h)^2 + r^2 <= 1,
  (Lemma)       eps* := c0 a - s0 (1 + r) > (1 + gamma)/(d0 + 1),
  (Ball)        beta := h c0 (1 - gamma f_B) / (2 (1 + gamma)) > 2^{-d0},  f_B := 1/(r s0 (1 - c0)),  gamma f_B < 1,
hold at d = d0; both are monotone in d (the right-hand sides decrease), so they hold for every d >= d0.
c0 = cos psi0 = sqrt(1 - s0^2) is irrational; we use rational bounds c0_lo <= c0 <= c0_hi, certified by squaring, and
plug in the bound that makes each condition harder (c0_lo in eps* and in h c0, c0_hi in 1 - c0 inside f_B).
Also checks Theorem A's side: 0.075/sqrt(d) > gamma for 4 <= d <= d0 (i.e. 0.075^2 > gamma^2 d0), and c_2, c_3 > gamma.
Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
a, h, r, s0 = F(9, 10), F(1, 100), F(2, 5), F(1, 2)
gamma, d0 = F(1, 50), 12
c0_lo, c0_hi = F(433, 500), F(8661, 10000)
checks = []
checks.append(('c0_lo^2 <= 1 - s0^2 <= c0_hi^2', c0_lo ** 2 <= 1 - s0 ** 2 <= c0_hi ** 2))
checks.append(('(a+h)^2 + r^2 <= 1 (Z in B)', (a + h) ** 2 + r ** 2 <= 1))
eps_star = c0_lo * a - s0 * (1 + r)
checks.append(('eps* >= c0_lo a - s0(1+r) > (1+gamma)/(d0+1)', eps_star > (1 + gamma) / (d0 + 1)))
fB = 1 / (r * s0 * (1 - c0_hi))           # upper bound for f_B
checks.append(('gamma f_B < 1', gamma * fB < 1))
beta = h * c0_lo * (1 - gamma * fB) / (2 * (1 + gamma))   # lower bound for beta
checks.append(('beta > 2^-d0', beta > F(1, 2 ** d0)))
checks.append(('Theorem A side: 0.075^2 > gamma^2 * d0  (c_d > 0.075/sqrt d > gamma for d <= d0)', F(75, 1000) ** 2 > gamma ** 2 * d0))
checks.append(('Theorem A side: c_2 > 0.0535 > gamma, c_3 > 0.0714 > gamma', F(535, 10000) > gamma and F(714, 10000) > gamma))
print('parameters: a=%s h=%s r=%s s0=%s gamma=%s d0=%d; c0 in [%s, %s]' % (a, h, r, s0, gamma, d0, c0_lo, c0_hi))
print('eps* >= %s = %.6f; (1+gamma)/(d0+1) = %s = %.6f' % (eps_star, float(eps_star), (1 + gamma) / (d0 + 1), float((1 + gamma) / (d0 + 1))))
print('f_B <= %s = %.4f; beta >= %s = %.6g; 2^-d0 = %.6g' % (fB, float(fB), beta, float(beta), 2.0 ** -d0))
for name, ok in checks: print('%-95s %s' % (name, ok))
ok = all(c for _, c in checks)
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
