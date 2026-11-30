"""FLOATING POINT EXPLORATION (not a certificate): structure of the Laplacian of the line profile h of the
unit square, towards a proof that h is superharmonic.

Notation: for a corner v, (a,b) = distances from z to the two sides at v; P(a,b) = corner-cutting term,
N(a,b) = 2 d^3/(a b max(a,b)^2) (closed forms in laplacian_closed.py).

(1) Decomposition: h(z) = h0 - sum_v Psi(a_v,b_v), h0 = h(0,0) = (2/3) int_0^pi max(|cos|,|sin|)^-3,
    Psi(a,b) = (2/3) int_{b/(1-a)}^{(1-b)/a} sqrt(1+m^2) [max(1,m)^-3 - (a+b/m)^3] dm  (0 if a+b >= 1).
    Differentiating under the integral (the integrand vanishes at both limits) gives
    Lap Psi(a,b) = N(1-a,b) + N(a,1-b) - P(a,b): the kink terms belong to the two NEIGHBOURS of v.
(2) Reduction: for z in the triangle T = {0 <= x <= -y <= 1/2} only the two bottom corners have P > 0, with
    (a,b) in R = {0 < b <= a, a+b < 1}; so Lap h < 0 on T follows from
        (*)  P(a,b) < N(a,b) + N(a,1-b)   on R   (own corner plus the corner across the long side).
    The neighbour version P(a,b) < N(1-a,b) + N(a,1-b) is FALSE near the corner (Lap Psi(0.1,0.1) < 0).
Usage: python3 corner_pairing.py [n]
"""
import sys, math
from scipy.integrate import quad

def G(t): return -(1 + t*t)**1.5 / t + 1.5 * (t * math.sqrt(1 + t*t) + math.asinh(t))
def H(t): return -(1 + t*t)**1.5 / (2 * t*t) + 1.5 * (math.sqrt(1 + t*t) - math.asinh(1 / t))
def P(a, b):
    if a + b >= 1: return 0.0
    m1, m2 = b / (1 - a), (1 - b) / a
    return 4 * ((a * G(m2) + b * H(m2)) - (a * G(m1) + b * H(m1)))
def N(a, b):
    d = math.hypot(a, b); return 2 * d**3 / (a * b * max(a, b)**2)
def Psi(a, b):
    if a + b >= 1: return 0.0
    m1, m2 = b / (1 - a), (1 - b) / a
    f = lambda m: math.sqrt(1 + m*m) * (max(1.0, m)**-3 - (a + b / m)**3)
    return (2 / 3) * quad(f, m1, m2, points=[1.0] if m1 < 1 < m2 else None, limit=200, epsabs=1e-13, epsrel=1e-12)[0]

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 800
    print("FLOATING POINT")
    e = 1e-3
    for a, b in [(0.1, 0.1), (0.3, 0.2), (0.6, 0.1)]:
        fd = (Psi(a+e, b) + Psi(a-e, b) + Psi(a, b+e) + Psi(a, b-e) - 4 * Psi(a, b)) / e**2
        print("  Lap Psi(%.1f,%.1f): finite differences %.4f, formula N(1-a,b)+N(a,1-b)-P = %.4f"
              % (a, b, fd, N(1-a, b) + N(a, 1-b) - P(a, b)))
    best = (-1, None)
    for i in range(1, n):
        for j in range(1, i + 1):
            a, b = i / n, j / n
            if a + b >= 1: continue
            r = P(a, b) / (N(a, b) + N(a, 1 - b))
            if r > best[0]: best = (r, (a, b))
    print("  (*) max of P/(N(a,b)+N(a,1-b)) on R (grid %d): %.5f at %s" % (n, best[0], best[1]))
    for a in [0.2, 0.1, 0.05, 0.02]:
        print("  a=%.2f, b->0: ratio at b=1e-5 is %.5f (predicted limit 1-a^2 = %.5f)"
              % (a, P(a, 1e-5) / (N(a, 1e-5) + N(a, 1 - 1e-5)), 1 - a*a))
