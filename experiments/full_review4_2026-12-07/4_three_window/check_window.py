"""Checks for sec:window (lem:W, lem:opposite-caps, lem:caps, prop:window).
Run: python3 -I -B check_window.py
Section A is exact (Fractions / sympy rationals). Sections B-D are FLOATING POINT sanity checks."""
from fractions import Fraction as Fr
import sympy as sp
import math, random

print("=== A. exact ===")
# s = sin(pi/8) = sqrt(2-sqrt2)/2 < 0.382684  <=>  2-sqrt2 < (0.765368)^2 <=> sqrt2 > 2-(0.765368)^2
S = Fr(382684, 10**6); a = 2 - (2*S)**2
print("sin(pi/8) < 0.382684:", a < 0 or a*a < 2)
print("0.6 < 1 - 0.382684:", Fr(3, 5) < 1 - S)
# W(3/5) lower bound: -pi/2 + 3 sqrt(1-(s+3/5)^2) + 5(3/5-s) > 0.07 using s<S, pi<3.1416.
# The bound is decreasing in s, so take s=S; need 3 sqrt(X) > R with R = 0.07 + 1.5708 - 5(3/5-S).
X = 1 - (S + Fr(3, 5))**2; R = Fr(7, 100) + Fr(31416, 20000) - 5*(Fr(3, 5) - S)
print("R>0:", R > 0, " 9X > R^2:", 9*X > R*R, " margin 3sqrt(X)-R ~", float(3*sp.sqrt(sp.Rational(X.numerator, X.denominator)) - sp.Rational(R.numerator, R.denominator)))
# quadratic for W'
s, t = sp.symbols('s t', positive=True)
expr = sp.expand(25*(1-(s+t)**2) - 9*(1-(s-t)**2))
print("25(1-(s+t)^2)-9(1-(s-t)^2) + (16t^2+68st-16(1-s^2)) =", sp.simplify(expr + 16*t**2 + 68*s*t - 16*(1 - s**2)))
root = (sp.sqrt(64 + 225*s**2) - 17*s)/8
print("root satisfies quadratic:", sp.simplify((16*t**2 + 68*s*t - 16*(1-s**2)).subs(t, root)))
sv = sp.sin(sp.pi/8)
print("t* =", sp.N(root.subs(s, sv), 12), "  W(3/5) =", sp.N(sp.pi - 3*sp.asin(sv + sp.Rational(3,5)) - 5*sp.asin(sv - sp.Rational(3,5)), 12))
# bound on M+alpha
for K in (3, 4, 5):
    sK = sp.sin(sp.pi/(2*K)); cK = sp.cos(sp.pi/K)
    val = sp.nsimplify(sp.simplify(sK*cK/(1+cK)))
    print(f"K={K}: s cos/(1+cos) = {sp.N(sK*cK/(1+cK), 10)}")
print("K=4 claimed (sqrt2-1)sin(pi/8):", sp.N((sp.sqrt(2)-1)*sp.sin(sp.pi/8), 10),
      " diff:", sp.simplify(sp.sin(sp.pi/8)*sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4)) - (sp.sqrt(2)-1)*sp.sin(sp.pi/8)))
print("K=5 claimed (5-sqrt5)/20:", sp.N((5-sp.sqrt(5))/20, 10),
      " diff:", sp.simplify(sp.expand_trig(sp.sin(sp.pi/10)*sp.cos(sp.pi/5)/(1+sp.cos(sp.pi/5)) - (5-sp.sqrt(5))/20)))
# g = sin(3x)/sin(x) = 3-4 sin^2 x = 1+2cos 2x
x = sp.symbols('x')
print("g identities:", sp.simplify(sp.expand_trig(sp.sin(3*x)) - sp.sin(x)*(3 - 4*sp.sin(x)**2)),
      sp.simplify(3 - 4*sp.sin(x)**2 - 1 - 2*sp.cos(2*x)))
print("(g-1)/(g+1) - cos/(1+cos):", sp.simplify((2*sp.cos(2*x))/(2+2*sp.cos(2*x)) - sp.cos(2*x)/(1+sp.cos(2*x))))
# 3 pi (K+1) <= 8 K^{3/2} at K=3 using pi < 22/7: 12*22/7 < 41 < 8*3^{3/2}
print("12*pi<41 (pi<22/7):", 12*Fr(22, 7) < 41, " 41^2 < 64*27:", 41**2 < 64*27)
# gamma_i identity
a_, b_, c_ = sp.symbols('a b c')
print("sin(b-a)cos c - [sin(b-c)cos a + sin(c-a)cos b] =", sp.simplify(sp.expand_trig(sp.sin(b_-a_)*sp.cos(c_) - sp.sin(b_-c_)*sp.cos(a_) - sp.sin(c_-a_)*sp.cos(b_))))
print("sin(b-a)sin c - [...] =", sp.simplify(sp.expand_trig(sp.sin(b_-a_)*sp.sin(c_) - sp.sin(b_-c_)*sp.sin(a_) - sp.sin(c_-a_)*sp.sin(b_))))

print("=== B. FLOAT: lem:W(a) and admissibility of M (K=3..40) ===")
def W(K, tt):
    sK = math.sin(math.pi/(2*K))
    return math.pi - (K-1)*math.asin(sK+tt) - (K+1)*math.asin(sK-tt)
worst = 1
for K in range(3, 41):
    sK = math.sin(math.pi/(2*K)); mu = 2*math.sqrt(K)/(K+1) - sK
    m = min(W(K, mu*i/2000) for i in range(2001))
    worst = min(worst, m)
    c = math.cos(math.pi/K)
    assert sK + sK*c/(1+c) <= 2*math.sqrt(K)/(K+1)
print("FLOAT: min W_K on [0, 2sqrtK/(K+1)-s] over K=3..40:", worst)
print("FLOAT: min W_4 on [0,3/5]:", min(W(4, 0.6*i/10000) for i in range(10001)))

print("=== C. FLOAT: lem:opposite-caps random tests ===")
random.seed(3)
fails = 0
for it in range(20000):
    K = random.randint(3, 7); sK = math.sin(math.pi/(2*K))
    c = math.cos(math.pi/K); mu = 2*math.sqrt(K)/(K+1) - sK
    mu = random.uniform(0, mu)
    m = [random.uniform(-mu, mu) for _ in range(K)]
    iota = list(range(K)); random.shuffle(iota)
    zeta = [random.choice([1, -1]) for _ in range(K)]
    Z = lambda k: zeta[k % K] * (1 if (k % (2*K)) < K else -1)
    beta = [math.asin(sK + Z(k)*m[iota[k % K]]) for k in range(2*K)]
    l = [random.random() for _ in range(K)]; sc = math.pi/sum(l); l = [v*sc for v in l]
    phis = [l[j % K] - beta[j] - beta[(j+K+1) % (2*K)] for j in range(2*K)]
    if max(phis) < -1e-12:
        fails += 1
print("FLOAT: opposite-caps failures:", fails)

print("=== D. FLOAT: prop:window random tests (d=2,3,4) ===")
def normv(v): n = math.sqrt(sum(a*a for a in v)); return [a/n for a in v]
def dot(u, v): return sum(a*b for a, b in zip(u, v))
random.seed(5)
worst_margin = 9
for it in range(3000):
    d = random.choice([2, 3, 4]); K = d+1; sK = math.sin(math.pi/(2*K)); c = math.cos(math.pi/K)
    B = sK*c/(1+c); frac = random.random(); M = frac*B; al = B - M
    # random orthonormal e1,e2
    e1 = normv([random.gauss(0, 1) for _ in range(d)])
    e2 = [random.gauss(0, 1) for _ in range(d)]; pr = dot(e1, e2); e2 = normv([a - pr*b for a, b in zip(e2, e1)])
    us, ms = [], []
    for k in range(K):
        q = [math.cos(k*math.pi/K)*a + math.sin(k*math.pi/K)*b for a, b in zip(e1, e2)]
        pert = [random.gauss(0, 1) for _ in range(d)]; r = random.uniform(0, al)
        pert = normv(pert); v = [a + r*0.999*b for a, b in zip(q, pert)]
        u = normv(v)
        if math.sqrt(sum((a-b)**2 for a, b in zip(u, q))) > al:  # keep only admissible ones
            u = q
        z = random.choice([1, -1])
        us.append([z*a for a in u]); ms.append(z*random.uniform(-M, M))
    # search sphere for a point at distance >= s from all hyperplanes (random + local)
    best = -1
    for _ in range(4000 if d > 2 else 2000):
        X = normv([random.gauss(0, 1) for _ in range(d)])
        best = max(best, min(abs(dot(X, u) - m) for u, m in zip(us, ms)))
    worst_margin = min(worst_margin, best - sK)
print("FLOAT: min over instances of (best sampled min-dist - s):", worst_margin, "(slightly negative is sampling error)")
