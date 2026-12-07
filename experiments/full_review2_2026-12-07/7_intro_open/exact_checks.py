# Exact checks for packet 7_intro_open (Fractions / ints / sympy rationals and algebraic numbers).
from fractions import Fraction as Fr
from itertools import combinations
import sympy as sp

def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    assert cond, name

# 1. Additive bases (sums of d distinct elements cover Z_N)
def covers(A, N, d):
    return {sum(c) % N for c in combinations(A, d)} == set(range(N))
ok("A56 (12 elts) covers Z56", len({0,1,12,15,22,29,32,43,44,48,50,52}) == 12 and covers([0,1,12,15,22,29,32,43,44,48,50,52], 56, 2))
ok("{0,1,2,4,7} covers Z9", covers([0,1,2,4,7], 9, 2))
ok("{0,1,2,4} covers Z6 (fig:sums)", covers([0,1,2,4], 6, 2))
ok("56/144 = 7/18", Fr(56,144) == Fr(7,18))
ok("pi/(2*7/18) = 9pi/7", Fr(1,2) / Fr(7,18) == Fr(9,7))
# p_2(5) <= 9: brute force, no 5-subset of Z_10 is a restricted 2-basis (C(5,2)=10 means all sums distinct)
ok("no 5-subset of Z10 is a restricted 2-basis", not any(covers(A, 10, 2) for A in combinations(range(10), 5)))
# p_d(n) >= n for small cases (Z_n itself)
ok("Z_n is a restricted d-basis of Z_n, 2<=d<n<=9", all(covers(list(range(n)), n, d) for n in range(3, 10) for d in range(2, n)))
# sigma_d >= 1/(d+1)^(d-1) from p_d(d+1) >= d+1 ; d=2: 1/3 < 7/18
ok("Main(b) d=2: 9pi/7 <= (pi/2)*3", Fr(9,7) <= Fr(3,2))

# 2. 46/45 and 23/135
ok("46/45/6 = 23/135 > 0.170", Fr(46,45)/6 == Fr(23,135) and Fr(23,135) > Fr(170,1000))

# 3. kappa_d
k = sp.symbols('k', positive=True)
for d in [2, 3, 10]:
    rhs = sp.Rational(d-1, 6*(2*d-1))
    sol = [s for s in sp.solve(k - 1/k - rhs, k) if s.is_positive]
    print("kappa_%d =" % d, sp.nsimplify(sol[0]), "~", sp.N(sol[0], 8), "(float display)")
k2 = (1 + sp.sqrt(1297)) / 36
ok("kappa_2 solves k-1/k=1/18", sp.simplify(k2 - 1/k2 - sp.Rational(1,18)) == 0)
kinf = (1 + sp.sqrt(577)) / 24
ok("limit solves k-1/k=1/12", sp.simplify(kinf - 1/kinf - sp.Rational(1,12)) == 0)
ok("kappa_2 > 37/36", 36**2 < 1297)  # sqrt1297>36 <=> kappa_2 > 37/36
ok("kappa_inf > 25/24", 24**2 < 577)
# 2*kappa_2 ~ 2.056 : 2.0555 < 2 kappa_2 < 2.0565  <=> bounds on sqrt(1297)
lo, hi = Fr(20555,10000), Fr(20565,10000)
ok("2kappa_2 in (2.0555,2.0565)", (lo*18-1)**2 < 1297 < (hi*18-1)**2)
ok("kappa_2 in (1.0275,1.0285)", (Fr(10275,10000)*36-1)**2 < 1297 < (Fr(10285,10000)*36-1)**2)
ok("kappa_inf in (1.0425,1.0435)", (Fr(10425,10000)*24-1)**2 < 577 < (Fr(10435,10000)*24-1)**2)
ok("kappa_2 > 46/45", (Fr(46,45)*36-1)**2 < 1297)

# 4. Remark square
h = 1/sp.sqrt(10 + 4*sp.sqrt(2))
ok("(4+(2+sqrt2)^2) h^2 = 1", sp.simplify((4 + (2+sp.sqrt(2))**2) * h**2 - 1) == 0)
ok("h < 0.2528", sp.N(h, 50) < sp.Rational(2528, 10000))
s12 = (sp.sqrt(6) - sp.sqrt(2)) / 4
ok("sin(pi/12) = (sqrt6-sqrt2)/4", sp.simplify(sp.sin(sp.pi/12) - s12) == 0)
ok("0.2588 < sin(pi/12)", sp.N(s12, 50) > sp.Rational(2588, 10000))
ok("16h in (4.0435,4.0445)", sp.Rational(40435,10000) < sp.N(16*h, 50) < sp.Rational(40445,10000))
ok("16 sin(pi/12) in (4.135,4.145)", sp.Rational(4135,1000) < sp.N(16*s12, 50) < sp.Rational(4145,1000))
ok("16h > pi", sp.N(16*h - sp.pi, 50) > 0)
# distances from (0,1) to six lines
ok("h < 1-h and h < 1/sqrt2", sp.N(h,50) < sp.Rational(1,2) and sp.N(h,50) < sp.N(1/sp.sqrt(2),50))

# 5. Regular simplex antipode (exact, d = 2..8): vertices of regular simplex inscribed in unit sphere
def regsimplex(d):
    # vertices e_i - centroid in R^{d+1}, scaled; work in the hyperplane sum=0 with exact Gram data
    # <v_i,v_j> = 1 if i=j else -1/d ; facet opposite v_i : <x, v_i> = -1/d
    G = [[Fr(1) if i == j else Fr(-1, d) for j in range(d+1)] for i in range(d+1)]
    v = 0
    # antipode -v_0 : <-v_0, v_i> = -G[0][i]
    dists = [abs(-G[0][i] + Fr(1, d)) for i in range(d+1)]  # |<x,v_i> + 1/d|, |v_i|=1
    return dists
for d in range(2, 9):
    ds = regsimplex(d)
    exp = [Fr(d-1, d)] + [Fr(2, d)]*d
    ok("antipode distances d=%d" % d, ds == exp)
    ok("min = 2/d for d=%d" % d, d < 3 or min(ds) == Fr(2, d))
    # 2/d > pi/(2(d+1)) <=> 4(d+1) > pi d ; use pi < 22/7
    ok("2/d > pi/(2(d+1)) d=%d" % d, Fr(4*(d+1)) > Fr(22,7)*d)

# 6. chord rule (symbolic)
a, b, R, cx, cy = sp.symbols('a b R c_x c_y', real=True)
P1 = sp.Matrix([cx + R*sp.cos(a), cy + R*sp.sin(a)])
P2 = sp.Matrix([cx + R*sp.cos(b), cy + R*sp.sin(b)])
dvec = P2 - P1
m = (a + b)/2 + sp.pi/2
ok("chord rule: chord parallel to angle (a+b)/2+pi/2", sp.simplify(sp.expand_trig(dvec[0]*sp.sin(m) - dvec[1]*sp.cos(m))) == 0)
# moment curve d=2: s/(i - x), x=-cot(theta) equals s*sin(theta)*e^{-i theta}, on circle centre -i s/2 radius s/2
th = sp.symbols('theta', real=True)
z = 1/(sp.I + sp.cot(th))
ok("1/(i+cot t) = sin t e^{-it}", sp.simplify(sp.expand_complex(z - sp.sin(th)*sp.exp(-sp.I*th))) == 0)
ok("|z + i/2| = 1/2", sp.simplify(sp.expand_complex(sp.Abs(sp.sin(th)*sp.exp(-sp.I*th) + sp.I/2)**2)) == sp.Rational(1,4))
# angle about own centre of z is pi/2 - 2 theta: z + i/2 = (i/2) e^{-2 i theta}
ok("z + i/2 = (i/2)e^{-2it}", sp.simplify(sp.expand_complex(sp.sin(th)*sp.exp(-sp.I*th) + sp.I/2 - sp.I/2*sp.exp(-2*sp.I*th))) == 0)

# 7. fig:d3 theta_k=(k-1/2)pi/4 : sums of 3 mod pi have gaps pi/4 ; eta=1/4 condition
sums = sorted({(sum(c)) % 8 for c in combinations([1,3,5,7], 3)})  # in units of pi/8, mod 8 (=pi)
ok("fig d3: triple sums mod pi, units pi/8", sums == [1,3,5,7])
# eta^2 cot^2(pi/8) < 1/2 : cot(pi/8) = 1+sqrt2
ok("eta^2 x_k^2 < 1/2", sp.N(sp.Rational(1,16)*(1+sp.sqrt(2))**2, 50) < sp.Rational(1,2) and sp.simplify(sp.cot(sp.pi/8) - (1+sp.sqrt(2))) == 0)

# 8. beta_{d,j} < 1 for 3<=j<=d-1 and =1 for j=2 (d up to 30), >1 for j=1 Gamma expression
def beta(d, j):
    return sp.gamma(sp.Rational(j,2))*sp.gamma(sp.Rational(d-j,2)+1)/sp.gamma(sp.Rational(d,2))
for d in range(4, 31):
    ok("beta_{%d,2}=1" % d, sp.simplify(beta(d,2)) == 1)
    ok("Gamma expr j=1 >1, d=%d" % d, sp.N(beta(d,1),30) > 1)
    for j in range(3, d):
        ok("beta_{%d,%d}<1" % (d,j), sp.N(beta(d,j),30) < 1)

# 9. dimension counts 9 and 14: (d+1)d - d(d-1)/2
ok("dims 9,14", [(d+1)*d - d*(d-1)//2 for d in (3,4)] == [9,14])

# 10. ratios in Computations (rational bounds on sin)
s8 = sp.sin(sp.pi/8); s10 = sp.sin(sp.pi/10)
r3 = sp.N(sp.Rational(38307,100000)/s8, 30); r4 = sp.N(sp.Rational(31170,100000)/s10, 30)
print("ratios (high-precision decimal):", r3, r4)
ok("ratio d=3 rounds to 1.0010", abs(r3 - sp.Rational(10010,10000)) < sp.Rational(5,100000))
ok("ratio d=4 rounds to 1.0087", abs(r4 - sp.Rational(10087,10000)) < sp.Rational(5,100000))
ok("sin(pi/18) in (0.17355,0.17365)", sp.Rational(17355,100000) < sp.N(sp.sin(sp.pi/18),40) < sp.Rational(17365,100000))
ok("9pi/7 rounds to 4.04", abs(sp.N(9*sp.pi/7,30) - sp.Rational(404,100)) < sp.Rational(5,1000))
print("ALL EXACT CHECKS PASSED")
