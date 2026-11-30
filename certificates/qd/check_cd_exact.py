"""EXACT certificate (Python ints / fractions.Fraction; no floating point in any decision) for Paper I, proof of
Theorem A(b).

(1) For d = 2, 3, g_d(rho) = ((1 - rho^2)/3) / (A_d + rho + 5 rho^2/6), A_d = (3d-1)/(d-1), and
    h_d(c) = g_d((1+c)/(d+1)) - c. Computes h_2(0.0535), h_2(0.0536), h_3(0.0714), h_3(0.0715) as Fractions and asserts
    that they EQUAL the four values printed in the paper:
        38186957/471219698000 (> 0), -267307/12782776250 (< 0), 1021336707/10386327245000 (> 0), -95209/28901326000 (< 0).
    (h_d is strictly decreasing, by the proof; so c_2 in (0.0535, 0.0536) and c_3 in (0.0714, 0.0715).)
(2) 6 sqrt3 / (96 sqrt(3 pi/2) + 185) > 0.026 from rational bounds: sqrt3 >= 1.732 (1.732^2 <= 3), pi < 3.1416
    (proved below from Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239) with exact alternating-series bounds),
    sqrt(3 pi/2) <= 2.1709 (2.1709^2 >= 3*3.1416/2 > 3 pi/2); the left side is >= 6*1.732/(96*2.1709 + 185) as its
    numerator increases and its denominator decreases in the bounded quantities.
(3) The small rational steps of the same paragraph: c_2 sqrt2 > 0.075 from c_2 > 0.0535; A_d - 4 + 8(d-3)/(d-1)
    = 7 - 14/(d-1) <= 7 (so Lambda_d(1) <= 4 C_d + 7); 24(4C + 7) + 17 = 96 C + 185; at rho = 1/2, rho + 5 rho^2/6 =
    17/24 and 1/3 - rho^2/3 = 1/4, (1/4)/(L + 17/24) = 6/(24 L + 17); A_d > 3 so 1/(3 A_d) < 1/9; (1 + 1/9)/3 < 1/2.
Command: python3 check_cd_exact.py (from this folder). Exit status 0 iff every check passed."""
from fractions import Fraction as F
import sys, time

T0 = time.perf_counter()
FAILS = []


def check(tag, statement, cond):
    print(('PASS ' if cond else 'FAIL ') + f'[{tag}] {statement}')
    if not cond:
        FAILS.append(tag)


def A(d): return F(3 * d - 1, d - 1)


def g(rho, d): return ((1 - rho * rho) / 3) / (A(d) + rho + F(5, 6) * rho * rho)


def h(c, d): return g((1 + c) / (d + 1), d) - c


# (1) the four values printed in the proof of Theorem A(b) (paper1/main.tex, proof of Theorem A, part (b))
PRINTED = [(2, '0.0535', F(38186957, 471219698000), 1), (2, '0.0536', F(-267307, 12782776250), -1),
           (3, '0.0714', F(1021336707, 10386327245000), 1), (3, '0.0715', F(-95209, 28901326000), -1)]
for d, c, val, sgn in PRINTED:
    v = h(F(c), d)
    print(f'  h_{d}({c}) = {v}')
    check(f'h{d}({c})', f'h_{d}({c}) equals the printed {val} and has sign {"+" if sgn > 0 else "-"}',
          v == val and (v > 0) - (v < 0) == sgn)


# (2) pi < 3.1416 via Machin's formula; arctan x = sum (-1)^k x^(2k+1)/(2k+1), alternating with decreasing terms for
# 0 < x < 1, so partial sums ending with a + term are upper bounds and those ending with a - term are lower bounds.
def arctan_bounds(x, terms):
    s, lo, hi = F(0), None, None
    for k in range(terms):
        s += (-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
        if k % 2 == 0:
            hi = s
        else:
            lo = s
    return lo, hi


lo5, hi5 = arctan_bounds(F(1, 5), 12)
lo239, hi239 = arctan_bounds(F(1, 239), 4)
pi_hi = 16 * hi5 - 4 * lo239
pi_lo = 16 * lo5 - 4 * hi239
check('pi', f'pi < 3.1416: Machin upper bound {float(pi_hi):.15f} (float shown for information) < 3.1416; '
      f'lower bound > 3.14159', pi_hi < F('3.1416') and pi_lo > F('3.14159') and pi_lo < pi_hi)
S3, PI_UP, R = F('1.732'), F('3.1416'), F('2.1709')
check('sqrt3', 'sqrt3 >= 1.732 (1.732^2 = 2.999824 <= 3)', S3 * S3 <= 3)
check('sqrt(3pi/2)', 'sqrt(3 pi/2) <= 2.1709: 2.1709^2 = 4.71280681 >= 3*3.1416/2 = 4.7124 > 3 pi/2', R * R >= 3 * PI_UP / 2)
low = 6 * S3 / (96 * R + 185)
print(f'  6*1.732/(96*2.1709 + 185) = {low} (~{float(low):.6f}, floating point, for information)')
check('0.026', '6 sqrt3/(96 sqrt(3 pi/2) + 185) >= 6*1.732/(96*2.1709 + 185) > 0.026', low > F('0.026'))

# (3) small rational steps
check('c2sqrt2', 'c_2 sqrt2 > 0.0535 sqrt2 > 0.075 (2*0.0535^2 = 0.0057245 > 0.075^2 = 0.005625)',
      2 * F('0.0535') ** 2 > F('0.075') ** 2)
check('Lambda(1)', 'A_d - 4 + 8(d-3)/(d-1) = 7 - 14/(d-1) <= 7 (as polynomials in d: (3d-1) - 4(d-1) + 8(d-3) = '
      '7(d-1) - 14; checked at d = 3..1000)', all(A(d) - 4 + F(8 * (d - 3), d - 1) == 7 - F(14, d - 1) <= 7
                                                 for d in range(3, 1001)))
check('96C+185', '24(4C + 7) + 17 = 96 C + 185 (linear in C; checked at C = 0, 1)',
      all(24 * (4 * C + 7) + 17 == 96 * C + 185 for C in (0, 1)))
rho = F(1, 2)
check('rho=1/2', 'rho + 5 rho^2/6 = 17/24 and 1/3 - rho^2/3 = 1/4 at rho = 1/2; (1/4)/(L + 17/24) = 6/(24 L + 17) '
      '(checked at L = 0, 1, 5, 13/3)', rho + F(5, 6) * rho ** 2 == F(17, 24) and F(1, 3) - rho ** 2 / 3 == F(1, 4)
      and all(F(1, 4) / (L + F(17, 24)) == 6 / (24 * L + 17) for L in (F(0), F(1), F(5), F(13, 3))))
check('q<1/9', 'A_d = 3 + 2/(d-1) > 3, so q_d <= 1/(3 A_d) < 1/9 (d = 2..1000), and (1 + 1/9)/3 = 10/27 < 1/2',
      all(A(d) == 3 + F(2, d - 1) and A(d) > 3 for d in range(2, 1001)) and (1 + F(1, 9)) / 3 == F(10, 27) < F(1, 2))

print(f'runtime {time.perf_counter() - T0:.3f} s')
print('ALL CHECKS PASSED' if not FAILS else f'FAILED: {FAILS}')
sys.exit(0 if not FAILS else 1)
