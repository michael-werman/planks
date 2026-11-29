"""EXACT certificate (Python Fractions) for Paper I, proof of Theorem A(b): 0.0535 < c_2 < 0.0536 and 0.0714 < c_3 < 0.0715.
c_d is the unique root in (0, d) of h(c) = g_d((1+c)/(d+1)) - c, where g_d(rho) = ((1-rho^2)/3)/(Lambda_d(1) + rho + 5 rho^2/6)
and Lambda_d(1) = A_d = (3d-1)/(d-1) for d = 2, 3; h is decreasing, so h(c0) > 0 implies c_d > c0.
Also prints the floating-point value of c_d (bisection) for information.
Command: python3 check_cd.py (from this folder)."""
from fractions import Fraction as F
import sys
def h(c, d):
    L = F(3*d - 1, d - 1); rho = (1 + c) / (d + 1)
    return ((1 - rho*rho) / 3) / (L + rho + F(5, 6)*rho*rho) - c
ok = True
for d, c0 in [(2, F('0.0535')), (3, F('0.0714'))]:
    good = h(c0, d) > 0
    lo, hi = F(0), F(d)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h(mid, d) > 0 else (lo, mid)
    print(f"{'PASS' if good else 'FAIL'} d={d}: h({c0}) = {float(h(c0, d)):.3e} > 0, so c_{d} > {c0} (c_{d} ~ {float(lo):.6f})")
    c1 = c0 + F(1, 10000); up = h(c1, d) < 0
    print(f"{'PASS' if up else 'FAIL'} d={d}: h({c1}) = {float(h(c1, d)):.3e} < 0, so c_{d} < {c1}")
    ok &= good and up
sys.exit(0 if ok else 'FAILED')
