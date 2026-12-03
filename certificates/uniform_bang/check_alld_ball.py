#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of the numbers in the proof of
Proposition prop:alld of Paper I (paper1/main_short.tex), ball version: C(n,d) lambda_d(n) >= 1 + 1/600 for all d >= 2.
Parameters: eta = 1/600, s0 = 1/4 (so c0 = sqrt(15)/4), ball radius r = 1/10, threshold t_min = 9/50.
The proof is by hand; this script only confirms its arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
eta = F(1, 600); s0 = F(1, 4); r = F(1, 10); tmin = F(9, 50)
c_lo, c_hi = F(968, 1000), F(9683, 10000)              # bounds for c0 = sqrt(15)/4 = sqrt(1 - s0^2)
chk('c_lo^2 < 1 - s0^2 = 15/16 < c_hi^2', c_lo**2 < 1 - s0**2 < c_hi**2)
eps_max = (1 + eta) / 3                                # K >= d+1 >= 3
chk('eps_max = 601/1800', eps_max == F(601, 1800))
# t_* = c0 (1-r) - r - s0 - eps is increasing in c0 and decreasing in eps
tstar_lo = c_lo * (1 - r) - r - s0 - eps_max
chk('t_* >= 8429/45000', tstar_lo == F(8429, 45000))
chk('t_* > t_min = 9/50 > 0', tstar_lo > tmin > 0)
# gamma = (r - eta/(1-c0))/(1+eta) is decreasing in c0
gamma_lo = (r - eta / (1 - c_hi)) / (1 + eta)
chk('gamma >= 9020/190517', gamma_lo == F(9020, 190517))
chk('gamma > 47/1000', gamma_lo > F(47, 1000))
q = 4 * eta / (1 + eta) / tmin**2
chk('q = 10000/48681 < 206/1000 <= 1', q == F(10000, 48681) and q < F(206, 1000) <= 1)
chk('q^2 < 425/10000 < 47/1000 < gamma', q**2 < F(425, 10000) < F(47, 1000) < gamma_lo)
for name, v in ok: print('%-60s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
