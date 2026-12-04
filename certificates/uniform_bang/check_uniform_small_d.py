#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of the numbers in the proof of
Proposition prop:uniform of Paper I (paper1/main_short.tex), second parameter set (added 2026-12-04):
C(n,d) lambda_d(n) >= 1 + 1/300 for 3 <= d <= 10 (the proof works for every d >= 3).
Parameters: eta = 1/300, d0 = 3, s0 = 6/25 (so c0 = sqrt(589)/25), ball radius r = 6/25.
Both conditions get easier as d grows (eps_max = (1+eta)/(d+1) decreases, 2^{-d} decreases), so d0 = 3 is the
binding case. The proof is by hand; this script only confirms its arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
eta = F(1, 300); d0 = 3; s0 = F(6, 25); r = F(6, 25)
c_lo, c_hi = F(97, 100), F(2427, 2500)                 # bounds for c0 = sqrt(589)/25 = sqrt(1 - s0^2)
chk('1 - s0^2 = 589/625', 1 - s0**2 == F(589, 625))
chk('c_lo^2 < 589/625 < c_hi^2', c_lo**2 < 1 - s0**2 < c_hi**2)
eps_max = (1 + eta) / (d0 + 1)                         # K >= d+1 >= 4
chk('eps_max = 301/1200', eps_max == F(301, 1200))
tstar_lo = c_lo * (1 - r) - r - s0 - eps_max
chk('t_* >= 191/30000 > 0', tstar_lo == F(191, 30000) and tstar_lo > 0)
gamma_lo = (r - eta / (1 - c_hi)) / (1 + eta)
chk('gamma >= 2756/21973', gamma_lo == F(2756, 21973))
chk('gamma > 2^-3 >= 2^-d for d >= 3', gamma_lo > F(1, 2**d0))
for d in range(d0, 11):                                # explicit, although monotone in d
    e = (1 + eta) / (d + 1)
    chk('d=%d: t_* > 0 and gamma > 2^-d' % d, c_lo * (1 - r) - r - s0 - e > 0 and gamma_lo > F(1, 2**d))
for name, v in ok: print('%-60s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
