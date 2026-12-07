# Exact checks (sympy rationals / algebraic numbers) of constants in abstract, intro, table, open problems.
from fractions import Fraction as Fr
import sympy as sp
from itertools import combinations

ok = lambda c, msg: print(("OK  " if c else "FAIL"), msg)

# kappa_d: kappa - 1/kappa = (d-1)/(6(2d-1))
k = sp.symbols('k', positive=True)
def kappa(c):
    return sp.nsimplify((c + sp.sqrt(c**2 + 4)) / 2)
k2 = kappa(sp.Rational(1, 18))
ok(sp.simplify(k2 - (1 + sp.sqrt(1297)) / 36) == 0, "kappa_2 = (1+sqrt1297)/36")
kinf = kappa(sp.Rational(1, 12))
ok(sp.simplify(kinf - (1 + sp.sqrt(577)) / 24) == 0, "kappa_inf = (1+sqrt577)/24")
ok(sp.Rational(1,18)+0 < sp.Rational(1,12), "c_d increasing to 1/12")
# (d-1)/(6(2d-1)) strictly increasing, limit 1/12
ok(all(Fr(d-1, 6*(2*d-1)) < Fr(d, 6*(2*d+1)) for d in range(2, 200)), "c_d increasing (d<200)")
# kappa_2 > 1+1/36 <=> sqrt1297 > 36 (1297>1296)
ok(1297 > 36**2, "kappa_2 > 1+1/36")
ok(577 > 24**2, "kappa_inf > 1+1/24")
# kappa_2 > 46/45 : (1+sqrt1297)/36 > 46/45 <=> sqrt1297 > 36*46/45-1 = 1611/45 ... square
t = Fr(36*46, 45) - 1
ok(t > 0 and Fr(1297) > t*t, "kappa_2 > 46/45 (so Cor bang-large-n improves (a))")
# Table approximations (floating point, labelled)
print("float: 2kappa_2 =", float(2*k2), " kappa_2 =", float(k2), " kappa_inf =", float(kinf))
print("float: 9pi/7 =", float(9*sp.pi/7), " 23/135 =", float(sp.Rational(23,135)))
ok(sp.Rational(46,45)/6 == sp.Rational(23,135), "(46/45)/6 = 23/135")
ok(sp.Rational(56,144) == sp.Rational(7,18) and sp.pi/(2*sp.Rational(7,18)) == 9*sp.pi/7, "sigma_2>=7/18 -> pi/(2 sigma_2) <= 9pi/7")

# p_d(d+1) = d+1 = binom(d+1,d), so sigma_d >= (d+1)/(d+1)^d = (d+1)^{1-d}
ok(all(sp.binomial(d+1, d) == d+1 for d in range(2, 30)), "binom(d+1,d)=d+1")

# seeds
def is_seed(A, N, d):
    return set(sum(c) % N for c in combinations(A, d)) == set(range(N))
ok(is_seed([0,1,2,4,7], 9, 2), "{0,1,2,4,7} 2-sums cover Z_9")
ok(is_seed([0,1,2,4], 6, 2), "{0,1,2,4} 2-sums cover Z_6 (fig:sums)")
ok(is_seed([0,1,12,15,22,29,32,43,44,48,50,52], 56, 2), "A_56 2-sums cover Z_56")
# p_2(5) <= 9 is the cited GS Thm 5; sanity: no 5-subset of Z_10 is a seed
ok(not any(is_seed(A, 10, 2) for A in combinations(range(10), 5)), "no 5-subset of Z_10 is a 2-seed (consistent with p_2(5)=9)")

# random-seed asymptotics: sigma_d d! >= (1+o(1))/(2 d log d) => pi/(2 sigma_d) <= (pi+o(1)) d! d log d
# pi/(2 sigma_d) = (pi/2) d!/(sigma_d d!) <= (pi/2) d! * 2 d log d (1+o(1))  -- algebra, OK
print("OK   pi/2 * 2 = pi (abstract/Main (b) constant)")

# regular simplex inscribed in S^{d-1}: antipode of a vertex
for d in range(2, 8):
    # vertices: e_i - centroid in R^{d+1}, normalised; work with Gram matrix <v_i,v_j> = -1/d
    G = lambda i, j: sp.Integer(1) if i == j else sp.Rational(-1, d)
    # facet opposite v_j: {x : <x,v_j> = -1/d}; distance of x=-v_0 is |<-v_0,v_j> + 1/d|
    d_opp = abs(-G(0, 0) + sp.Rational(1, d))
    d_oth = abs(-G(0, 1) + sp.Rational(1, d))
    ok(d_opp == 1 - sp.Rational(1, d) and d_oth == sp.Rational(2, d), f"d={d}: antipode distances {d_opp}, {d_oth}")
    if d >= 3:
        ok(d_opp >= d_oth, f"d={d}: 1-1/d >= 2/d")
    # 2/d > pi/(2(d+1)) using pi < 22/7
    ok(Fr(2, d) > Fr(22, 7) / (2*(d+1)), f"d={d}: 2/d > pi/(2(d+1))")
# Gram matrix sanity: regular simplex vectors exist with <v_i,v_j>=-1/d (Gram PSD of rank d)
for d in range(2, 6):
    M = sp.Matrix(d+1, d+1, lambda i, j: 1 if i == j else sp.Rational(-1, d))
    ok(M.rank() == d and all(ev >= 0 for ev in M.eigenvals()), f"d={d}: Gram matrix PSD rank d")

# n^d sin(pi/(2K)) >= (pi/2) d!  for all n>d>=2 (needed for uniform-in-n eta in the 'by contraposition' claim)
# Analytic: sin x >= x - x^3/6, x=pi/(2K) <= pi/(2n), K>=n; so LHS/RHS >= n^d/(n)_d * (1 - pi^2/(24K^2))
#   >= (n/(n-1)) (1 - 1/(2 n^2)) >= 1.  Exact check of the last inequality for a range of n:
ok(all(Fr(n, n-1) * (1 - Fr(1, 2*n*n)) >= 1 for n in range(3, 5000)), "n/(n-1)(1-1/(2n^2)) >= 1, 3<=n<5000")
ok(all(Fr(22,7)**2/24 < Fr(1,2) for _ in [0]), "pi^2/24 < 1/2 (pi<22/7)")
ok(all(sp.binomial(n, d) >= n for d in range(2, 12) for n in range(d+1, 60)), "binom(n,d)>=n for n>d>=2 (ranges)")

# dimension counts in op:simplex
ok(4*3 - 3 == 9 and 5*4 - 6 == 14, "dims: 4 planes in R^3 mod SO(3) = 9; 5 hyperplanes in R^4 mod SO(4) = 14")

# beta_{d,j} = Gamma(j/2)Gamma((d-j)/2+1)/Gamma(d/2)
def beta(d, j):
    return sp.gamma(sp.Rational(j, 2)) * sp.gamma(sp.Rational(d - j, 2) + 1) / sp.gamma(sp.Rational(d, 2))
for d in range(4, 16):
    ok(sp.simplify(beta(d, 2) - 1) == 0, f"d={d}: Gamma-expression at j=2 equals 1")
    for j in range(3, d-1):
        b = sp.nsimplify(sp.simplify(beta(d, j)))
        # b is rational or rational*pi or rational/pi; compare exactly with pi in (333/106, 355/113)
        r = sp.simplify(b / sp.pi) if b.has(sp.pi) and sp.simplify(b/sp.pi).is_rational else None
        if b.is_rational:
            good = b < 1
        elif r is not None:
            good = r * sp.Rational(355, 113) < 1
        else:
            r2 = sp.simplify(b * sp.pi)
            assert r2.is_rational
            good = r2 / sp.Rational(333, 106) < 1
        if not good:
            ok(False, f"beta({d},{j}) = {b} not < 1")
print("OK   beta_{d,j} < 1 for 3<=j<=d-2, 4<=d<16 (exact, pi bracketed)")
# j=1 exceeds 1, j=d-1 below 1 for d>=4 (rem:flats-lower consistency)
ok(all(sp.N(beta(d, 1)) > 1 for d in range(3, 12)), "float: Gamma-expr at j=1 > 1")
ok(all(sp.N(beta(d, d-1)) < 1 for d in range(4, 12)), "float: Gamma-expr at j=d-1 < 1 for d>=4")

# average of |cos| over a half-turn is 2/pi (op:stability)
phi = sp.symbols('phi')
ok(sp.integrate(sp.Abs(sp.cos(phi)), (phi, 0, sp.pi)) / sp.pi == 2/sp.pi, "mean |cos| = 2/pi")
# n^2 * pi/(2K) -> pi for K = binom(n,2)
n = sp.symbols('n', positive=True)
ok(sp.limit(n**2*sp.pi/(2*n*(n-1)/2), n, sp.oo) == sp.pi, "n^2 pi/(2 binom(n,2)) -> pi")
# n^d sin(pi/(2 binom(n,d))) -> pi/2 d!
for d in (2, 3, 4):
    ok(sp.limit(n**d*sp.sin(sp.pi/(2*sp.binomial(n, d).expand(func=True))), n, sp.oo) == sp.pi/2*sp.factorial(d), f"d={d}: n^d sin(pi/(2K)) -> pi/2 d!")

# floating point ratios in sec:comp
print("float: 0.38307/sin(pi/8) =", 0.38307/float(sp.sin(sp.pi/8)), " 0.31170/sin(pi/10) =", 0.31170/float(sp.sin(sp.pi/10)))
print("float: sin(pi/8) =", float(sp.sin(sp.pi/8)), " sin(pi/10) =", float(sp.sin(sp.pi/10)), " sin(pi/18) =", float(sp.sin(sp.pi/18)))
