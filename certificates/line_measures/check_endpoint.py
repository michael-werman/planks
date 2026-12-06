"""Exact-arithmetic check (Python Fractions) of the one-variable inequality used in the proof of Proposition F9
(line measures), experiments/direction_fourier/NOTES.md.

Claim checked: for every t in [0, 1],
    m(t) := A(t) - (pi/2)(49/100) - (3/10) sqrt(2 pi B(t)) > 0,
where A(t) = pi/2 + (2 - pi/2) t^2 and B(t) = pi [ c_f(t) a_f(t)^2 + phi(1 - t) ],
    c_f(t) = 1/2 + ln(1+t)/4,  a_f(t) = (1+t)/2,  phi(x) = (1/2 + ln(1/x)/4) x^2/4  (phi(0) = 0).
Method: [0,1] is cut into N equal intervals [t1, t2]. On each, A is increasing (so A >= A(t1)), c_f a_f^2 is increasing
in t (so <= its value at t2), and phi is increasing in x on (0,1] (phi'(x) = 3x/16 + x ln(1/x)/8 > 0), so
phi(1-t) <= phi(1-t1). With 333/106 < pi < 355/113 and exact upper bounds for ln (atanh series with tail bound),
we check LB := A(t1) - (pi/2)(49/100) > 0 and LB^2 > (9/100) 2 pi B_upper, which gives m > 0 on the interval.
Also checks the constant used for f <= 7/10: (7/10)^2 + (3/10)^2 = 29/50 < 2/pi.
Parameters: N (default 200).  Usage: python3 check_endpoint.py [N]
"""
import sys
from fractions import Fraction as Fr

PI_LO, PI_HI = Fr(333, 106), Fr(355, 113)


def ln_upper(y, K=40):
    """Upper bound for ln(y), y >= 1 rational: 2 atanh(z), z = (y-1)/(y+1), partial sum plus tail bound."""
    y = Fr(y)
    if y < 1:
        raise ValueError('y >= 1 required')
    z = (y - 1) / (y + 1)
    s, p = Fr(0), z
    for k in range(K + 1):
        s += p / (2 * k + 1)
        p *= z * z
    tail = p / ((2 * K + 3) * (1 - z * z))
    return 2 * (s + tail)


def phi_upper(x):
    x = Fr(x)
    if x == 0:
        return Fr(0)
    return (Fr(1, 2) + ln_upper(1 / x) / 4) * x * x / 4


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    worst = None
    for i in range(N):
        t1, t2 = Fr(i, N), Fr(i + 1, N)
        coef = Fr(51, 200) - t1 * t1 / 2                    # A(t1) - (pi/2)(49/100) = pi*coef + 2 t1^2
        LB = (PI_LO if coef >= 0 else PI_HI) * coef + 2 * t1 * t1
        cfaf2 = (Fr(1, 2) + ln_upper(1 + t2) / 4) * (1 + t2) ** 2 / 4
        Bup = PI_HI * (cfaf2 + phi_upper(1 - t1))
        rhs = Fr(9, 100) * 2 * PI_HI * Bup
        ok = LB > 0 and LB * LB > rhs
        if not ok:
            print('FAILED on interval', t1, t2)
            return 1
        slack = LB * LB - rhs
        if worst is None or slack < worst[0]:
            worst = (slack, t1, t2)
    assert Fr(49, 100) + Fr(9, 100) == Fr(29, 50) and Fr(29, 50) * PI_HI < 2   # 29/50 < 2/pi
    print(f'N = {N}: all intervals pass; smallest slack LB^2 - rhs = {float(worst[0]):.6f} on [{worst[1]}, {worst[2]}]')
    print('29/50 < 2/pi: True')
    print('CERTIFIED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
