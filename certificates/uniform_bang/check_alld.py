#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of the numbers in the proof of the
proposition 'C(n,d) lambda_d(n) >= 1 + 1/800 for all d >= 2' (draft: experiments/lower_bound/all_d/prop_alld.tex).
The proof is by hand; this script only confirms its arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
eta = F(1, 800); s0 = F(1, 4); r1 = F(6, 25); w0 = F(2, 25); t0 = F(89, 100)
c_lo, c_hi = F(968, 1000), F(9683, 10000)          # bounds for c0 = sqrt(15)/4
chk('c_lo^2 < 15/16 < c_hi^2', c_lo**2 < F(15, 16) < c_hi**2)
chk('(t0+w0)^2 + r1^2 = 0.9985 <= 1', (t0 + w0)**2 + r1**2 == F(9985, 10000) and (t0 + w0)**2 + r1**2 <= 1)
eps_max = (1 + eta) / 3
chk('eps_max = 801/2400', eps_max == F(801, 2400))
tau_lo = c_lo * t0 - s0 * (1 + r1) - eps_max        # tau is increasing in c0 and decreasing in eps
tau0 = F(2177, 10000)
chk('tau >= c_lo t0 - s0(1+r1) - 801/2400 > tau0 = 0.2177', tau_lo > tau0)
fB_hi = 1 / (r1 * s0 * (1 - c_hi))                  # f_B = 1/(r1 s0 (1-c0)) is increasing in c0
chk('r1 s0 = 0.06 and 1 - c_hi = 0.0317', r1 * s0 == F(6, 100) and 1 - c_hi == F(317, 10000))
chk('f_B < 525.8', fB_hi < F(5258, 10))
chk('f_B eta < 0.6573', fB_hi * eta < F(6573, 10000))
beta_lo = w0 * c_lo * (1 - fB_hi * eta) / (2 * (1 + eta))
chk('beta > 0.08 * 0.968 * 0.3427 / (2 * 1.00125) > 0.01325',
    beta_lo > w0 * c_lo * F(3427, 10000) / (2 * (1 + eta)) > F(1325, 100000))
x = 4 * eta / ((1 + eta) * tau0**2)
chk('x = 0.005/(1.00125 tau0^2) < 0.1054 <= 1', x < F(1054, 10000) and x <= 1 and 4 * eta == F(5, 1000))
chk('x^2 < 0.01112 < 0.01325 < beta', x**2 < F(1112, 100000) < F(1325, 100000) < beta_lo)
for name, v in ok: print('%-75s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
