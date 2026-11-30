"""EXACT check (fractions.Fraction; floats only in printed approximations, labelled) of the discriminant column of
Paper I, Appendix A, Table tab:qd, answering: is the printed discriminant that of the exact Psi_i or of the printed
(rounded to six decimals) Psi_i, and do the printed Psi_i themselves satisfy Psi_2 > 0 and Psi_1^2 - 4 Psi_2 Psi_0 < 0?

For each row (d, C_d upper bound, c*, s*), with Lambda-hat = A_d + (1+m)^2 (Cup - 1) + 4(1+m)(d-3)/(d-1):
  exact Psi_i (as in check_qd.py), Delta_exact = Psi_1^2 - 4 Psi_2 Psi_0;
  printed Psi_i (strings copied from paper1/main.tex, Table tab:qd), Delta_printed from them;
  both to three significant figures, their difference, and the a-priori bound on the change of the discriminant when
  each Psi_i moves by at most 5e-7 (the rounding to six decimals), which the paper states is < 1e-5.
Command: python3 check_qd_table_disc.py (from this folder). Exit status 0 iff every check passed."""
from fractions import Fraction as F
import sys, time

T0 = time.perf_counter()
FAILS = []


def check(tag, statement, cond):
    print(('PASS ' if cond else 'FAIL ') + f'[{tag}] {statement}')
    if not cond:
        FAILS.append(tag)


def sig3(x):
    """Exact rational -> string with three significant figures (exact rounding, ties to even)."""
    if x == 0:
        return '0'
    ax, e = abs(x), 0                          # find e with 100 <= |x| * 10^(2-e) < 1000
    while ax * F(10) ** (2 - e) >= 1000:
        e += 1
    while ax * F(10) ** (2 - e) < 100:
        e -= 1
    m = abs(round(x * F(10) ** (2 - e)))       # Fraction.__round__ is exact
    if m == 1000:
        m, e = 100, e + 1
    return f'{"-" if x < 0 else ""}{m // 100}.{m % 100:02d}e{e:+d}'


PI_UP = F(31416, 10000)
ROWS = [(4, PI_UP / 2, F('0.05885'), F(1)), (5, F(2), F('0.04968'), F(1)),
        (6, 3 * PI_UP / 4, F('0.08'), F(2)), (7, F(8, 3), F('0.08'), F('2.236'))]
PRINTED = {4: ('0.966408', '-0.145650', '0.005492', '-0.0000152'), 5: ('0.950320', '-0.198720', '0.010413', '-0.0000944'),
           6: ('1.891504', '-0.408992', '0.094171', '-0.545'), 7: ('2.102667', '-0.480000', '0.132000', '-0.880')}
EPS = F(5, 10 ** 7)                             # rounding to six decimals moves each Psi_i by at most 5e-7


def coeffs(d, Cup, c, s):
    A = F(3 * d - 1, d - 1); e = F(d - 3, d - 1)
    a2, a1, a0 = Cup - 1, 2 * (Cup - 1) + 4 * e, A + (Cup - 1) + 4 * e
    return s - c * a2, -c * a1, s / 3 - c * a0


for d, Cup, c, s in ROWS:
    p2, p1, p0 = coeffs(d, Cup, c, s)
    De = p1 * p1 - 4 * p2 * p0
    q2, q1, q0, qD = (F(t) for t in PRINTED[d])
    Dp = q1 * q1 - 4 * q2 * q0
    err = [abs(p2 - q2), abs(p1 - q1), abs(p0 - q0)]
    # a-priori bound: |(p1+e1)^2 - p1^2| <= e(2|p1| + e), |4(p2+e2)(p0+e0) - 4 p2 p0| <= 4(e|p0| + e|p2| + e^2)
    bound = EPS * (2 * abs(p1) + EPS) + 4 * (EPS * abs(p0) + EPS * abs(p2) + EPS * EPS)
    print(f'd={d}: exact Psi = ({p2}, {p1}, {p0})')
    print(f'      Delta_exact   = {De}  ~ {sig3(De)}')
    print(f'      Delta_printed = {Dp}  ~ {sig3(Dp)}  (from the printed Psi_i)')
    print(f'      Delta_printed - Delta_exact = {Dp - De}  ~ {sig3(Dp - De)};  a-priori bound {bound} ~ {sig3(bound)}')
    print(f'      printed discriminant entry {PRINTED[d][3]}')
    check(f'd{d}-round', 'printed Psi_i are the exact Psi_i rounded to six decimals (each error <= 5e-7)',
          all(x <= EPS for x in err) and all(round(p * 10 ** 6) == round(q * 10 ** 6) for p, q in ((p2, q2), (p1, q1), (p0, q0))))
    check(f'd{d}-exact', 'exact Psi: Psi_2 > 0 and Delta_exact < 0', p2 > 0 and De < 0)
    check(f'd{d}-printed', 'printed Psi: Psi_2 > 0 and Delta_printed < 0 (the printed values alone satisfy the criterion)',
          q2 > 0 and Dp < 0)
    check(f'd{d}-move', '|Delta_printed - Delta_exact| <= a-priori bound < 1e-5', abs(Dp - De) <= bound < F(1, 10 ** 5))
    tbl = F(PRINTED[d][3])
    print(f'      table entry {PRINTED[d][3]} matches Delta_exact to 3 s.f.: {sig3(De) == sig3(tbl)}; '
          f'matches Delta_printed to 3 s.f.: {sig3(Dp) == sig3(tbl)}')

print(f'runtime {time.perf_counter() - T0:.3f} s')
print('ALL CHECKS PASSED' if not FAILS else f'FAILED: {FAILS}')
sys.exit(0 if not FAILS else 1)
