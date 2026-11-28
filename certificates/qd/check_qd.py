"""EXACT certificate (Python Fractions) for Paper I, Appendix A, Proposition A.2 (the bounds on q_d), its table, and the
constants L_4, L_5 of Table 1. The table entries are compared with the exact values (h_i to six decimals, discriminants
to three significant figures).
Criterion: if h(m) = s(1/3 + m^2) - c*Lambda(m) has h_2 > 0 and negative discriminant, then q_d >= c/s, where for the
hand rows Lambda = Lambda^h_d(m) = A_d + (1+m)^2 (C_d - 1) + 4(1+m)(1 - 2/(d-1)), A_d = (3d-1)/(d-1), and C_d is replaced by an upper bound; the 'chi rows'
use Lambda_d with the chi bounds of check_chi.py.
Rational bounds used: pi < 3.1416, sqrt5 >= 2.236, 1/sqrt6 <= 0.40825, sqrt(pi/2) <= 1.2534 (checked below)."""
from fractions import Fraction as F
import sys
PI_UP = F(31416, 10000)
ok = True
def check(name, c):
    global ok
    print(('PASS ' if c else 'FAIL ') + name); ok &= bool(c)
def r6(x):  # exact rational rounded to six decimals
    return F(round(x * 10**6), 10**6)
def sig3(x):  # three significant figures, as printed in the table
    return float(f'{float(x):.3g}')
TABLE = {  # (h2, h1, h0, disc) as printed in Appendix A
    ('hand', 4): ('0.966408', '-0.145650', '0.005492', -0.0000152), ('hand', 5): ('0.950320', '-0.198720', '0.010413', -0.0000944),
    ('hand', 6): ('1.891504', '-0.408992', '0.094171', -0.545), ('hand', 7): ('2.102667', '-0.480000', '0.132000', -0.880),
    ('chi', 4): ('0.965581', '-0.121404', '0.004373', -0.00215), ('chi', 5): ('0.947800', '-0.159732', '0.006822', -0.000351),
    ('chi', 6): ('0.935174', '-0.178772', '0.009101', -0.00209), ('chi', 7): ('0.925000', '-0.192000', '0.010308', -0.00128)}
def table_ok(key, h2, h1, h0, D):
    t = TABLE[key]
    return (r6(h2), r6(h1), r6(h0)) == (F(t[0]), F(t[1]), F(t[2])) and sig3(D) == t[3]
def coeffs(d, Cup, c, s):
    A = F(3*d - 1, d - 1); e = 1 - F(2, d - 1)
    a2, a1, a0 = Cup - 1, 2*(Cup - 1) + 4*e, A + (Cup - 1) + 4*e
    h2, h1, h0 = s - c*a2, -c*a1, s/3 - c*a0
    return h2, h1, h0, h1*h1 - 4*h2*h0
rows = [(4, PI_UP/2, F('0.05885'), F(1)), (5, F(2), F('0.04968'), F(1)),
        (6, 3*PI_UP/4, F('0.08'), F(2)), (7, F(8, 3), F('0.08'), F('2.236'))]
check('C_4 bound: pi/2 <= 1.5708 and 3pi/4 <= 2.3562 (from pi < 3.1416)', PI_UP/2 == F('1.5708') and 3*PI_UP/4 == F('2.3562'))
for d, Cup, c, s in rows:
    h2, h1, h0, D = coeffs(d, Cup, c, s)
    print(f'  d={d}: h2={float(h2):.6f} h1={float(h1):.6f} h0={float(h0):.6f} disc={float(D):.4g}')
    check(f'd={d}: h2 > 0 and disc < 0, so q_{d} >= ({c})/({s})', h2 > 0 and D < 0)
    check(f'd={d}: table entries agree with the exact values', table_ok(('hand', d), h2, h1, h0, D))
# computer-assisted rows: Lambda_d with chi bounds from check_chi.py
def coeffs_chi(d, Cup, t1, t2, c, s):
    A = F(3*d - 1, d - 1); e = 1 - F(2, d - 1)
    a2, a1, a0 = Cup - 1, 2*t1 + 4*e, A + (Cup - 1)/2 + t2/2 + 4*e
    h2, h1, h0 = s - c*a2, -c*a1, s/3 - c*a0
    return h2, h1, h0, h1*h1 - 4*h2*h0
for d, Cup, t1, t2, c in [(4, PI_UP/2, F('0.34'), F('0.34'), F('0.0603')), (5, F(2), F('0.53'), F('0.51'), F('0.0522')),
                          (6, 3*PI_UP/4, F('0.67'), F('0.61'), F('0.0478')), (7, F(8, 3), F('0.80'), F('0.69'), F('0.045'))]:
    h2, h1, h0, D = coeffs_chi(d, Cup, t1, t2, c, F(1))
    print(f'  chi row d={d}: h2={float(h2):.6f} h1={float(h1):.6f} h0={float(h0):.6f} disc={float(D):.4g}')
    check(f'chi row d={d}: h2 > 0 and disc < 0, so q_{d} >= {c} (given check_chi.py)', h2 > 0 and D < 0)
    check(f'chi row d={d}: table entries agree with the exact values', table_ok(('chi', d), h2, h1, h0, D))
check('L_4 >= 24*1.0603 = 25.4472 >= 25.44 and L_5 >= 120*1.0522 = 126.264 >= 126.26 (computer-assisted)',
      24*(1 + F('0.0603')) >= F('25.44') and 120*(1 + F('0.0522')) >= F('126.26'))
check('0.05885 >= 0.08/sqrt2 (2*0.05885^2 >= 0.0064)', 2*F('0.05885')**2 >= F('0.0064'))
check('0.04968 >= 0.08/sqrt3 (3*0.04968^2 >= 0.0064)', 3*F('0.04968')**2 >= F('0.0064'))
check('2.236 <= sqrt5', F('2.236')**2 <= 5)
check('0.40825^2 >= 1/6 and 1.2534^2 > 1.5708 >= pi/2', F('0.40825')**2 >= F(1, 6) and F('1.2534')**2 > F('1.5708'))
r6, rp, c = F('0.40825'), F('1.2534'), F('0.08')
h2 = 1 - c*rp; h1 = -c*(2*rp + F(20, 7)*r6); h0 = F(1, 3) - c*(F(23, 7)*r6 + rp + F(20, 7)*r6)
D = h1*h1 - 4*h2*h0
print(f'  d>=8: h2={float(h2):.6f} h1={float(h1):.7f} h0={float(h0):.7f} h1^2={float(h1*h1):.7f} 4h2h0={float(4*h2*h0):.7f}')
check('d>=8: h2 > 0 and disc < 0', h2 > 0 and D < 0)
check('(c) 294(d-3)^2 <= 25(d-1)^2(d-2) for d>=8: 25f^3+206f^2+385f identity', all(
    25*(d-1)**2*(d-2) - 294*(d-3)**2 == 25*(d-8)**3 + 206*(d-8)**2 + 385*(d-8) for d in range(8, 40)))
check('L_4 = 24*(1+0.05885) = 25.4124 >= 25.412 and L_5 = 120*(1+0.04968) = 125.9616 >= 125.96',
      24*(1 + F('0.05885')) >= F('25.412') and 120*(1 + F('0.04968')) >= F('125.96'))
sys.exit(0 if ok else 'FAILED')
