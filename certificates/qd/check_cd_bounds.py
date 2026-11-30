"""EXACT checks (Python ints/Fractions; no floats in any decision) for the proposed replacement of the c_d bounds in
paper1/main.tex (Theorem A, proof of Theorem A(b)). Floats appear only in printed values.
Claims checked (rho_bar = 10/(9(d+1)), e = rho_bar + 5 rho_bar^2/6):
 (1) e/3 <= (1060/2187)/(d+1) < 1/(2(d+1))  and  rho_bar^2/9 = (100/729)/(d+1)^2 < 1/(7(d+1)^2), for d >= 2;
 (2) c_2 > 0.0535 and c_3 > 0.0714 (re-check of h_2(0.0535) > 0, h_3(0.0714) > 0), and 2*0.0535^2, 3*0.0714^2 > 0.075^2;
 (3) d^3 - (d+1)^2 (d-2) = 3d + 2 (so sqrt(d/(d-2)) >= (d+1)/d), as polynomials;
 (4) 0.08(2d+1)/(2d) - 1/(14(d+1)) - 0.075 = (7d^2 - 37d + 56)/(1400 d (d+1)) as rational functions, and
     37^2 - 4*7*56 < 0 (so the right side is > 0 for all real d > 0);
 (5) end-to-end, d = 4..5000: 0.08*s_lo*(1 - 1/(2(d+1))) - t_hi/(7(d+1)^2) > 0.075 with rationals
     s_lo <= sqrt(d/(d-2)), t_hi >= sqrt(d) (from integer square roots) -- redundant with (3),(4), a sanity check;
 (6) for d = 2..5000 directly: e/3 < 1/(2(d+1)) and rho_bar^2/9 < 1/(7(d+1)^2) (redundant with (1)).
Command: python3 check_cd_new.py"""
from fractions import Fraction as F
from math import isqrt
import sys, time
t0 = time.time(); ok = True
def report(name, cond):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name)

# (1)
rmax = F(10, 27)                                  # rho_bar <= 10/27 for d >= 2
k1 = F(10, 9) * (1 + F(5, 6) * rmax) / 3           # e/3 <= k1/(d+1), since e = rho_bar (1 + 5 rho_bar/6)
report(f"(1a) e/3 <= ({k1})/(d+1) and {k1} < 1/2", k1 == F(1060, 2187) and k1 < F(1, 2))
k2 = F(10, 9) ** 2 / 9
report(f"(1b) rho_bar^2/9 = ({k2})/(d+1)^2 and {k2} < 1/7", k2 == F(100, 729) and k2 < F(1, 7))

# (2) d = 2, 3: Lambda_d = A_d, minimum of g_d at m = 0 (paper, after Prop. A-quant)
def h(c, d):
    A = F(3 * d - 1, d - 1); r = (1 + c) / (d + 1)
    return ((1 - r * r) / 3) / (A + r + F(5, 6) * r * r) - c
report("(2a) h_2(0.0535) > 0", h(F('0.0535'), 2) > 0)
report("(2b) h_3(0.0714) > 0", h(F('0.0714'), 3) > 0)
report("(2c) 2*0.0535^2 > 0.075^2", 2 * F('0.0535') ** 2 > F('0.075') ** 2)
report("(2d) 3*0.0714^2 > 0.075^2", 3 * F('0.0714') ** 2 > F('0.075') ** 2)

# (3), (4): polynomial / rational-function identities, via coefficient lists
def pmul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(a, b):
    n = max(len(a), len(b)); a = a + [F(0)] * (n - len(a)); b = b + [F(0)] * (n - len(b))
    return [x + y for x, y in zip(a, b)]
def psc(a, s): return [s * x for x in a]
def trim(a):
    while len(a) > 1 and a[-1] == 0: a = a[:-1]
    return a
D = [F(0), F(1)]                                   # the polynomial d (coefficients, low degree first)
lhs3 = padd(pmul(D, pmul(D, D)), psc(pmul(pmul([F(1), F(1)], [F(1), F(1)]), [F(-2), F(1)]), -1))
report("(3) d^3 - (d+1)^2(d-2) == 3d + 2", trim(lhs3) == [F(2), F(3)])
# multiply (4) by 1400 d (d+1):  0.08*700*(2d+1)(d+1) - 100 d - 0.075*1400 d(d+1)  ==  7d^2 - 37d + 56
t1 = psc(pmul([F(1), F(2)], [F(1), F(1)]), F('0.08') * 700)
t2 = psc(D, F(-100))
t3 = psc(pmul(D, [F(1), F(1)]), -F('0.075') * 1400)
report("(4a) 1400 d(d+1)[0.08(2d+1)/(2d) - 1/(14(d+1)) - 0.075] == 7d^2 - 37d + 56",
       trim(padd(padd(t1, t2), t3)) == [F(56), F(-37), F(7)])
report("(4b) discriminant 37^2 - 4*7*56 = %d < 0" % (37 ** 2 - 4 * 7 * 56), 37 ** 2 - 4 * 7 * 56 < 0)

# (5) end-to-end sanity check with rational enclosures of the square roots
SC = 10 ** 12
def sqrt_lo(x):  # rational <= sqrt(x), x a Fraction >= 0
    return F(isqrt(x.numerator * SC * SC // x.denominator), SC)
def sqrt_hi(x):
    s = sqrt_lo(x); return s if s * s >= x else s + F(1, SC)
worst = None; good5 = True
for d in range(4, 5001):
    s_lo = sqrt_lo(F(d, d - 2)); t_hi = sqrt_hi(F(d))
    assert s_lo * s_lo <= F(d, d - 2) and t_hi * t_hi >= d
    v = F('0.08') * s_lo * (1 - F(1, 2 * (d + 1))) - t_hi / (7 * (d + 1) ** 2)
    good5 &= v > F('0.075')
    if worst is None or v < worst[1]: worst = (d, v)
report(f"(5) d=4..5000: 0.08 sqrt(d/(d-2))(1-1/(2(d+1))) - sqrt(d)/(7(d+1)^2) > 0.075 "
       f"(smallest at d={worst[0]}: {float(worst[1]):.6f})", good5)

# (6) direct check of (1) for d = 2..5000
good6 = True
for d in range(2, 5001):
    r = F(10, 9 * (d + 1)); e = r + F(5, 6) * r * r
    good6 &= (e / 3 < F(1, 2 * (d + 1))) and (r * r / 9 < F(1, 7 * (d + 1) ** 2))
report("(6) d=2..5000: e/3 < 1/(2(d+1)) and rho_bar^2/9 < 1/(7(d+1)^2)", good6)

print(f"runtime {time.time() - t0:.2f} s; Python {sys.version.split()[0]}")
sys.exit(0 if ok else "FAILED")
