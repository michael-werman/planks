"""HISTORICAL: no longer cited by Paper I (chi and Lemma A.1 were removed on 2026-11-29).
EXACT certificate (Python integers/Fractions, directed rounding) for Paper I, Appendix A, Lemma A.1
("Computer-assisted"), used in Proposition A.2:
chi_{i,d} = sup_{0<=a<1} E[(1/r-1)(a/r)^i]/(1-a) <= T_{i,d},  i=1,2,  d=4,...,7,
where r = sqrt(a^2 + beta(1-a^2)), beta ~ Beta(1,k), k=(d-3)/2.
With y = r:  E[F(r)] = 2k/(1-a^2)^k * int_a^1 F(y) y (1-y^2)^(k-1) dy, so
phi_i(a) := E[(1/r-1)(a/r)^i]/(1-a) = 2k a^i I_i(a)/D(a),  I_i(a) = int_a^1 f_0(y) y^(-i) dy,
f_0(y) = (1-y)^k (1+y)^(k-1)  (decreasing on (0,1) for k>0),  D(a) = (1-a)(1-a^2)^k (decreasing).
Bounds used (all rigorous):
 * cell [a_j,a_{j+1}] subset [a_1,a*]: phi_i(a) <= 2k a_{j+1}^i Iup_i(a_j) / Dlow(a_{j+1});
 * cell [0,a_1]: a^i I_i(a) <= int_a^{a_1} f_0 + a_1^i I_i(a_1) <= a_1 + a_1^i Iup_i(a_1)  (f_0<=1, (a/y)^i<=1);
 * tail [a*,1): phi_i(a) <= phi_0(a) <= phi_0(a*) (Lemma R: phi_0 is nonincreasing; (a/y)^i <= 1);
 * Iup: left Riemann sums of the decreasing integrands, plus f(y_L) y_L^(-i) (1-y_L) for the last piece [y_L,1].
Square roots are rounded up or down to multiples of 10^-P as needed, and every product/sum is rounded in the safe direction."""
from fractions import Fraction as F
from math import isqrt
import sys
P = 30; S = 10**P
def sq_up(x):   # >= sqrt(x), x Fraction >= 0
    n = x.numerator * S * S; m = x.denominator; v = isqrt(n // m)
    while F(v, S)**2 < x: v += 1
    return F(v, S)
def sq_dn(x):
    n = x.numerator * S * S; m = x.denominator; v = isqrt(n // m)
    while F(v, S)**2 > x: v -= 1
    return F(v, S)
def rup(x):  # round up to multiple of 10^-P
    return F(-((-x.numerator * S) // x.denominator), S)
def rdn(x):
    return F((x.numerator * S) // x.denominator, S)
def powk(x, k2, up):  # x^(k2/2) for rational x > 0 and integer k2 (may be negative), rounded up if up else down
    if k2 % 2 == 0:
        return x ** (k2 // 2)
    # odd k2: x^(k2/2) = x^floor(k2/2) * sqrt(x), and x^floor(k2/2) is exact
    return x ** ((k2 - 1) // 2) * (sq_up(x) if up else sq_dn(x))
def f0_up(y, k2):  # (1-y)^(k) (1+y)^(k-1), k = k2/2
    return rup(powk(1 - y, k2, True) * powk(1 + y, k2 - 2, True))
def D_dn(a, k2):
    return rdn((1 - a) * powk(1 - a * a, k2, False))
def grid(astar, h, frac):
    pts = [F(0)]; a = F(0)
    while a < astar:
        step = min(h, (1 - a) * frac); a = rdn(a + step); pts.append(a)
    tail = list(pts)
    a = pts[-1]
    while 1 - a > F(1, 10**9):
        a = rdn(a + (1 - a) * frac); tail.append(a)
    return pts, tail
def certify(d, T1, T2, astar, h=F(1, 2000), frac=F(1, 400)):
    k2 = d - 3; k = F(k2, 2)
    cells, ys = grid(astar, h, frac)
    n = len(ys)
    fv = [f0_up(y, k2) if y > 0 else F(1) for y in ys]
    # cumulative upper integrals from the right: Iup_i(ys[j]) for i=0,1,2
    Iup = {0: [None]*n, 1: [None]*n, 2: [None]*n}
    last = ys[-1]
    for i in (0, 1, 2):
        acc = rup(fv[-1] * (1 - last) / (last**i))   # piece [y_L, 1]
        Iup[i][-1] = acc
        for j in range(n - 2, 0, -1):
            acc = rup(acc + fv[j] * (ys[j+1] - ys[j]) / (ys[j]**i))
            Iup[i][j] = acc
    ok = True; worst = {1: F(0), 2: F(0)}
    for i, T in ((1, T1), (2, T2)):
        a1 = cells[1]
        b = 2*k*(a1 + a1**i * Iup[i][1]) / D_dn(a1, k2)
        worst[i] = max(worst[i], b)
        for j in range(1, len(cells) - 1):
            aj, aj1 = cells[j], cells[j+1]
            b = 2*k*aj1**i*Iup[i][j] / D_dn(aj1, k2)
            if b > worst[i]: worst[i] = b
    jstar = len(cells) - 1
    print(f"  d={d}: {len(cells)} grid points up to a* = {cells[-1]} (exact), Riemann nodes up to y_L with 1 - y_L = {float(1 - ys[-1]):.3g}")
    tailb = 2*k*Iup[0][jstar] / D_dn(cells[-1], k2)
    for i, T in ((1, T1), (2, T2)):
        w = max(worst[i], tailb)
        good = w <= T
        print(f"{'PASS' if good else 'FAIL'} d={d}: chi_{i} <= {float(w):.5f} <= T={T}  (cells {float(worst[i]):.5f}, tail phi_0(a*) <= {float(tailb):.5f})")
        ok &= good
    return ok
if __name__ == '__main__':
    import time; t = time.time()
    targets = {4: (F('0.34'), F('0.34'), F('0.99')), 5: (F('0.53'), F('0.51'), F('0.995')),
               6: (F('0.67'), F('0.61'), F('0.995')), 7: (F('0.80'), F('0.69'), F('0.995'))}
    allok = True
    for d, (T1, T2, astar) in targets.items():
        allok &= certify(d, T1, T2, astar)
    print('runtime %.1f s' % (time.time() - t))
    sys.exit(0 if allok else 'FAILED')
