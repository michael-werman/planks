# EXACT arithmetic (fractions.Fraction / int). Checks every numerical comparison behind the constants
# in proof_improved.md.  Run: python3 -I -B constants_exact.py
from fractions import Fraction as Fr
from math import comb, isqrt
import sys

def f(r):                      # f(rho) = rho * sum_{(2j-1)rho<1} (1-(2j-1)rho)^2, exact
    s, j = Fr(0), 1
    while (2*j-1)*r < 1:
        s += (1-(2*j-1)*r)**2; j += 1
    return r*s

def mlow(r):                   # Lemma 3: inf_{0<rho<r} f(rho) >= mlow(r), for 0 < r < 1
    assert 0 < r < 1
    if r <= Fr(1, 5):
        return (1 - r*r - 2*r**3)/6
    return min(Fr(59, 375), f(r))

def theta(n, d): return Fr(n-d, n*(d-1))

# ---- the new (two-cap) method: kappa - 1/kappa >= f(rho)/(2+theta) -----------------------------
def gam(c): k = 1+c; return k - 1/k
def ok_new(A, K, c):           # A >= 2+theta;  rules out K*rho < 1+c
    return A*gam(c) <= mlow((1+c)/K)

# ---- the paper's method with the sharper Step-3 estimate: K rho - 1 >= f(rho)/(2 alpha) ------------
def sqrt_up(x, den=10**6):     # rational q >= sqrt(x)
    q = Fr(isqrt(int(x*den*den)) + 1, den); assert q*q >= x; return q
def alpha_up(n, d): return (2 + sqrt_up(theta(n, d)))**2      # >= (2+sqrt(theta))^2
def ok_old(A, K, c):           # A >= 2*alpha
    return A*c <= mlow((1+c)/K)

def pairs(d0, K1):             # all (d,n), d>=d0, n>d, with C(n,d) < K1
    d = d0
    while d+1 < K1:
        n = d+1
        while comb(n, d) < K1:
            yield d, n; n += 1
        d += 1

def check(d0, c, K1, method):
    """True iff the argument proves K*lambda_d(n) >= 1+c for all d>=d0, n>d with C(n,d)<K1 (exact A),
       and for all d>=d0 with C(n,d)>=K1 (uniform bound on A)."""
    if method == 'new':
        Atail = 2 + Fr(1, d0-1)                      # 2+theta < 2+1/(d-1) <= 2+1/(d0-1)
        if not ok_new(Atail, K1, c): return False
        return all(ok_new(2+theta(n, d), comb(n, d), c) for d, n in pairs(d0, K1))
    else:
        q = 1 if d0 == 2 else sqrt_up(Fr(1, d0-1))   # sqrt(theta) < 1/sqrt(d0-1) <= q
        Atail = 2*(2+q)**2
        if not ok_old(Atail, K1, c): return False
        return all(ok_old(2*alpha_up(n, d), comb(n, d), c) for d, n in pairs(d0, K1))

def best_m(d0, K1, method, frac_den=1):
    # smallest m (step 1/frac_den) such that c = 1/m passes
    m = Fr(10)
    while not check(d0, 1/m, K1, method): m += Fr(1, frac_den)
    return m

if __name__ == '__main__':
    print("# goal 1 (paper's chain, d>=2, piecewise f): elementary facts")
    r0 = Fr(41, 122)
    print("  3*41/122 - 1 = 1/122:", 3*r0 - 1 == Fr(1, 122))
    print("  f(41/122) =", f(r0), ">= 9/61 :", f(r0) >= Fr(9, 61), "; 4/27 >= 9/61:", Fr(4, 27) >= Fr(9, 61),
          "; 59/375 >= 9/61:", Fr(59, 375) >= Fr(9, 61))
    print("  f(1/3) =", f(Fr(1, 3)), " f(1/5) =", f(Fr(1, 5)))
    print("  1/121 fails (needs f >= 18/121 at rho just below 1/3?):", Fr(4, 27) >= Fr(18, 121))
    rows = []
    for method in ['old', 'new']:
        for d0 in [2, 3, 8, 11]:
            # all n > d (fixed K >= d+1): enumerate C(n,d) < 3000, uniform tail beyond
            m_all = best_m(d0, 3000, method)
            # K >= 1000 only: check with tail bound only (K1 = 1000)
            m_K = Fr(10)
            Atail = (2+Fr(1, d0-1)) if method == 'new' else 2*(2+(1 if d0 == 2 else sqrt_up(Fr(1, d0-1))))**2
            okf = ok_new if method == 'new' else ok_old
            while not okf(Atail, 1000, 1/m_K): m_K += 1
            rows.append((method, d0, m_all, m_K))
            print(f"  method={method} d>={d0}: proved K*lambda >= 1+1/{m_all} for all n>d;"
                  f"  >= 1+1/{m_K} for K>=1000")
    # verify the headline claims once more, explicitly
    claims = [('old', 2, 122), ('new', 2, 36), ('new', 3, 30), ('new', 8, 26), ('new', 11, 25)]
    for meth, d0, m in claims:
        print(f"  CLAIM {meth} d>={d0} c=1/{m}:", check(d0, Fr(1, m), 3000, meth))
    for d0, m in [(2, 36), (3, 30), (8, 26), (11, 25)]:
        print(f"  CLAIM new d>={d0}, K>=1000, c=1/{m}:", ok_new(2+Fr(1, d0-1), 1000, Fr(1, m)))
