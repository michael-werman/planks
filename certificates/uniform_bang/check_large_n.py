#!/usr/bin/env python3
"""Exact confirmation (Python Fractions; no floating point in any decision) of the numbers in the proof of
Corollary cor:bang-large-n of Paper I (paper1/main_short.tex): if K = C(n,d) >= K0 = 1000, then
  K lambda_d(n) >= 1 + 1/180 for all d >= 2   (proof of Proposition prop:alld, one pole, heights concentrate),
  K lambda_d(n) >= 1 + 1/90  for d >= 3       (proof of Proposition prop:uniform, both poles, d0 = 3),
  K lambda_d(n) >= 1 + 1/40  for d >= 11      (proof of Proposition prop:uniform, both poles, d0 = 11).
The proofs are those of the two propositions with eps <= (1+eta)/K0 in place of eps <= (1+eta)/(d+1); this script
only confirms the arithmetic.  Lemma lem:pole: c0 = sqrt(1-s0^2), t_* = (1-r)c0 - r - s0 - eps,
gamma = (r - eta/(1-c0))/(1+eta).  t_* increases with c0 and decreases with eps; gamma decreases with c0.
Exit status 0 iff all checks pass."""
from fractions import Fraction as F
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
K0 = 1000

def c_bounds(s0, c_lo, c_hi, label):
    chk(f'{label}: c_lo^2 < 1 - s0^2 < c_hi^2', c_lo**2 < 1 - s0**2 < c_hi**2)

# (1) all d >= 2: eta = 1/180, s0 = 33/100, r = 7/50, threshold t_min = 17/50 (points with t_p - m0 >= t_min)
eta, s0, r, tmin = F(1, 180), F(33, 100), F(7, 50), F(17, 50)
c_lo, c_hi = F(9439, 10000), F(944, 1000)            # c0 = sqrt(1 - 0.1089) = sqrt(0.8911) = 0.94398...
c_bounds(s0, c_lo, c_hi, 'alld')
eps_max = (1 + eta) / K0
tstar = c_lo * (1 - r) - r - s0 - eps_max
chk('alld: t_* > t_min > 0', tstar > tmin > 0)
gamma = (r - eta / (1 - c_hi)) / (1 + eta)
q = 4 * eta / (1 + eta) / tmin**2
chk('alld: 0 < q <= 1', 0 < q <= 1)
chk('alld: q^2 < gamma', q**2 < gamma)
print(f'alld: t_* >= {tstar} ({float(tstar):.5f}), gamma >= {gamma} ({float(gamma):.5f}), q = {q}, q^2 = {float(q*q):.5f}  [floats for display only]')

# (2) d >= 3: eta = 1/90, s0 = 41/100, r = 13/50, need t_* > 0 and gamma > 2^-3
eta, s0, r = F(1, 90), F(41, 100), F(13, 50)
c_lo, c_hi = F(9120, 10000), F(9121, 10000)          # c0 = sqrt(1 - 0.1681) = sqrt(0.8319) = 0.91208...
c_bounds(s0, c_lo, c_hi, 'd>=3')
eps_max = (1 + eta) / K0
tstar = c_lo * (1 - r) - r - s0 - eps_max
gamma = (r - eta / (1 - c_hi)) / (1 + eta)
chk('d>=3: t_* > 0', tstar > 0)
chk('d>=3: gamma > 1/8', gamma > F(1, 8))
print(f'd>=3: t_* >= {tstar} ({float(tstar):.5f}), gamma >= {gamma} ({float(gamma):.5f})  [floats for display only]')

# (3) d >= 11: eta = 1/40, s0 = 12/25, r = 21/100, need t_* > 0 and gamma > 2^-11
eta, s0, r = F(1, 40), F(12, 25), F(21, 100)
c_lo, c_hi = F(8772, 10000), F(8773, 10000)          # c0 = sqrt(1 - 0.2304) = sqrt(0.7696) = 0.87727...
c_bounds(s0, c_lo, c_hi, 'd>=11')
eps_max = (1 + eta) / K0
tstar = c_lo * (1 - r) - r - s0 - eps_max
gamma = (r - eta / (1 - c_hi)) / (1 + eta)
chk('d>=11: t_* > 0', tstar > 0)
chk('d>=11: gamma > 1/2048', gamma > F(1, 2048))
print(f'd>=11: t_* >= {tstar} ({float(tstar):.5f}), gamma >= {gamma} ({float(gamma):.6f})  [floats for display only]')

for name, v in ok: print('%-60s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
