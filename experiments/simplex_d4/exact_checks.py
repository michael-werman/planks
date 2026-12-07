#!/usr/bin/env python3
"""EXACT checks of the numerical constants in proof.md (sympy exact simplification and Python Fractions; no floating
point is used for any verdict; floats are printed only for orientation).

E1  sin(pi/10) = (sqrt5 - 1)/4, cos(pi/5) = (1 + sqrt5)/4                                  (sympy, exact)
E2  r_5 := s cos(pi/5)/(1 + cos(pi/5)) = s/sqrt5 = (5 - sqrt5)/20; slack 2 cos(pi/5) s = 1/2   (sympy, exact)
E3  sin(b-a) v(c) = sin(b-c) v(a) + sin(c-a) v(b) for v(t) = (cos t, sin t)                  (sympy, symbolic)
E4  sin(3x) = 3 sin x - 4 sin^3 x  (so g_1 = 3 - 4 s^2) and (g-1)/(g+1) = cos(pi/K)/(1+cos(pi/K)) for g = 1 + 2cos(pi/K)
E5  W'(t) >= 0  <=>  (s + K t)(K s + t) <= K   (algebra; sympy)
E6  W_5(3/5) > 0.27, via W_5(3/5) >= -pi + 4 sqrt(1 - (s + 3/5)^2) + 6 (3/5 - s), with rational bounds s < 0.309017,
    pi < 3.1416                                                                                (Fractions, exact)
E7  general K >= 3: 3 pi (K+1) <= 8 K^{3/2} (K = 3 exactly; derivative 12 sqrt K - 3 pi > 0)  (Fractions, exact)
E8  s_K + 3/5 < 1 for K = 4, 5                                                               (exact)
Not checked here (proved by hand in proof.md, and checked by the referee): r_K < s/2 (as cos(pi/K) < 1), and the
general-K identities for g_i (sum-to-product), g_i >= 1 + 2cos(pi/K) and 1 - 2s^2 = cos(pi/K); E2-E4 check K = 5.
Usage: python3 -I -B exact_checks.py
"""
from fractions import Fraction as F
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

r5 = sp.sqrt(5)
s = sp.sin(sp.pi / 10); c5 = sp.cos(sp.pi / 5)
check('E1 sin(pi/10) = (sqrt5-1)/4', sp.simplify(s - (r5 - 1) / 4) == 0)
check('E1 cos(pi/5) = (1+sqrt5)/4', sp.simplify(c5 - (1 + r5) / 4) == 0)
S = (r5 - 1) / 4; C = (1 + r5) / 4
rK = S * C / (1 + C)
check('E2 r_5 = s/sqrt5', sp.simplify(rK - S / r5) == 0)
check('E2 r_5 = (5 - sqrt5)/20', sp.simplify(rK - (5 - r5) / 20) == 0)
check('E2 Step-2 slack at the pencil 2 cos(pi/5) s = 1/2', sp.simplify(2 * C * S - sp.Rational(1, 2)) == 0)
# the Step-2 inequality of the proposition at K = 5: (g-1)s - (g+1)(M+alpha) >= 0 iff M+alpha <= r_5
g = 1 + 2 * C
check('E2 (g-1)s/(g+1) = r_5 for g = 1 + 2cos(pi/5)', sp.simplify((g - 1) * S / (g + 1) - rK) == 0)
print('     r_5 =', sp.N(rK, 12), ' s =', sp.N(S, 12))

a, b, cc, x = sp.symbols('a b c x', real=True)
v = lambda t: sp.Matrix([sp.cos(t), sp.sin(t)])
expr = sp.sin(b - a) * v(cc) - sp.sin(b - cc) * v(a) - sp.sin(cc - a) * v(b)
check('E3 sine identity for unit vectors', all(sp.simplify(sp.expand_trig(e)) == 0 for e in expr))
# instance used: a = k pi/K, b = (k+K-1) pi/K, c = (k+i) pi/K, K = 5, i = 1, 2, 3 at k = 0 (exact radicals)
for i in (1, 2, 3):
    K = 5
    lhs = sp.sin(sp.pi / K) * v(i * sp.pi / K)
    rhs = sp.sin((i + 1) * sp.pi / K) * v(0) + sp.sin(i * sp.pi / K) * v((K - 1) * sp.pi / K)
    check(f'E3 K=5 i={i}: sin(pi/5) q_i = sin((i+1)pi/5) q_0 + sin(i pi/5) q_4', all(sp.simplify(e) == 0 for e in lhs - rhs))
    gam = sp.sin((i + 1) * sp.pi / K) / sp.sin(sp.pi / K); gam2 = sp.sin(i * sp.pi / K) / sp.sin(sp.pi / K)
    gi = sp.simplify(gam + gam2)
    dg = sp.simplify(gi - (1 + 2 * C))   # exact: 0 for i = 1, 3 and (sqrt5 - 1)/2 > 0 (as 5 > 1) for i = 2
    check(f'E3 K=5 i={i}: gam + gam2 = sin((2i+1)pi/10)/s >= g_1', sp.simplify(gi - sp.sin((2 * i + 1) * sp.pi / 10) / s) == 0
          and (dg == 0 or sp.simplify(dg - (sp.sqrt(5) - 1) / 2) == 0))
check('E4 sin 3x = 3 sin x - 4 sin^3 x', sp.simplify(sp.expand_trig(sp.sin(3 * x)) - 3 * sp.sin(x) + 4 * sp.sin(x) ** 3) == 0)
Kc = sp.symbols('K', positive=True)
cK = sp.symbols('cK', positive=True)
gg = 1 + 2 * cK
check('E4 (g-1)/(g+1) = cK/(1+cK)', sp.simplify((gg - 1) / (gg + 1) - cK / (1 + cK)) == 0)

t, ss = sp.symbols('t s', real=True)
lhs = (Kc + 1) ** 2 * (1 - (ss + t) ** 2) - (Kc - 1) ** 2 * (1 - (ss - t) ** 2)
check('E5 (K+1)^2(1-(s+t)^2) - (K-1)^2(1-(s-t)^2) = 4[K - (s+Kt)(Ks+t)]',
      sp.expand(lhs - 4 * (Kc - (ss + Kc * t) * (Kc * ss + t))) == 0)

# E6: exact rational bounds
s_hi = F(309017, 10 ** 6)
check('E6 s = (sqrt5-1)/4 < 0.309017  (5 < (4 s_hi + 1)^2)', 5 < (4 * s_hi + 1) ** 2)
pi_hi = F(31416, 10 ** 4)
X = 1 - (s_hi + F(3, 5)) ** 2           # lower bound for 1 - (s + 3/5)^2 (decreasing in s)
Y = pi_hi - 6 * (F(3, 5) - s_hi)        # need 4 sqrt(X) > Y
check('E6 Y > 0 and 16 X > Y^2  (so W_5(3/5) > 0)', Y > 0 and 16 * X > Y * Y)
lb_sq = 16 * X                          # (4 sqrt X)^2
print('     W_5(3/5) lower bound ~ %.4f' % (float(lb_sq) ** 0.5 - float(Y)))
check('E6 16 X > (Y + 27/100)^2  (so W_5(3/5) > 0.27)', 16 * X > (Y + F(27, 100)) ** 2)
check('E6 3/5 < 1 - s  (s + 3/5 < 1)', F(3, 5) + s_hi < 1)

# E7 general K
pi_hi2 = F(22, 7)
check('E7 K=3: (3 pi (K+1))^2 < (8 K^{3/2})^2 = 64 K^3 (pi < 22/7)', (3 * pi_hi2 * 4) ** 2 < 64 * 27)
check('E7 derivative: 12 sqrt K - 3 pi >= 12 - 3 pi > 0 for K >= 1 (pi < 22/7)', 12 > 3 * pi_hi2)
# E8
check('E8 s_4 + 3/5 < 1 (s_4 = sin(pi/8) < 0.382684 < 2/5)', F(382684, 10 ** 6) < F(2, 5))
q8 = F(382684, 10 ** 6)                 # (2 - sqrt2)/4 < q8^2  <=>  2 - 4 q8^2 < sqrt2  <=>  (2 - 4 q8^2)^2 < 2 (as 2 - 4 q8^2 > 0)
check('E8 sin(pi/8)^2 = (2 - sqrt2)/4 < 0.382684^2', sp.simplify(sp.sin(sp.pi / 8) ** 2 - (2 - sp.sqrt(2)) / 4) == 0
      and 2 - 4 * q8 ** 2 > 0 and (2 - 4 * q8 ** 2) ** 2 < 2)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
