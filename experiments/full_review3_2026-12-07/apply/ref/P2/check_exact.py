"""Exact checks (sympy / Fractions) for packet P2.
Run: python3 -I -B check_exact.py
"""
from fractions import Fraction as Fr
from itertools import combinations
import random
import sympy as sp

# 1. eq:pf and divided-difference dependency, exact with rational x_k (x = -cot theta is any real)
def lift(x):  # 1/(i - x) = (-x - i)/(1+x^2), as (re, im)
    d = 1 + x * x
    return (Fr(-x) / d, Fr(-1) / d)

def cF(xs):
    out = []
    for k, xk in enumerate(xs):
        p = Fr(1)
        for l, xl in enumerate(xs):
            if l != k:
                p *= (xk - xl)
        out.append(1 / p)
    return out

def cmul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

random.seed(1)
for d in range(2, 8):
    for trial in range(30):
        xs = random.sample([Fr(p, q) for p in range(-20, 21) for q in range(1, 6)], d)
        xs = list(dict.fromkeys(xs))
        if len(xs) < d:
            continue
        c = cF(xs)
        # moments e = 0..d-2 vanish, e = d-1 equals 1
        for e in range(d - 1):
            assert sum(ci * x**e for ci, x in zip(c, xs)) == 0
        assert sum(ci * x**(d-1) for ci, x in zip(c, xs)) == 1
        # partial fraction identity at z = i
        w = (Fr(0), Fr(0))
        for ci, x in zip(c, xs):
            a = lift(x)
            w = (w[0] + ci*a[0], w[1] + ci*a[1])
        prod = (Fr(1), Fr(0))
        for x in xs:
            prod = cmul(prod, (-x, Fr(1)))  # i - x
        assert cmul(w, prod) == (1, 0), (d, xs)
print("check 1 ok: moments and eq:pf exact for d=2..7 (random rational x)")

# 2. any d of the y_k(s) affinely independent (rank of differences = d-1), exact, s=1, eta=1
#    (eta, s only rescale coordinate blocks, so rank is unaffected)
def rank(M):
    M = [row[:] for row in M]
    r = 0
    cols = len(M[0]) if M else 0
    for col in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def y(x, d):
    a = lift(x)
    return [x**e for e in range(1, d - 1)] + [a[0], a[1]]

for d in range(2, 7):
    xs = sorted(set(random.sample([Fr(p, q) for p in range(-15, 16) for q in range(1, 4)], d + 3)))
    for F in combinations(xs, d):
        pts = [y(x, d) for x in F]
        diffs = [[p - q for p, q in zip(pt, pts[0])] for pt in pts[1:]]
        assert rank(diffs) == d - 1
print("check 2 ok: every d-subset affinely independent, d=2..6, n=d+3 random rational x")

# 3. corollary: theta_k = (k-1/2) pi/(d+1); P_s affinely independent at s=1.
#    Rigorous mpmath interval arithmetic for the determinant sign (not Fractions: entries are algebraic);
#    gap check in exact rationals (units of pi).
from mpmath import iv
iv.dps = 60
for d in range(2, 9):
    rows = []
    for k in range(1, d + 2):
        t = iv.mpf(2*k - 1) / (2*(d + 1)) * iv.pi
        x = -iv.cos(t) / iv.sin(t)
        rows.append([iv.mpf(1)] + [x**e for e in range(1, d - 1)] + [iv.sin(2*t)/2, (iv.cos(2*t) - 1)/2])
    # Laplace-free: Gaussian elimination in intervals with fixed pivot order may blow up; use Leibniz for d<=8 (9! terms)
    from itertools import permutations
    n = d + 1
    def sign(p):
        s = 1; p = list(p)
        for i in range(n):
            while p[i] != i:
                j = p[i]; p[i], p[j] = p[j], p[i]; s = -s
        return s
    D = iv.mpf(0)
    for p in permutations(range(n)):
        term = iv.mpf(sign(p))
        for i in range(n):
            term = term * rows[i][p[i]]
        D += term
    print(f"d={d}: det(s=1,eta=1) in [{iv.nstr(D.a, 12)}, {iv.nstr(D.b, 12)}]", flush=True)
    assert D.a > 0 or D.b < 0
    th = [Fr(2*k - 1, 2*(d + 1)) for k in range(1, d + 2)]
    sums = sorted({(sum(th) - th[l]) % 1 for l in range(d + 1)})
    gaps = [sums[i + 1] - sums[i] for i in range(len(sums) - 1)] + [1 - sums[-1] + sums[0]]
    assert len(sums) == d + 1 and all(g == Fr(1, d + 1) for g in gaps)
print("check 3 ok: simplex nondegenerate at s=1 (interval-certified sign) and G = pi/(d+1), d=2..8", flush=True)
