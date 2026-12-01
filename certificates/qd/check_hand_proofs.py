#!/usr/bin/env python3
"""Exact confirmation (Python ints/Fractions; no floating point in any decision) of the numbers in the HAND proofs of
Paper I that replaced earlier computer checks (iteration of 2026-12-01): Lemma lem:B-seed (residues mod 56), the seed
(6,20) of Proposition prop:B-product(c), the cubics for c_2, c_3 (Theorem A) and lambda_2(4) > 0.177 (Open problem
op:small), and the numerical steps of Proposition prop:A-qd (q_4, q_5, the uniform bound for d >= 5).
These proofs are by hand; this script only confirms their arithmetic. Exit status 0 iff all checks pass."""
from fractions import Fraction as F
from itertools import combinations
import sys
ok = []
def chk(name, cond): ok.append((name, bool(cond)))
# Lemma B-seed: listed representations mod 56
A = [0, 1, 12, 15, 22, 29, 32, 43, 44, 48, 50, 52]
lst = {0:(12,44),2:(15,43),3:(15,44),4:(12,48),5:(29,32),6:(12,50),7:(15,48),8:(12,52),9:(15,50),10:(22,44),11:(15,52),
       14:(22,48),17:(29,44),18:(22,52),19:(32,43),20:(32,44),21:(29,48),24:(32,48),25:(29,52),26:(32,50),27:(12,15),28:(32,52),
       31:(43,44),34:(12,22),35:(43,48),36:(44,48),37:(15,22),38:(44,50),39:(43,52),40:(44,52),41:(12,29),42:(48,50),46:(50,52),
       47:(15,32),54:(22,32),55:(12,43)}
chk('36 listed representations correct, distinct elements of A', all(a != b and a in A and b in A and (a + b) % 56 == r for r, (a, b) in lst.items()) and len(lst) == 36)
cov = set(lst) | {b % 56 for b in A if b != 0} | {(b + 1) % 56 for b in A if b not in (0, 1)}
chk('listed + 0+b + 1+b cover Z_56', cov == set(range(56)))
# seed (6,20)
S = [1, 4, 6, 7, 8, 15]
sums = sorted(sum(c) for c in combinations(S, 3))
chk('3-sums of {1,4,6,7,8,15} are 11..30', sums == list(range(11, 31)))
chk('27*20/216 = 5/2 and 20/216 = 5/54', F(27*20, 216) == F(5, 2) and F(20, 216) == F(5, 54))
# cubics for c_2, c_3 and lambda_2(4)
p2 = lambda c: 5*c**3 + 30*c**2 + 297*c
p3 = lambda c: 5*c**3 + 36*c**2 + 417*c
chk('c_2 in (0.0535, 0.0536)', p2(F(535, 10000)) < 16 < p2(F(536, 10000)))
chk('c_3 in (0.0714, 0.0715)', p3(F(714, 10000)) < 30 < p3(F(715, 10000)))
r = F(177, 1000)
chk('30 r^3 + 33 r^2 + 174 r < 32 at r = 0.177', 30*r**3 + 33*r**2 + 174*r < 32)
# Prop A-qd numbers
pi_hi = F(31416, 10000)   # pi < 3.1416
chk('(511+66pi+12pi^2)/3 < 16.7012^2 (pi < 3.1416)', (511 + 66*pi_hi + 12*pi_hi**2) / 3 < F(167012, 10000)**2)
chk('2/(11 + 2*3.1416 + 16.7012) > 0.05885', F(2) / (11 + 2*pi_hi + F(167012, 10000)) > F(5885, 100000))
chk('39.51^2 > 1561 and 4/(41+39.51) > 0.04968', F(3951, 100)**2 > 1561 and F(4) / (41 + F(3951, 100)) > F(4968, 100000))
chk('L_4 = 24*1.05885 = 63531/2500, L_5 = 120*1.04968 = 78726/625', 24*F(105885, 100000) == F(63531, 2500) and 120*F(104968, 100000) == F(78726, 625))
chk('kappa = sqrt(pi/2) < 1.2534 (as 2*1.2534^2 > 3.1416)', 2*F(12534, 10000)**2 > pi_hi)
k = F(12534, 10000); c = F(8, 100)
chk('1 - c kappa > 0.8997', 1 - c*k > F(8997, 10000))
chk('4/3 - 1/0.8997 > 0.2218 = 2.7725 * 0.08', F(4, 3) - 1 / F(8997, 10000) > F(2218, 10000) and F(27725, 10000)*c == F(2218, 10000))
chk('at xi = sqrt3: 4.80^2 < 3 * 2.7725^2 (so 2.7725 sqrt3 > 4.80) and 4.80 + 10/4 > 7', F(48, 10)**2 < 3*F(27725, 10000)**2 and F(48, 10) + F(10, 4) > 7)
chk('3/256 < 0.11^2 and 20*0.11 < 2.7725', F(3, 256) < F(11, 100)**2 and 20*F(11, 100) < F(27725, 10000))
for name, v in ok: print('%-90s %s' % (name, v))
allok = all(v for _, v in ok)
print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
sys.exit(0 if allok else 1)
