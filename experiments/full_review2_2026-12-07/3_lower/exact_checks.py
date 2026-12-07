# Exact checks (Fractions / sympy rationals and exact radicals) for packet 3_lower.
from fractions import Fraction as Fr
from math import comb
import sympy as sp

ok = lambda c, msg: print(("PASS " if c else "FAIL ") + msg)

# --- lem:bang flip identity (symbolic) ---
e, xi, m, a = sp.symbols('e xi m a', real=True)
# x = e*xi*u_l + rest ; write <x,u_l> = e*xi + a where a=<rest,u_l>; |x|^2 = |rest|^2 + 2 e xi a + e^2
R2 = sp.symbols('R2')
f = lambda s: (R2 + 2*e*s*a + e**2) - 2*e*s*m
x_ul = e*xi + a
diff = sp.expand(f(-xi) - f(xi))
target = sp.expand(4*e*xi*(m - x_ul) + 4*e**2)
ok(sp.simplify((diff - target).subs(xi**2, 1)) == 0 or sp.simplify(diff - target.subs(xi**2,1)) == 0, "bang flip change = 4e xi(m-<x,u>)+4e^2 (xi^2=1)")
print("   diff-target =", sp.factor(diff - target))

# --- two-caps integral identities ---
x, b, eps = sp.symbols('x b eps', positive=True)
I = sp.integrate((1-x)**2, (x, b-eps, b+eps))
ok(sp.simplify(I - (2*eps*(1-b)**2 + sp.Rational(2,3)*eps**3)) == 0, "int (1-x)^2 over [b-e,b+e]")
I2 = sp.integrate((1-x)**2, (x, 0, 1-eps))
ok(sp.simplify(I2 - (1-eps**3)/3) == 0, "int_0^{1-e}(1-x)^2 = (1-e^3)/3")
# final algebra: (1-e^3)/3 < 2 e Phi + (1+e)e^2/3  <=>  Phi > (1-e^2-2e^3)/(6e)
ok(sp.simplify(((1-eps**3)/3 - (1+eps)*eps**2/3)/(2*eps) - (1-eps**2-2*eps**3)/(6*eps)) == 0, "Phi bound algebra")

# Exact check of Phi(1) >= bound for many rational eps (compute Phi directly)
def Phi1(ep):
    s = Fr(0); j = 1
    while (2*j-1)*ep < 1:
        s += (1-(2*j-1)*ep)**2; j += 1
    return s
bad = [ep for ep in (Fr(k, 997) for k in range(1, 997)) if not Phi1(ep) > (1-ep**2-2*ep**3)/(6*ep)]
ok(not bad, "Phi(1) > (1-e^2-2e^3)/(6e) for e=k/997, k=1..996")

# --- incidences combinatorics: sum_F Xbar_F^2 = q sum_F A_F, and 1/(1-q)=1+theta ---
from itertools import combinations
import random
random.seed(1)
allok = True
for d in range(2, 5):
    for n in range(d+1, d+5):
        X = [Fr(random.randint(-50, 50), random.randint(1, 9)) for _ in range(n)]
        mean = sum(X, Fr(0))/n; X = [t-mean for t in X]
        q = Fr(n-d, d*(n-1)); th = Fr(n-d, n*(d-1))
        SX = sum((sum((X[i] for i in F), Fr(0))/d)**2 for F in combinations(range(n), d))
        SA = sum(sum((X[i]**2 for i in F), Fr(0))/d for F in combinations(range(n), d))
        allok &= (SX == q*SA) and (1/(1-q) == 1+th) and (0 < q < 1)
        allok &= comb(n-1,d-1)-comb(n-2,d-2) == comb(n-2,d-1) and Fr(comb(n-2,d-1)) == Fr(n-d,n-1)*comb(n-1,d-1)
ok(allok, "incidences identities, d=2..4, n=d+1..d+4 (random rational X)")

# --- tilts: 2z-z^2 with z=1-1/(Ke) equals 1-1/(Ke)^2 ---
K, ee = sp.symbols('K ee', positive=True)
z = 1 - 1/(K*ee)
ok(sp.simplify(K*(2*z-z**2) - (K*ee - 1/(K*ee))/ee) == 0, "K(2z-z^2) = (Ke-1/(Ke))/e")

# --- prop:alld arithmetic ---
r = Fr(46,135)
val = 1 - r**2 - 2*r**3
ok(val == Fr(1980043,2460375), "1-r^2-2r^3 = 1980043/2460375")
ok(val/18 == Fr(1980043,44286750), "/18")
ok(Fr(46,45)-Fr(45,46) == Fr(91,2070), "46/45-45/46 = 91/2070")
ok(91*44286750 < 1980043*2070, "91*44286750 < 1980043*2070  (contradiction)")
# 1/44 claim: comparison fails
r44 = Fr(45,44)/3
lhs = Fr(45,44) - Fr(44,45); rhs = (1 - r44**2 - 2*r44**3)/18
ok(lhs >= rhs, f"1/44: LHS {float(lhs):.6f} >= RHS {float(rhs):.6f} (comparison fails, as claimed)")
# Largest c with the K>=3, theta<1 comparison giving a contradiction (bisection, exact)
lo, hi = Fr(1,46), Fr(1,44)
def contra(c):
    X = 1+c; rr = X/3
    return X - 1/X < (1 - rr**2 - 2*rr**3)/18
for _ in range(40):
    mid = (lo+hi)/2
    lo, hi = (mid, hi) if contra(mid) else (lo, mid)
print("   threshold constant ~", float(lo), " (1/45 =", 1/45, ", 1/44 =", 1/44, ")")

# K >= d+1 >= 3; K>=4 unless (2,3)
ok(all(comb(n,d) >= d+1 for d in range(2,9) for n in range(d+1, d+30)), "C(n,d)>=d+1")
ok([(d,n) for d in range(2,9) for n in range(d+1,d+30) if comb(n,d) < 4] == [(2,3)], "K<4 only for (2,3)")

# --- cor:bang-large-n ---
dd = sp.symbols('d', positive=True)
g = (dd-1)/(6*(2*dd-1))
ok(sp.simplify(6*(2+1/(dd-1)) - 1/g) == 0, "6(2+1/(d-1)) = 1/g")
ok(sp.simplify(sp.diff(g, dd) - 1/(2*dd-1)**2/6) == 0 or sp.simplify(sp.diff(g,dd)) .is_positive, "g increasing")
print("   g' =", sp.simplify(sp.diff(g, dd)))
kap = lambda gg: (gg + sp.sqrt(gg**2+4))/2
ok(sp.simplify(kap(sp.Rational(1,18)) - (1+sp.sqrt(1297))/36) == 0, "kappa_2 = (1+sqrt1297)/36")
ok(sp.simplify(kap(sp.Rational(1,12)) - (1+sp.sqrt(577))/24) == 0, "kappa_inf = (1+sqrt577)/24")
ok(1297 > 36**2 and 577 > 24**2, "sqrt1297>36, sqrt577>24")
ok(sp.limit(g, dd, sp.oo) == sp.Rational(1,12), "g -> 1/12")
for KK in [4,5,6,10]:
    c = (1 - Fr(4,KK**2) - Fr(16,KK**3))
    ok(c > 0, f"1-4K^-2-16K^-3 > 0 at K={KK}: {c}")
ok(Fr(3,2) > Fr(1,12) and 2 - Fr(1,2) == Fr(3,2), "x-1/x at 2 = 3/2 > 1/12")

# --- prop:nearcentral: arccos(1-2e) = 2 arcsin sqrt e; f' formula ---
mu, ep = sp.symbols('mu ep', positive=True)
fe = sp.acos(mu-ep) - sp.acos(mu+ep)
ok(sp.simplify(sp.diff(fe, mu) - (1/sp.sqrt(1-(mu+ep)**2) - 1/sp.sqrt(1-(mu-ep)**2))) == 0, "f_eps' formula")
for t in [sp.Rational(1,10), sp.Rational(1,3), sp.Rational(9,10)]:
    ok(sp.simplify(sp.cos(2*sp.asin(sp.sqrt(t))) - (1-2*t)) == 0, f"cos(2 asin sqrt e)=1-2e at e={t}")
ok(sp.simplify(sp.acos(-ep) - sp.acos(ep) - 2*sp.asin(ep)) == 0 or abs(float((sp.acos(-sp.Rational(1,3))-sp.acos(sp.Rational(1,3))-2*sp.asin(sp.Rational(1,3))).evalf(50)))<1e-45, "arccos(-e)-arccos(e)=2arcsin e")

# Corollary barrier: bounds on y_i: 1-3c/2 > -(1-c/2) for c in (0,1)
cc = sp.symbols('c', positive=True)
ok(sp.simplify((1-3*cc/2) + (1-cc/2) - (2-2*cc)) == 0, "1-3c/2 + 1-c/2 = 2-2c > 0 for c<1")

# --- rem:square ---
s2 = sp.sqrt(2)
h = 1/sp.sqrt(10+4*s2)
ok(sp.simplify((4+(2+s2)**2)*h**2 - 1) == 0, "(4+(2+sqrt2)^2) h^2 = 1")
# h < 0.2528  <=> 10+4 sqrt2 > 1/0.2528^2 <=> 4 sqrt2 > 1/0.2528^2 - 10 =: A ; A>0 so square both sides
A = Fr(10**8, 2528**2) - 10
ok(A > 0 and 32 > A*A, f"h < 0.2528 (exact: 32 > A^2, A={float(A)})")
# sin(pi/12) = (sqrt6-sqrt2)/4 > 0.2588 : (sqrt6 - sqrt2) > 1.0352 ; square: 8 - 2 sqrt12 > 1.0352^2 ; sqrt12 < (8-1.0352^2)/2 =: Bq; Bq>0, 12 < Bq^2
Bq = (8 - Fr(10352,10000)**2)/2
ok(Bq > 0 and 12 < Bq*Bq, "sin(pi/12) > 0.2588 (exact)")
ok(sp.simplify(sp.sin(sp.pi/12) - (sp.sqrt(6)-s2)/4) == 0, "sin(pi/12)=(sqrt6-sqrt2)/4")
ok(Fr(46,45)/6 == Fr(23,135) and Fr(23,135) > Fr(170,1000), "46/(45*6)=23/135>0.170")
# distances from (0,1): h,h,1-h,1+h,1/sqrt2,1/sqrt2; min = h requires h<1/sqrt2 and h<1-h
ok(sp.simplify(h**2 - sp.Rational(1,2)) < 0 and (2*h - 1).evalf(50) < 0, "h < 1/sqrt2 and h < 1/2")
print("   16h =", sp.N(16*h, 12), " 16 sin(pi/12) =", sp.N(16*sp.sin(sp.pi/12), 12), "(evalf, 12 digits)")
ok(2*h**2 < 1, "square vertices lie in the disc")

# Exact-theta/K version for (d,n)=(2,4): K=6, theta=1/2 ; and Cor. bang-large-n's x_K for K=6
K6, th = 6, Fr(1,2)
lo, hi = Fr(1), Fr(2)
def contra2(X):  # is X - 1/X < (1-e^2-2e^3)/(6(2+th)) with e=X/K impossible-> returns True if chain contradicts at Ke=X
    e_ = X/K6
    return X - 1/X <= (1 - e_**2 - 2*e_**3)/(6*(2+th))
for _ in range(50):
    mid = (lo+hi)/2
    lo, hi = (mid, hi) if contra2(mid) else (lo, mid)
print("   (2,4) exact-theta constant: K*lambda >=", float(lo), " vs 46/45 =", 46/45, "; lambda_2(4) >=", float(lo/6))
c6 = (1 - Fr(4,36) - Fr(16,216))*Fr(1,18)
x6 = (c6 + sp.sqrt(sp.Rational(c6.numerator, c6.denominator)**2 + 4))/2
print("   Cor x_6 =", sp.N(x6, 12), " -> lambda_2(4) >=", sp.N(x6/6, 12), "(evalf)")
