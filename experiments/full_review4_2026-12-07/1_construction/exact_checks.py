"""Exact checks for packet 1_construction (lem:B-lemma2-flats, lem:B-moment, thmK, cor:simplex).
All arithmetic exact (Fractions / sympy rationals / Gaussian rationals). Run: python3 -I -B exact_checks.py"""
from fractions import Fraction as Fr
from itertools import combinations
import random
import sympy as sp

random.seed(12345)
ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

# ---------- 1. divided-difference weights: sum c_k x_k^e = 0 (e<=d-2), =1 (e=d-1); eq:pf at z=i ----------
I = sp.I
for d in range(2, 8):
    for trial in range(20):
        xs = random.sample(range(-40, 41), d)
        xs = [Fr(x, random.randint(1, 7)) for x in xs]
        if len(set(xs)) < d:
            continue
        c = []
        for k in range(d):
            p = Fr(1)
            for l in range(d):
                if l != k:
                    p *= xs[k] - xs[l]
            c.append(1 / p)
        for e in range(d):
            s = sum(ck * xk**e for ck, xk in zip(c, xs))
            check(s == (1 if e == d - 1 else 0), f"moment e={e} d={d}")
        lhs = sp.nsimplify(0)
        lhs = sum(sp.Rational(ck.numerator, ck.denominator) / (I - sp.Rational(xk.numerator, xk.denominator)) for ck, xk in zip(c, xs))
        rhs = 1 / sp.prod([I - sp.Rational(xk.numerator, xk.denominator) for xk in xs])
        check(sp.simplify(sp.expand_complex(lhs - rhs)) == 0, f"eq:pf first equality d={d}")
print("1. divided differences / eq:pf (first equality): done")

# ---------- 2. i - x = e^{i theta}/sin theta with x = -cot theta (symbolic, and exact at pi/8 etc.) ----------
th = sp.symbols('theta', positive=True)
expr = (I + sp.cot(th)) - sp.exp(I * th) / sp.sin(th)
check(sp.simplify(sp.expand_complex(sp.expand(expr.rewrite(sp.exp)))) == 0, "i+cot = e^{i th}/sin th")
# |1/(i-x)|^2 = 1/(1+x^2) = sin^2 theta
check(sp.simplify(1 / (1 + sp.cot(th)**2) - sp.sin(th)**2) == 0, "|a_k| = sin theta")
# second equality of eq:pf for d=3, theta = pi/8, 3pi/8, 5pi/8 exactly
ths = [sp.pi * k / 8 for k in (1, 3, 5)]
lhs = 1 / sp.prod([I + sp.cot(t) for t in ths])
rhs = sp.prod([sp.sin(t) for t in ths]) * sp.exp(-I * sum(ths))
check(sp.simplify(sp.expand_complex(lhs - rhs)) == 0, "eq:pf second equality at pi/8,3pi/8,5pi/8")
print("2. trig identities: done")

# ---------- 3. lem:B-lemma2-flats (i): affine independence; and w=0 gives dependence ----------
def rank_of(vectors):
    return sp.Matrix(vectors).rank()

def affine_dep(ts):
    # ts: list of j+1 points in R^{j-1}; return spanning vector of {beta: sum beta=0, sum beta t=0}
    j = len(ts) - 1
    rows = [[1] * (j + 1)] + [[ts[i][r] for i in range(j + 1)] for r in range(j - 1)]
    ns = sp.Matrix(rows).nullspace()
    return ns

for d in range(2, 7):
    for j in range(1, d):
        m = d - j + 1
        for trial in range(6):
            ts = [[sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(j - 1)] for _ in range(j + 1)]
            ns = affine_dep(ts)
            if len(ns) != 1:
                continue  # t's not affinely spanning; skip
            cvec = list(ns[0])
            a = [[sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(m)] for _ in range(j + 1)]
            w = [sum(cvec[i] * a[i][r] for i in range(j + 1)) for r in range(m)]
            s = sp.Rational(1, random.randint(1, 50))
            ys = [ts[i] + [s * x for x in a[i]] for i in range(j + 1)]
            diffs = [[ys[i][r] - ys[0][r] for r in range(d)] for i in range(1, j + 1)]
            rk = rank_of(diffs)
            if any(x != 0 for x in w):
                check(rk == j, f"(i) rank d={d} j={j}")
            # force w=0 by modifying a_0 so that sum c_i a_i = 0 (needs c_0 != 0)
            if cvec[0] != 0:
                a2 = [row[:] for row in a]
                a2[0] = [-(sum(cvec[i] * a[i][r] for i in range(1, j + 1))) / cvec[0] for r in range(m)]
                ys2 = [ts[i] + [s * x for x in a2[i]] for i in range(j + 1)]
                diffs2 = [[ys2[i][r] - ys2[0][r] for r in range(d)] for i in range(1, j + 1)]
                check(rank_of(diffs2) == j - 1, f"(i) w=0 should drop rank d={d} j={j}")
print("3. lemma (i) rank checks: done")

# ---------- 4. lem:B-lemma2-flats (ii): exact dist^2 to M_s vs L_w for a decreasing s ----------
def dist2_to_affine(x, base, dirs):
    B = sp.Matrix(dirs).T  # d x j
    v = sp.Matrix([xi - bi for xi, bi in zip(x, base)])
    P = B * (B.T * B).inv() * B.T
    r = v - P * v
    return (r.T * r)[0]

d, j = 4, 3
m = d - j + 1
ts = [[0, 0], [1, 0], [0, 1], [2, 3]]
cvec = list(affine_dep([[sp.Integer(a) for a in t] for t in ts])[0])
a = [[1, 2], [-1, 3], [2, -2], [0, 1]]
w = [sum(cvec[i] * a[i][r] for i in range(j + 1)) for r in range(m)]
x = [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 5), sp.Rational(1, 7)]
dirsL = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, w[0], w[1]]]
dL = dist2_to_affine(x, [0, 0, 0, 0], dirsL)
prev = None
for k in range(1, 7):
    s = sp.Rational(1, 10**k)
    ys = [ts[i] + [s * q for q in a[i]] for i in range(j + 1)]
    dirs = [[ys[i][r] - ys[0][r] for r in range(d)] for i in range(1, j + 1)]
    diff = abs(dist2_to_affine(x, ys[0], dirs) - dL)
    if prev is not None:
        check(diff < prev, "(ii) monotone decrease of |dist^2 - dist_L^2| in this example")
    prev = diff
check(prev < sp.Rational(1, 10**4), "(ii) convergence")
print("4. lemma (ii) exact convergence example: done; last |diff of dist^2| =", sp.N(prev, 5))

# ---------- 5. lem:B-moment points in ball: |y|^2 = eta^2|..|^2 + s^2/(1+x^2) < 1 exact ----------
# fig d3 data: theta_k=(k-1/2)pi/4, eta=1/4, d=3: x_k = -cot theta_k, eta^2 x_k^2 < 1/2 ?
for k in range(1, 5):
    xk = -sp.cot((k - sp.Rational(1, 2)) * sp.pi / 4)
    val = sp.Rational(1, 16) * xk**2
    check(sp.simplify(val - sp.Rational(1, 2)) < 0, f"eta condition fig d3, k={k}")
print("5. eta condition for fig:d3 data (eta=1/4): done")

# ---------- 6. thmK proof and cor:simplex: gaps in exact units ----------
def gap_units(vals, U):
    # vals: integers representing angles in units pi/U; return largest gap (in units) mod U
    vs = sorted(set(v % U for v in vals))
    if len(vs) == 1:
        return U
    gaps = [vs[i + 1] - vs[i] for i in range(len(vs) - 1)] + [vs[0] + U - vs[-1]]
    return max(gaps)

# thmK: theta_k = pi b_k/N + theta_0, theta_0 = pi * t0/(N*M) with 0<t0<M; units pi/(N*M)
def thmK_check(bs, N, d, M=7):
    for t0 in range(1, M):
        U = N * M
        th = [b * M + t0 for b in bs]
        check(all(0 < t < U for t in th) and len(set(th)) == len(th), "thmK theta in (0,pi), distinct")
        sums = [sum(c) for c in combinations(th, d)]
        check(gap_units(sums, U) == M, f"thmK gap = pi/N for N={N}")
    # covering property
    check(set(sum(c) % N for c in combinations(bs, d)) == set(range(N)), "basis property")

thmK_check([0, 1, 2, 4, 7], 9, 2)
thmK_check([0, 1, 2, 4], 6, 2)
# cor:simplex: theta_k = (2k-1) pi/(2(d+1)); units pi/(2(d+1))
for d in range(2, 30):
    U = 2 * (d + 1)
    th = [2 * k - 1 for k in range(1, d + 2)]
    check(all(0 < t < U for t in th), "simplex thetas in (0,pi)")
    sums = [sum(c) for c in combinations(th, d)]
    check(gap_units(sums, U) == 2, f"simplex gap pi/(d+1), d={d}")
print("6. gap computations: done")

print("ALL EXACT CHECKS PASSED" if ok else "SOME CHECK FAILED")
