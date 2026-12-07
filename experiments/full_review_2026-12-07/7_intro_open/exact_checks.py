"""Exact checks for packet 7_intro_open (ints, Fractions, sympy algebraic numbers).
Each check prints OK/FAIL. Run: python3 -I -B exact_checks.py
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, factorial
import sympy as sp

def ok(name, cond):
    print(("OK   " if cond else "FAIL ") + name)

def is_true(expr):
    # exact decision of a sympy relational between algebraic numbers
    r = sp.simplify(expr)
    return bool(r)

# --- additive bases -----------------------------------------------------------
def covers(A, N, d):
    return {sum(c) % N for c in combinations(A, d)} == set(range(N))

ok("Z_9: pair sums of {0,1,2,4,7} cover", covers([0,1,2,4,7], 9, 2))
ok("Z_6: pair sums of {0,1,2,4} cover (Fig. sums)", covers([0,1,2,4], 6, 2))
A56 = [0,1,12,15,22,29,32,43,44,48,50,52]
ok("Z_56: Haanpaa seed covers, |A|=12", covers(A56, 56, 2) and len(set(A56)) == 12)
ok("56/144 = 7/18", Fr(56,144) == Fr(7,18))
ok("pi/(2*7/18) = 9pi/7", Fr(1,2) / Fr(7,18) == Fr(9,7))
# exhaustive: p_2(5) <= 9 (independent of [GS]): no 5-subset of Z_10 works
ok("no 5-subset of Z_10 has all pair sums (p_2(5)<=9)",
   not any(covers(A, 10, 2) for A in combinations(range(10), 5)))
# p_d(d+1) = d+1 and Z_n works for n>d (Prop B-blowup(a) lower bound)
for d in range(2, 7):
    ok(f"d={d}: Z_(d+1) itself covers with d distinct summands", covers(range(d+1), d+1, d))
    ok(f"d={d}: Z_(d+2) covered by d-sums of Z_(d+2)", covers(range(d+2), d+2, d))

# --- Bang normalisation n^d >= d! C(n,d) ---------------------------------------
ok("n^d >= d! C(n,d) for 2<=d<=8, d<n<=60",
   all(n**d >= factorial(d) * comb(n, d) for d in range(2, 9) for n in range(d+1, 61)))
ok("(1+1/45)/6 = 23/135 and 23/135 > 0.170", Fr(46,45)/6 == Fr(23,135) and Fr(23,135) > Fr(170,1000))

# --- kappa_d -------------------------------------------------------------------
k = sp.symbols('k', positive=True)
def kappa(c):
    return (c + sp.sqrt(c**2 + 4)) / 2
c2 = sp.Rational(2-1, 6*(2*2-1))
k2 = kappa(c2)
ok("kappa_2 = (1+sqrt1297)/36", sp.simplify(k2 - (1+sp.sqrt(1297))/36) == 0)
ok("kappa_2 - 1/kappa_2 = 1/18", sp.simplify(k2 - 1/k2 - sp.Rational(1,18)) == 0)
ok("kappa_2 > 37/36 (1297>1296)", 1297 > 36**2)
kinf = kappa(sp.Rational(1,12))
ok("kappa_inf = (1+sqrt577)/24", sp.simplify(kinf - (1+sp.sqrt(577))/24) == 0)
ok("kappa_inf > 25/24 (577>576)", 577 > 24**2)
cs = [Fr(d-1, 6*(2*d-1)) for d in range(2, 200)]
ok("c_d=(d-1)/(6(2d-1)) strictly increasing, <1/12", all(a < b for a, b in zip(cs, cs[1:])) and all(c < Fr(1,12) for c in cs))
ok("kappa_2 > 46/45 (so Cor improves Main (a))", is_true(k2 > sp.Rational(46,45)))
# displayed decimals
ok("kappa_2 in [1.0281,1.0282] -> '1.028'", is_true(k2 > sp.Rational(10281,10000)) and is_true(k2 < sp.Rational(10282,10000)))
ok("2kappa_2 in [2.0563,2.0564] -> '2.056'", is_true(2*k2 > sp.Rational(20563,10000)) and is_true(2*k2 < sp.Rational(20564,10000)))
ok("kappa_inf in [1.0425,1.0426] -> '1.043'", is_true(kinf > sp.Rational(10425,10000)) and is_true(kinf < sp.Rational(10426,10000)))
# limit of the second-moment RHS: 6(2+theta) with theta->1/(d-1) equals 6(2d-1)/(d-1)
ok("6(2+1/(d-1)) = 6(2d-1)/(d-1), d=2..50",
   all(6*(2+Fr(1,d-1)) == Fr(6*(2*d-1), d-1) for d in range(2, 51)))

# --- square (Remark rem:square) -----------------------------------------------
r2 = sp.sqrt(2)
h = 1/sp.sqrt(10+4*r2)
ok("(4+(2+sqrt2)^2) h^2 = 1", sp.simplify((4+(2+r2)**2)*h**2 - 1) == 0)
ok("h < 0.2528", is_true(h < sp.Rational(2528,10000)))
s12 = (sp.sqrt(6)-sp.sqrt(2))/4
ok("sin(pi/12) = (sqrt6-sqrt2)/4", sp.simplify(sp.sin(sp.pi/12) - s12) == 0)
ok("0.2588 < sin(pi/12)", is_true(s12 > sp.Rational(2588,10000)))
ok("16h in [4.043,4.045]", is_true(16*h > sp.Rational(4043,1000)) and is_true(16*h < sp.Rational(4045,1000)))
ok("16 sin(pi/12) in [4.14,4.15]", is_true(16*s12 > sp.Rational(414,100)) and is_true(16*s12 < sp.Rational(415,100)))
ok("16h > pi (does not beat pi)", is_true(16*h > sp.pi))
# distances from (0,1) to the six lines
x = sp.Matrix([0, 1])
lines = [((1,0), h), ((1,0), -h), ((0,1), h), ((0,1), -h), ((-1/r2, 1/r2), 0), ((1/r2, 1/r2), 0)]
ds = [sp.simplify(abs(x[0]*u[0] + x[1]*u[1] - m)) for u, m in lines]
expected = [h, h, 1-h, 1+h, 1/r2, 1/r2]
ok("distances at (0,1) are h,h,1-h,1+h,1/sqrt2,1/sqrt2",
   all(sp.simplify(dd - ee) == 0 for dd, ee in zip(ds, [h, h, 1-h, 1+h, 1/r2, 1/r2])))
ok("min of these is h", all(is_true(dd >= h) for dd in ds))

# --- regular simplex antipode -------------------------------------------------
for d in range(2, 9):
    # vertices: <v_i,v_j> = -1/d; facet opposite v_i: <x,v_i> = -1/d
    opp = 1 - Fr(1, d)        # | <-v0,v0> + 1/d |
    oth = Fr(1, d) + Fr(1, d) # | <-v0,v1> + 1/d |
    if d >= 3:
        ok(f"d={d}: 1-1/d >= 2/d", opp >= oth)
        ok(f"d={d}: 2/d > pi/(2(d+1))", is_true(sp.Rational(2, d) > sp.pi/(2*(d+1))))
# realise d=3 simplex exactly and check the two distances
v = [sp.Matrix(t)/sp.sqrt(3) for t in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
ok("d=3 tetrahedron: <v_i,v_j> = -1/3", all(sp.simplify(v[i].dot(v[j]) + sp.Rational(1,3)) == 0 for i in range(4) for j in range(4) if i != j))
dist_opp = abs((-v[0]).dot(v[0]) + sp.Rational(1,3))
dist_oth = abs((-v[0]).dot(v[1]) + sp.Rational(1,3))
ok("d=3: antipode distances 2/3 (opposite) and 2/3 (others)", dist_opp == sp.Rational(2,3) and dist_oth == sp.Rational(2,3))

# --- zone/pencil and table values ---------------------------------------------
n = sp.symbols('n', positive=True)
for d in range(2, 6):
    lim = sp.limit(n**d * sp.sin(sp.pi/(2*sp.prod([n-i for i in range(d)])/sp.factorial(d))), n, sp.oo)
    ok(f"d={d}: n^d sin(pi/(2C(n,d))) -> (pi/2) d!", sp.simplify(lim - sp.pi/2*sp.factorial(d)) == 0)
ok("sin(pi/6) = 1/2", sp.sin(sp.pi/6) == sp.Rational(1,2))
ok("sin(pi/10) = (sqrt5-1)/4", sp.simplify(sp.sin(sp.pi/10) - (sp.sqrt(5)-1)/4) == 0)
ok("sin(pi/18) in [0.1736,0.1737]", is_true(sp.sin(sp.pi/18) > sp.Rational(1736,10000)) and is_true(sp.sin(sp.pi/18) < sp.Rational(1737,10000)))
ok("9pi/7 in [4.039,4.040]", is_true(9*sp.pi/7 > sp.Rational(4039,1000)) and is_true(9*sp.pi/7 < sp.Rational(4040,1000)))
for d in range(4, 12):
    ok(f"d={d}: (46/45)/(d+1) < sin(pi/(2(d+1)))", is_true(sp.Rational(46,45)/(d+1) < sp.sin(sp.pi/(2*(d+1)))))
# sigma_d >= p_d(d+1)/(d+1)^d = (d+1)^(1-d)  => pi/(2 sigma_d) <= (pi/2)(d+1)^(d-1)
ok("(d+1)/(d+1)^d = (d+1)^(1-d)", all(Fr(d+1, (d+1)**d) == Fr(1, (d+1)**(d-1)) for d in range(2, 10)))
# Construction-theorem 'in particular': theta_k = pi(a_k+1/2)/N gives gap pi/N
for (A, N, d) in [([0,1,2,4,7], 9, 2), ([0,1,2,4], 6, 2), (A56, 56, 2)]:
    th = [Fr(2*a+1, 2*N) for a in A]                # in units of pi, in (0,1)
    sums = sorted({sum(c) % 1 for c in combinations(th, d)})
    gaps = [b - a for a, b in zip(sums, sums[1:])] + [sums[0] + 1 - sums[-1]]
    ok(f"N={N}: theta in (0,pi), largest gap of d-sums mod pi = pi/N", all(0 < t < 1 for t in th) and max(gaps) == Fr(1, N))
# Fig. d3: theta_k=(k-1/2)pi/4, triple sums mod pi, gaps pi/4
th = [Fr(2*k-1, 8) for k in range(1, 5)]
sums = sorted({sum(c) % 1 for c in combinations(th, 3)})
gaps = [b - a for a, b in zip(sums, sums[1:])] + [sums[0] + 1 - sums[-1]]
ok("Fig d3: triple sums have all gaps pi/4", set(gaps) == {Fr(1,4)})
xs = [-sp.cot(sp.pi*t) for t in th]
ok("Fig d3: eta=1/4 satisfies eta^2 x_k^2 < 1/2", all(is_true(sp.Rational(1,16)*xx**2 < sp.Rational(1,2)) for xx in xs))
ok("Fig d3: s=0.3 <= 1/sqrt2", is_true(sp.Rational(3,10) <= 1/sp.sqrt(2)))

# --- chord rule, circle through centre, chord identity ------------------------
a, b, t1, t2, s = sp.symbols('alpha beta theta1 theta2 s', real=True)
diff = sp.exp(sp.I*b) - sp.exp(sp.I*a)
ok("chord rule: e^{ib}-e^{ia} = 2i sin((b-a)/2) e^{i(a+b)/2}",
   sp.simplify(sp.expand_complex(diff - 2*sp.I*sp.sin((b-a)/2)*sp.exp(sp.I*(a+b)/2))) == 0)
def y(t):  # Lemma B-moment, d=2: s/(i - x), x=-cot t
    return s/(sp.I + sp.cot(t))
ok("s/(i+cot t) = s sin t e^{-it}", sp.simplify(sp.expand_complex(y(t1) - s*sp.sin(t1)*sp.exp(-sp.I*t1))) == 0)
ok("these points lie on |z + is/2| = s/2 (circle through 0)",
   sp.simplify(sp.expand_complex(sp.Abs(s*sp.sin(t1)*sp.exp(-sp.I*t1) + sp.I*s/2)**2 - s**2/4).subs(s, 1)) == 0)
# chord y(t1)-y(t2) is a real multiple of e^{-i(t1+t2)}  => direction -(t1+t2) mod pi
q = sp.simplify(sp.expand_complex((s*sp.sin(t1)*sp.exp(-sp.I*t1) - s*sp.sin(t2)*sp.exp(-sp.I*t2)) * sp.exp(sp.I*(t1+t2))))
ok("chord of moment points has direction -(theta1+theta2) mod pi", sp.simplify(sp.im(q)) == 0)
# chord identity dist(X,PQ) = |XP||XQ|/2 on the unit circle, exact rational points
def rp(m, nn):  # rational point on unit circle
    return (Fr(m*m - nn*nn, m*m + nn*nn), Fr(2*m*nn, m*m + nn*nn))
pts = [rp(m, nn) for m in range(-4, 5) for nn in range(1, 5)]
pts = list(dict.fromkeys(pts))[:14]
good = True
for X, P, Q in combinations(pts, 3):
    cross = (Q[0]-P[0])*(X[1]-P[1]) - (Q[1]-P[1])*(X[0]-P[0])
    dist2 = cross*cross / ((Q[0]-P[0])**2 + (Q[1]-P[1])**2)
    XP2 = (X[0]-P[0])**2 + (X[1]-P[1])**2
    XQ2 = (X[0]-Q[0])**2 + (X[1]-Q[1])**2
    good &= dist2 == XP2*XQ2/4
ok("chord identity dist(X,PQ)^2 = |XP|^2|XQ|^2/4 on 364 rational triples", good)

# --- parameter counts ----------------------------------------------------------
ok("d=3: 4 hyperplanes (12 params) mod O(3) (3) = 9", 4*3 - 3 == 9)
ok("d=4: 5 hyperplanes (20 params) mod O(4) (6) = 14", 5*4 - 6 == 14)

# --- Gamma constants (Remark prop:flats-lower, Open problem flats) -------------
def beta(d, j):
    return sp.gamma(sp.Rational(j, 2))*sp.gamma(sp.Rational(d-j, 2)+1)/sp.gamma(sp.Rational(d, 2))
def omega(m):
    return sp.pi**sp.Rational(m, 2)/sp.gamma(sp.Rational(m, 2)+1)
for d in range(3, 12):
    ok(f"d={d}: Gamma expr at j=1 exceeds 1", is_true(beta(d, 1) > 1))
    if d >= 4:
        ok(f"d={d}: Gamma expr at j=d-1 below 1", is_true(beta(d, d-1) < 1))
        ok(f"d={d}: beta_(d,2) = 1", sp.simplify(beta(d, 2) - 1) == 0)
    for j in range(2, d-1):
        ok(f"d={d},j={j}: omega_d/(omega_j omega_(d-j)) = (j/d) beta", sp.simplify(omega(d)/(omega(j)*omega(d-j)) - sp.Rational(j, d)*beta(d, j)) == 0)
        if j >= 3:
            ok(f"d={d},j={j}: beta < 1", is_true(beta(d, j) < 1))
ok("d=2: Gamma expr at j=1 is pi/2 > 1", sp.simplify(beta(2, 1) - sp.pi/2) == 0)

# --- strictness p_2(n) < C(n,2) for n = 5,6,7 (op:sigma; [GS, Thm 5]) and equality for n=3,4 -----
for nn in (5, 6, 7):
    N = comb(nn, 2)
    # WLOG 0 in A (translation by t shifts pair sums by 2t; for odd N a bijection; for even N
    # it is still a bijection of residues since x -> x+2t is a bijection), so fix 0
    hit = any(covers((0,) + A, N, 2) for A in combinations(range(1, N), nn - 1))
    ok(f"no {nn}-subset of Z_{N} has all pair sums => p_2({nn}) < C({nn},2)", not hit)
ok("p_2(3)=3: {0,1,2} in Z_3", covers([0,1,2], 3, 2))
