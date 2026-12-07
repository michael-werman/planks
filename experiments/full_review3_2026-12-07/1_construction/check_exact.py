"""Exact checks (Fractions / sympy rationals) for packet 1_construction."""
from fractions import Fraction as Fr
from itertools import combinations
import sympy as sp

# ---------- Gaussian rationals ----------
class G:
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a + o.a, s.b + o.b)
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a - o.a, s.b - o.b)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a*s.a + s.b*s.b; return G(s.a/n, -s.b/n)
    def __eq__(s, o): o = o if isinstance(o, G) else G(o); return s.a == o.a and s.b == o.b
    def __repr__(s): return f"({s.a}+{s.b}i)"
I = G(0, 1)

def cF(xs):
    return [Fr(1) / prod_(xk - xl for xl in xs if xl != xk) for xk in xs]
def prod_(it):
    p = Fr(1)
    for v in it: p *= v
    return p

ok = True
# 1. partial fractions at z=i and moment identities sum c_k x_k^e = 0 (e<=d-2), =1 (e=d-1)
for xs in ([Fr(-3), Fr(1, 2), Fr(5)], [Fr(-2), Fr(-1, 3), Fr(0), Fr(7, 4)],
           [Fr(1), Fr(2)], [Fr(-5, 2), Fr(-1), Fr(1, 7), Fr(2), Fr(9)]):
    d = len(xs); c = cF(xs)
    for e in range(d - 1):
        ok &= sum(ck * xk**e for ck, xk in zip(c, xs)) == 0
    ok &= sum(ck * xk**(d - 1) for ck, xk in zip(c, xs)) == 1
    lhs = G(0)
    for ck, xk in zip(c, xs): lhs = lhs + ck * (I - xk).inv()
    rhs = G(1)
    for xk in xs: rhs = rhs * (I - xk)
    ok &= lhs == rhs.inv()
print("partial fractions + moment identities:", ok)

# 2. i - x = i + cot(th) = e^{i th}/sin th (symbolic), |1/(i-x)| = sin th on (0,pi)
th = sp.symbols('theta', positive=True)
e1 = sp.simplify(sp.expand_complex((sp.I + sp.cot(th)) * sp.sin(th) - sp.exp(sp.I * th)))
e2 = sp.simplify(1 / (1 + sp.cot(th)**2) - sp.sin(th)**2)
print("i+cot = e^{i th}/sin th:", e1 == 0, "; |1/(i-x)|^2 = sin^2:", e2 == 0)

# 3. Lemma (i): affine independence of d-subsets of y_k(s) exactly, rational s, eta
def rank(M):
    M = [row[:] for row in M]; r = 0; cols = len(M[0])
    for col in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def pts(xs, eta, s):
    d_ = None
    out = []
    for x in xs:
        a = (I - x).inv()
        out.append((x, a))
    return out
ok3 = True
for d, xs in ((3, [Fr(-3), Fr(-1, 2), Fr(1, 3), Fr(2), Fr(4)]), (4, [Fr(-2), Fr(-1), Fr(1, 2), Fr(3), Fr(5, 2)]),
              (2, [Fr(-1), Fr(0), Fr(1), Fr(3)])):
    for s in (Fr(1, 2), Fr(1, 1000), Fr(1, 10**9)):
        eta = Fr(1, 100)
        Y = []
        for x in xs:
            a = (I - x).inv()
            Y.append([eta * x**e for e in range(1, d - 1)] + [s * a.a, s * a.b])
        for F in combinations(range(len(xs)), d):
            M = [[Y[k][c] - Y[F[0]][c] for c in range(d)] for k in F[1:]]
            ok3 &= rank(M) == d - 1
            # w_F = sum c_k a_k equals 1/prod(i-x_k) (nonzero)
            c = cF([xs[k] for k in F]); w = G(0)
            for ck, k in zip(c, F): w = w + ck * (I - xs[k]).inv()
            ok3 &= not (w == G(0))
print("any d of y_k(s) affinely independent, w_F != 0:", ok3)

# 3b. affine independence of d+1 points is independent of s (Corollary)
d = 3; xs = [Fr(-3), Fr(-1, 2), Fr(1, 3), Fr(2)]
rk = set()
for s in (Fr(1), Fr(1, 7), Fr(1, 10**6)):
    Y = [[Fr(1, 10) * x] + [s * (I - x).inv().a, s * (I - x).inv().b] for x in xs]
    rk.add(rank([[Y[k][c] - Y[0][c] for c in range(d)] for k in range(1, d + 1)]))
print("rank of (d+1)-set for several s:", rk)

# 4. Construction theorem: brute force p_d(n) for small d,n under the reading
#    p_d(n) = max N : some n-subset of Z_N has every residue a sum of d distinct elements.
#    Then check theta sums mod pi are exactly N equally spaced points (units pi/N).
def covers(B, N, d):
    return len({sum(F) % N for F in combinations(B, d)}) == N
def p(d, n):
    best = None
    for N in range(1, sp.binomial(n, d) + 1):
        for B in combinations(range(1, N), n - 1):
            B = (0,) + B
            if covers(B, N, d): best = (N, B); break
    return best
ok4 = True
for d, n in ((2, 3), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6)):
    N, B = p(d, n)
    # theta_k = pi b_k/N + theta0 ; in units of pi/(N*M) take theta0 = 1 unit with M = 2 (0<theta0<pi/N)
    M = 2; units = [M * b + 1 for b in B]           # unit = pi/(N*M)
    assert all(0 < u < N * M for u in units)        # in (0,pi)
    sums = sorted({sum(F) % (N * M) for F in combinations(units, d)})
    gaps = [(sums[(i + 1) % len(sums)] - sums[i]) % (N * M) for i in range(len(sums))]
    ok4 &= len(sums) == N and set(gaps) == {M}
    print(f"  d={d} n={n}: p={N} (C(n,d)={sp.binomial(n,d)}) seed={B}; gaps (units pi/{N*M}) = {set(gaps)}")
print("construction theorem gaps = pi/N:", ok4)

# 5. Corollary: theta_k = (2k-1) units of pi/(2(d+1)); d-sums mod pi (=2(d+1) units) have all gaps 2 units
ok5 = True
for d in range(2, 12):
    U = 2 * (d + 1); units = [2 * k - 1 for k in range(1, d + 2)]
    sums = sorted({sum(F) % U for F in combinations(units, d)})
    gaps = [(sums[(i + 1) % len(sums)] - sums[i]) % U for i in range(len(sums))]
    ok5 &= len(sums) == d + 1 and set(gaps) == {2} and all(0 < u < U for u in units)
print("corollary gap = pi/(d+1) for d=2..11:", ok5)
