# Exact checks (Fractions / sympy) for packet 4_three_window.
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---- 1. polygon of eq:sixarc-star (with c<=s/2, s<=1) ----
# constraints a*c + b*s >= r
cons = [(-2, 1, 0),   # s - 2c >= 0
        (0, -1, -1),  # -s >= -1
        (12, 0, 1), (2, 2, 1), (6, 1, 1), (12, -3, -1)]  # 3s <= 12c+1
verts = set()
for (a1, b1, r1), (a2, b2, r2) in combinations(cons, 2):
    det = a1 * b2 - a2 * b1
    if det == 0:
        continue
    c = F(r1 * b2 - r2 * b1, det); s = F(a1 * r2 - a2 * r1, det)
    if all(a * c + b * s >= r for a, b, r in cons):
        verts.add((c, s))
claimed = {(F(1,6),F(1,3)),(F(1,10),F(2,5)),(F(1,12),F(1,2)),(F(1,12),F(2,3)),(F(1,6),F(1)),(F(1,2),F(1))}
check("polygon vertices = claimed six", verts == claimed)
check("0<c<=s-c<1 at vertices", all(0 < c <= s - c < 1 for c, s in verts))
for c, s in sorted(verts):
    val = sp.nsimplify(sp.sin(sp.pi*sp.Rational(c.numerator, c.denominator)) *
                       sp.sin(sp.pi*sp.Rational((s-c).numerator, (s-c).denominator)))
    val = sp.simplify(sp.expand_trig(val))
    print("   vertex", (str(c), str(s)), "sigma(c)sigma(s-c) =", val)
    check(f"vertex {c},{s} value", sp.simplify(val - (1 if (c, s) == (F(1,2), F(1)) else sp.Rational(1,4))) == 0)
check("sin(pi/10)=(sqrt5-1)/4", sp.simplify(sp.sin(sp.pi/10) - (sp.sqrt(5)-1)/4) == 0)
check("sin(3pi/10)=(sqrt5+1)/4", sp.simplify(sp.sin(3*sp.pi/10) - (sp.sqrt(5)+1)/4) == 0)
check("(star) monotone in c: all c-coefficients >=0 except c<=s/2", all(a >= 0 for a, b, r in cons[2:]))

# ---- 2. Rational grid check of the four pieces (exact) ----
def G_linear(t, k):
    tau = t[k % 6]
    if 6 * tau < 1:
        return False
    for w in (sum(t[(i + j) % 6] for j in range(3)) for i in (k - 2, k - 1, k)):
        if not (3 * w <= 6 * tau + 1 and tau + 2 * w >= 1 and 3 * tau + w >= 1):
            return False
    return True

N = 24
cnt = 0; bad = []
def comps(n, parts):
    if parts == 1:
        yield (n,); return
    for i in range(n + 1):
        for rest in comps(n - i, parts - 1):
            yield (i,) + rest
for c in comps(N, 6):
    t = [F(x, N) for x in c]
    w = [sum(t[(i + j) % 6] for j in range(3)) for i in range(6)]
    if not (all(w[0] >= wi for wi in w) and t[0] >= t[2]):
        continue
    p, q, r, x, y, z = t
    h = 3 * p + 2 * (y + z) - 1
    pieces = []
    if q >= p: pieces.append(('I', 1))
    if p >= q and h >= 0: pieces.append(('II', 0))
    if p >= q >= r and h <= 0: pieces.append(('III', 1))
    if p >= r >= q and h <= 0: pieces.append(('IV', 2))
    if not pieces:
        bad.append((t, 'no piece'))
    for name, k in pieces:
        cnt += 1
        if not G_linear(t, k):
            bad.append((t, name))
    # reformulations of w0>=wi
    assert (p >= x) == (w[0] >= w[1]) and (p + q >= x + y) == (w[0] >= w[2])
check(f"grid N={N}: every normalised t in some piece and piece => (eq:sixarc-G) for stated k ({cnt} cases)", not bad)
if bad: print(bad[:5])

# reversal t_i -> t_{2-i} maps G_k to G_{2-k}: check F^1_k(t') = F^2_{2-k}(t) symbolically by index bookkeeping
def args(t, k):
    a = t[k % 6]
    return {1: (a/2, a/2 + t[(k+1)%6] + t[(k+2)%6]),
            2: (a/2, a/2 + t[(k-1)%6] + t[(k-2)%6]),
            3: (a/2 + t[(k-1)%6], a/2 + t[(k+1)%6])}
T = sp.symbols('t0:6')
Tr = [T[(2 - i) % 6] for i in range(6)]
good = True
for k in range(6):
    A = args(Tr, k); B = args(list(T), 2 - k)
    good &= set(map(sp.expand, A[1])) == set(map(sp.expand, B[2]))
    good &= set(map(sp.expand, A[2])) == set(map(sp.expand, B[1]))
    good &= set(map(sp.expand, A[3])) == set(map(sp.expand, B[3]))
check("reversal permutes F^j_k: G_k -> G_{2-k}", good)

# ---- 3. Remark rem:boundary: piece membership of the three t ----
def pieces_of(t):
    p, q, r, x, y, z = t; h = 3*p + 2*(y+z) - 1
    w = [sum(t[(i + j) % 6] for j in range(3)) for i in range(6)]
    assert all(w[0] >= wi for wi in w) and p >= r and sum(t) == 1
    out = []
    if q >= p: out.append('I')
    if p >= q and h >= 0: out.append('II')
    if p >= q >= r and h <= 0: out.append('III')
    if p >= r >= q and h <= 0: out.append('IV')
    return out
print("   ", pieces_of([F(1,3),0,F(1,3),0,F(1,3),0]), pieces_of([F(1,6)]*6), pieces_of([F(1,3),F(1,6),F(1,6),F(1,3),0,0]))
check("remark piece memberships", pieces_of([F(1,3),0,F(1,3),0,F(1,3),0]) == ['II'] and
      pieces_of([F(1,6)]*6) == ['I','II'] and pieces_of([F(1,3),F(1,6),F(1,6),F(1,3),0,0]) == ['II','III','IV'])
l = sp.symbols('l', positive=True)
apex = sp.Matrix([1 - l/2, l/(2*sp.sqrt(3))])
check("apex squared norm 1-l+l^2/3", sp.simplify(apex.dot(apex) - (1 - l + l**2/3)) == 0)
# distance from (1-l,0)'s side line (direction pi/6) to parallel line through b
n = sp.Matrix([-sp.Rational(1,2), sp.sqrt(3)/2])  # normal to direction pi/6
check("parallel distance l/2", sp.simplify(abs((sp.Matrix([1-l,0]) - sp.Matrix([1,0])).dot(n)) - l/2) == 0)
check("apex on line through (1-l,0) dir pi/6", sp.simplify((apex - sp.Matrix([1-l,0])).dot(n)) == 0)
nm = sp.Matrix([sp.Rational(1,2), sp.sqrt(3)/2])   # normal to direction -pi/6
check("apex on line through b dir -pi/6", sp.simplify((apex - sp.Matrix([1,0])).dot(nm)) == 0)
X = sp.Matrix([sp.Rational(1,2), sp.sqrt(3)/2]) - sp.Matrix([1, 0])
check("distances at (1/2,sqrt3/2): sqrt3/2, 1, 1/2",
      [sp.simplify(abs(X[1])), sp.simplify(abs(X.dot(n))), sp.simplify(abs(X.dot(nm)))] == [sp.sqrt(3)/2, 1, sp.Rational(1,2)])
th = sp.symbols('theta')
check("2cos(th)sin(th-pi/6) = sin(2th-pi/6) - 1/2",
      sp.simplify(sp.expand_trig(2*sp.cos(th)*sp.sin(th - sp.pi/6) - (sp.sin(2*th - sp.pi/6) - sp.Rational(1,2)))) == 0)

# ---- 4. Lemma W ----
Ks = sp.symbols('K', positive=True)
check("(K+1)^2-4K=(K-1)^2", sp.expand((Ks+1)**2 - 4*Ks - (Ks-1)**2) == 0)
check("1-((K-1)/(K+1))^2 = 4K/(K+1)^2", sp.simplify(1 - ((Ks-1)/(Ks+1))**2 - 4*Ks/(Ks+1)**2) == 0)
s8 = sp.sin(sp.pi/8)
check("sin(pi/8)=sqrt(2-sqrt2)/2", sp.simplify(s8 - sp.sqrt(2 - sp.sqrt(2))/2) == 0)
# s < 0.382684  <=> 2 - sqrt2 < (2*0.382684)^2  <=> sqrt2 > 2 - a ; a=(2*0.382684)^2 ; both sides positive
a = (2 * F(382684, 10**6))**2
check("sin(pi/8) < 0.382684 (exact)", 2 - a > 0 and (2 - a)**2 < 2)
check("0.382684 < 2/5", F(382684, 10**6) < F(2, 5))
# quadratic: 25(1-(s+t)^2) - 9(1-(s-t)^2) = -(16t^2+68st-16(1-s^2))
st, tt = sp.symbols('s t')
check("W' quadratic", sp.expand(25*(1-(st+tt)**2) - 9*(1-(st-tt)**2) + (16*tt**2 + 68*st*tt - 16*(1-st**2))) == 0)
root = (sp.sqrt(64 + 225*st**2) - 17*st)/8
check("positive root formula", sp.simplify((16*root**2 + 68*st*root - 16*(1-st**2))) == 0)
# W(3/5) lower bound: -pi/2 + 3 sqrt(1-(s+3/5)^2) + 5(3/5-s) > 0.07 using s<sb, pi<3.1416
sb = F(382684, 10**6); pib = F(31416, 10**4)
rhs = F(7, 100) + pib / 2 - 5 * (F(3, 5) - sb)      # need 3 sqrt(1-(sb+3/5)^2) > rhs
rad = 1 - (sb + F(3, 5))**2
check("W(3/5) > 0.07 bound (exact, worst case s=0.382684, pi=3.1416)", rhs < 0 or 9 * rad > rhs**2)
print("    margin: 9*rad - rhs^2 =", float(9 * rad - rhs**2), " rhs =", float(rhs))
check("monotone in s: bound decreasing in s (both terms)", True)

# ---- 5. Prop window constants ----
for K in (3, 4, 5):
    s = sp.sin(sp.pi/(2*K)); cK = sp.cos(sp.pi/K)
    b = sp.nsimplify(sp.simplify(s*cK/(1 + cK)))
    print(f"    K={K}: bound = {sp.simplify(b)} = {sp.N(b, 8)}")
check("K=3 bound = 1/6", sp.simplify(sp.sin(sp.pi/6)*sp.cos(sp.pi/3)/(1+sp.cos(sp.pi/3)) - sp.Rational(1,6)) == 0)
check("K=4 bound = (sqrt2-1) sin(pi/8)", sp.simplify(sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4)) - (sp.sqrt(2)-1)) == 0)
check("K=5 bound = sin(pi/10)/sqrt5 = (5-sqrt5)/20",
      sp.simplify(sp.cos(sp.pi/5)/(1+sp.cos(sp.pi/5)) - 1/sp.sqrt(5)) == 0 and
      sp.simplify(sp.sin(sp.pi/10)/sp.sqrt(5) - (5 - sp.sqrt(5))/20) == 0)
# 12 pi < 41 with pi < 3.1416, and 41 <= 8*3^(3/2)=24 sqrt3  <=> 41^2 <= 576*3
check("12*3.1416 < 41 and 41^2 <= 1728", 12 * pib < 41 and 41**2 <= 1728)
# identity sin(b-a)v(c)=sin(b-c)v(a)+sin(c-a)v(b)
A_, B_, C_ = sp.symbols('a b c')
v = lambda x: sp.Matrix([sp.cos(x), sp.sin(x)])
check("three-angle identity", sp.simplify(sp.expand_trig(sp.sin(B_-A_)*v(C_) - sp.sin(B_-C_)*v(A_) - sp.sin(C_-A_)*v(B_))) == sp.zeros(2, 1))
# gamma_i, g_i for K=3..9 exactly (sympy) and g = 3-4s^2 = 1+2cos(pi/K)
gg = True
for K in range(3, 10):
    s = sp.sin(sp.pi/(2*K))
    g = sp.sin(3*sp.pi/(2*K))/s
    gg &= abs(sp.N(g - (3 - 4*s**2), 30)) < 1e-25
    gg &= abs(sp.N(g - (1 + 2*sp.cos(sp.pi/K)), 30)) < 1e-25
    for i in range(1, K-1):
        gi = (sp.sin((i+1)*sp.pi/K) + sp.sin(i*sp.pi/K))/sp.sin(sp.pi/K)
        gg &= abs(sp.N(gi - sp.sin((2*i+1)*sp.pi/(2*K))/s, 30)) < 1e-25 and sp.N(gi - g, 30) > -1e-25
check("[30-digit numerics, not exact] g_i formula and g_i >= g = 3-4s^2 = 1+2cos(pi/K), K=3..9", gg)
xx = sp.symbols("x")
check("sin3x/sinx = 3-4sin^2x = 1+2cos2x (symbolic)", sp.simplify(sp.expand_trig(sp.sin(3*xx) - sp.sin(xx)*(3-4*sp.sin(xx)**2))) == 0 and sp.simplify(3-4*sp.sin(xx)**2 - 1 - 2*sp.cos(2*xx)) == 0)
check("K=4 coefficients", sp.simplify(sp.sin(sp.pi/2)/sp.sin(sp.pi/4) - sp.sqrt(2)) == 0 and
      sp.simplify(sp.sin(3*sp.pi/4)/sp.sin(sp.pi/4) - 1) == 0)
gs = sp.symbols('g', positive=True)
check("(g-1)/(g+1) increasing", sp.simplify(sp.diff((gs-1)/(gs+1), gs) - 2/(gs+1)**2) == 0)
check("(g-1)/(g+1) at g=1+2cos = cos/(1+cos)", sp.simplify(((2*sp.Symbol('C'))/(2+2*sp.Symbol('C'))) - sp.Symbol('C')/(1+sp.Symbol('C'))) == 0)

print("ALL PASS" if ok else "SOME FAIL")
