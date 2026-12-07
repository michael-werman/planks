# Exact checks (Fractions / ints / sympy rationals) for packet 3_lower.
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, factorial
import random
import sympy as sp

ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# --- Prop alld arithmetic
r = Fr(46, 135)
chk("r = 46/(45*3)", r == Fr(46, 45) / 3)
val = 1 - r**2 - 2 * r**3
chk("1-r^2-2r^3 = 1980043/2460375", val == Fr(1980043, 2460375))
chk("/18 = 1980043/44286750", val / 18 == Fr(1980043, 44286750))
chk("46/45-45/46 = 91/2070", Fr(46, 45) - Fr(45, 46) == Fr(91, 2070))
chk("91*44286750 < 1980043*2070", 91 * 44286750 < 1980043 * 2070)
chk("91/2070 < (1-r^2-2r^3)/18 (contradiction)", Fr(91, 2070) < val / 18)

# --- Remark: fails for 1/44
x = Fr(45, 44); r44 = x / 3
chk("1/44: x-1/x >= (1-r^2-2r^3)/18 (no contradiction)", x - 1 / x >= (1 - r44**2 - 2 * r44**3) / 18)
print("   1/44 values:", float(x - 1 / x), float((1 - r44**2 - 2 * r44**3) / 18), "(floats for display)")

# threshold t solving t-1/t = (1-(t/3)^2-2(t/3)^3)/18 (K=3, theta->1): sympy exact root isolation
t = sp.symbols('t', positive=True)
expr = sp.together((t - 1 / t) - (1 - (t / 3)**2 - 2 * (t / 3)**3) / 18)
num = sp.numer(expr)
roots = [rt for rt in sp.Poly(num, t).intervals() if rt[0][0] > 0]
print("   positive root intervals of comparison polynomial (K=3,theta=1):", roots)

# exact-parameter thresholds for small (d,n): root of x - 1/x = (1-(x/K)^2-2(x/K)^3)/(6(2+theta))
for d in range(2, 6):
    for n in range(d + 1, d + 4):
        K = comb(n, d); th = sp.Rational(n - d, n * (d - 1))
        e = sp.together((t - 1 / t) - (1 - (t / K)**2 - 2 * (t / K)**3) / (6 * (2 + th)))
        ivs = [iv for iv in sp.Poly(sp.numer(e), t).intervals(eps=sp.Rational(1, 10**8)) if iv[0][0] > 0]
        lo = ivs[0][0][0]
        chk(f"  (d,n)=({d},{n}) exact-parameter threshold {float(lo):.6f} > 46/45", lo > sp.Rational(46, 45))

# --- K = C(n,d) >= d+1 >= 3, and K>=4 unless (2,3)
good = all(comb(n, d) >= d + 1 for d in range(2, 30) for n in range(d + 1, d + 40))
chk("C(n,d)>=d+1", good)
bad = [(d, n) for d in range(2, 30) for n in range(d + 1, d + 40) if comb(n, d) < 4]
chk("K<4 only for (2,3)", bad == [(2, 3)])
chk("n^d >= d! C(n,d)", all(n**d >= factorial(d) * comb(n, d) for d in range(2, 12) for n in range(d + 1, 60)))

# --- Lemma incidences: identities
n_, d_ = sp.symbols('n d', positive=True)
q = (n_ - d_) / (d_ * (n_ - 1)); th = (n_ - d_) / (n_ * (d_ - 1))
chk("1/(1-q) = 1+theta", sp.simplify(1 / (1 - q) - (1 + th)) == 0)
chk("C(n-2,d-1) = (n-d)/(n-1) C(n-1,d-1) and C(n-1,d-1)-C(n-2,d-2)=C(n-2,d-1)",
    all(comb(n - 2, d - 1) * (n - 1) == (n - d) * comb(n - 1, d - 1) and comb(n - 1, d - 1) - comb(n - 2, d - 2) == comb(n - 2, d - 1)
        for d in range(2, 9) for n in range(d + 1, 20)))
random.seed(1)
allid = True
for d in range(2, 5):
    for n in range(d + 1, d + 5):
        X = [Fr(random.randint(-50, 50), random.randint(1, 9)) for _ in range(n)]
        m = sum(X) / n; X = [xx - m for xx in X]
        qq = Fr(n - d, d * (n - 1))
        SX = sum((sum(X[i] for i in F) / d) ** 2 for F in combinations(range(n), d))
        SA = sum(sum(X[i] ** 2 for i in F) / d for F in combinations(range(n), d))
        allid &= (SX == qq * SA) and (0 < qq < 1)
chk("sum_F Xbar_F^2 = q sum_F A_F (random rational X, sum 0)", allid)

# --- Lemma bang: flip identity (symbolic, with x as vector in R^3)
e1 = sp.symbols('e', positive=True)
u = [sp.Matrix(sp.symbols(f'u{i}_0:3')) for i in range(3)]
mm = sp.symbols('m0:3'); xi = sp.symbols('xi0:3')
def f(xis):
    xv = e1 * sum((xis[i] * u[i] for i in range(3)), sp.zeros(3, 1))
    return (xv.T * xv)[0] - 2 * e1 * sum(xis[i] * mm[i] for i in range(3)), xv
f0, xv = f(xi)
f1, _ = f([-xi[0], xi[1], xi[2]])
claimed = 4 * e1 * xi[0] * (mm[0] - (xv.T * u[0])[0]) + 4 * e1**2 * (u[0].T * u[0])[0]
diff = sp.expand(f1 - f0 - claimed).subs({xi[0]**2: 1})
chk("flip change = 4e xi_l(m_l-<x,u_l>) + 4e^2|u_l|^2 (xi_l^2=1)", sp.simplify(diff) == 0)

# --- Two caps: integral identity and Phi bound
b, eps, xx = sp.symbols('b eps x', positive=True)
chk("int_{b-e}^{b+e}(1-x)^2 = 2e(1-b)^2+2e^3/3",
    sp.simplify(sp.integrate((1 - xx)**2, (xx, b - eps, b + eps)) - (2 * eps * (1 - b)**2 + sp.Rational(2, 3) * eps**3)) == 0)
chk("int_0^{1-e}(1-x)^2 = (1-e^3)/3", sp.simplify(sp.integrate((1 - xx)**2, (xx, 0, 1 - eps)) - (1 - eps**3) / 3) == 0)
chk("(1-e^3)/3 - (1+e)e^2/3 = (1-e^2-2e^3)/3", sp.expand((1 - eps**3) / 3 - (1 + eps) * eps**2 / 3 - (1 - eps**2 - 2 * eps**3) / 3) == 0)
def Phi(a, e):
    s = Fr(0); j = 1
    while (2 * j - 1) * e < a:
        s += (a - (2 * j - 1) * e) ** 2; j += 1
    return s
allphi = True; worst = None
for den in range(2, 120):
    for nu in range(1, den):
        e = Fr(nu, den)
        lhs = Phi(Fr(1), e); rhs = (1 - e**2 - 2 * e**3) / (6 * e)
        allphi &= lhs > rhs
        ratio = lhs / rhs if rhs > 0 else None
        if ratio is not None and (worst is None or ratio < worst[0]):
            worst = (ratio, e)
chk("Phi(1) > (1-e^2-2e^3)/(6e) for all e=nu/den<1, den<120", allphi)
print("   min Phi(1)/bound ratio:", float(worst[0]), "at e =", worst[1])
# convexity midpoint: Phi(1+m)+Phi(1-m) >= 2Phi(1)
allc = all(Phi(1 + Fr(a, 20), Fr(c, 37)) + Phi(1 - Fr(a, 20), Fr(c, 37)) >= 2 * Phi(Fr(1), Fr(c, 37))
           for a in range(0, 21) for c in range(1, 37))
chk("Phi(1+m)+Phi(1-m) >= 2 Phi(1) (grid)", allc)

# --- Corollary bang-large-n constants
g = sp.symbols('g', positive=True)
kap = (g + sp.sqrt(g**2 + 4)) / 2
chk("kappa_2 = (1+sqrt1297)/36", sp.simplify(kap.subs(g, sp.Rational(1, 18)) - (1 + sp.sqrt(1297)) / 36) == 0)
chk("kappa_inf = (1+sqrt577)/24", sp.simplify(kap.subs(g, sp.Rational(1, 12)) - (1 + sp.sqrt(577)) / 24) == 0)
chk("kappa - 1/kappa = g", sp.simplify(kap - 1 / kap - g) == 0)
chk("1297>36^2, 577>24^2", 1297 > 36**2 and 577 > 24**2)
chk("1/g = 6(2+1/(d-1))", all(Fr(6 * (2 * d - 1), d - 1) == 6 * (2 + Fr(1, d - 1)) for d in range(2, 50)))
chk("g increasing to 1/12", all(Fr(d - 1, 6 * (2 * d - 1)) < Fr(d, 6 * (2 * d + 1)) < Fr(1, 12) for d in range(2, 200)))
chk("c_K>0 at K=4 (1-4/16-16/64=1/2)", 1 - Fr(4, 16) - Fr(16, 64) == Fr(1, 2))
chk("x-1/x at 2 is 3/2", 2 - Fr(1, 2) == Fr(3, 2))

# --- Barrier corollary MVT range: 1-3c/2 > -(1-c/2) for c in (0,1)
chk("1-3c/2 > -(1-c/2) iff c<1", all(1 - Fr(3, 2) * Fr(k, 100) > -(1 - Fr(k, 200)) for k in range(1, 100)))

# --- Remark square
s2 = sp.sqrt(2)
h = 1 / sp.sqrt(10 + 4 * s2)
chk("(4+(2+sqrt2)^2) h^2 = 1", sp.simplify((4 + (2 + s2)**2) * h**2 - 1) == 0)
chk("vertex in disc: 2h^2<=1", sp.simplify(2 * h**2) <= 1)
# h < 0.2528  <=>  10+4sqrt2 > 1/0.2528^2  <=> 4 sqrt2 > A, square both sides (A>0)
A = Fr(1) / Fr(2528, 10000)**2 - 10
chk("h < 0.2528 (exact: 32 > A^2, A>0)", A > 0 and 32 > A**2)
# 0.2588 < sin(pi/12) = (sqrt6-sqrt2)/4 ; sin^2(pi/12) = (2-sqrt3)/4
chk("sin(pi/12) = (sqrt6-sqrt2)/4", sp.simplify(sp.sin(sp.pi / 12) - (sp.sqrt(6) - sp.sqrt(2)) / 4) == 0)
B = Fr(2) - 4 * Fr(2588, 10000)**2  # need sqrt3 < B
chk("0.2588 < sin(pi/12) (exact: B>0, B^2>3)", B > 0 and B**2 > 3)
chk("h < 1/sqrt2 and h < 1-h (so min dist at (0,1) is h)", sp.N(h, 50) < sp.N(1 / s2, 50) and 2 * h**2 < 1 and sp.simplify(4 * h**2) < 1)
chk("23/135 = (46/45)/6 and > 0.170", Fr(46, 45) / 6 == Fr(23, 135) and Fr(23, 135) > Fr(170, 1000))
print("   16h =", sp.N(16 * h, 8), " 16 sin(pi/12) =", sp.N(16 * sp.sin(sp.pi / 12), 8), "(high-precision decimals, display)")
# 16 h < 4.044+5e-4 and > 4.0435 exactly
lo_, hi_ = Fr(40435, 10000), Fr(40445, 10000)
chk("16h in (4.0435,4.0445): 256/(10+4sqrt2) bounds", (Fr(256) / hi_**2 - 10) > 0 and (Fr(256) / hi_**2 - 10)**2 < 32 and (Fr(256) / lo_**2 - 10)**2 > 32)

print("ALL PASS" if ok else "SOME FAIL")
