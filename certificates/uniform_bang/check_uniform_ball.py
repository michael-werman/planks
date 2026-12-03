#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of the numbers in the proof of
Proposition prop:uniform of Paper I (paper1/main_short.tex), ball version: C(n,d) lambda_d(n) >= 1 + 1/50 for d >= 11.
Parameters: eta = 1/50, d0 = 11 (was 12 before 2026-12-03), s0 = 1/2 (so c0 = sqrt(3)/2), ball radius r = 3/20.
Both conditions get easier as d grows (eps_max = (1+eta)/(d+1) decreases, 2^{-d} decreases).
The proof is by hand; this script only confirms its arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
eta = F(1, 50); d0 = 11; s0 = F(1, 2); r = F(3, 20)
c_lo, c_hi = F(433, 500), F(8661, 10000)               # bounds for c0 = sqrt(3)/2 = sqrt(1 - s0^2)
chk('c_lo^2 < 1 - s0^2 = 3/4 < c_hi^2', c_lo**2 < 1 - s0**2 < c_hi**2)
eps_max = (1 + eta) / (d0 + 1)                         # K >= d+1 >= 12
chk('eps_max = 17/200', eps_max == F(17, 200))
tstar_lo = c_lo * (1 - r) - r - s0 - eps_max
chk('t_* >= 11/10000 > 0', tstar_lo == F(11, 10000) and tstar_lo > 0)
gamma_lo = (r - eta / (1 - c_hi)) / (1 + eta)
chk('gamma >= 5/8034', gamma_lo == F(5, 8034))
chk('gamma > 2^-11 >= 2^-d for d >= 11', gamma_lo > F(1, 2**d0))
for name, v in ok: print('%-60s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
