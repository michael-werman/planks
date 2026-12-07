# Exact checks for packet 6_flats. Run: python3 -I -B check_exact.py
from fractions import Fraction as Fr
from itertools import product, combinations
import sympy as sp

# 1. Lemma chart-sumset: sumset equality and grid covering (exact)
def chart_sumset(j, m, M):
    nu = Fr(M**(j+1)-1, 2)
    G = list(product(range(M), repeat=m-1))
    B0 = {tuple(Fr(g[h]) - nu for h in range(m-1)) + (nu,) for g in G}
    Bl = [{tuple(Fr(M**l*g[h]) for h in range(m-1)) + (Fr(0),) for g in G} for l in range(1, j+1)]
    S = B0
    for B in Bl:
        S = {tuple(a+b for a, b in zip(x, y)) for x in S for y in B}
    X = [Fr(k) - nu for k in range(M**(j+1))]
    target = {tuple(xi) + (nu,) for xi in product(X, repeat=m-1)}
    assert S == target, (j, m, M)
    # 1-d grid X/nu: endpoints -1,1, step 1/nu => every p in [-1,1] within 1/(2nu)
    pts = sorted(x/nu for x in X)
    assert pts[0] == -1 and pts[-1] == 1
    assert all(pts[i+1]-pts[i] == 1/nu for i in range(len(pts)-1))
    # number of distinct sums = M^{(j+1)(m-1)}
    assert len(S) == M**((j+1)*(m-1))
for (j, m, M) in [(1,2,2),(1,3,2),(2,3,2),(1,3,3),(2,2,3),(3,2,2),(1,4,2),(2,4,2)]:
    chart_sumset(j, m, M)
print("1 chart-sumset OK")

# 2. c_l = 1/prod(l-l'), sum c_l l^k = 0 for k<j, c_l != 0, and nonzero for k=j (so c spans the dependencies);
#    t_l = (l,...,l^{j-1}) affinely span R^{j-1}
for j in range(1, 9):
    c = []
    for l in range(j+1):
        p = 1
        for lp in range(j+1):
            if lp != l: p *= (l-lp)
        c.append(Fr(1, p))
    assert all(x != 0 for x in c)
    for k in range(j):
        assert sum(c[l]*Fr(l)**k for l in range(j+1)) == 0
    assert sum(c[l]*Fr(l)**j for l in range(j+1)) == 1
    if j >= 2:
        Mx = sp.Matrix([[sp.Integer(l)**k - 0**k for k in range(1, j)] for l in range(1, j+1)])
        assert Mx.rank() == j-1
print("2 divided differences / Vandermonde OK")

# 3. Theorem (b) constant: with n = n_M exactly, n^{(j+1)/(m-1)} theta_M = U * M^{j+1}/(M^{j+1}-1) -> U;
#    and with M = floor((n/(m(j+1)))^{1/(m-1)}), limit is U (sympy symbolic)
Msym, d, j = sp.symbols('M d j', positive=True)
for (dd, jj) in [(3,1),(4,1),(4,2),(5,2),(5,3),(6,4),(2,1),(3,2)]:
    m = dd-jj+1
    nM = m*(jj+1)*Msym**(m-1)
    th = sp.sqrt(m-1)/(Msym**(jj+1)-1)
    U = sp.sqrt(dd-jj)*sp.Integer((dd-jj+1)*(jj+1))**sp.Rational(jj+1, dd-jj)
    expr = sp.simplify(nM**sp.Rational(jj+1, dd-jj)*th)
    assert sp.simplify(sp.limit(expr, Msym, sp.oo) - U) == 0
    # floor version: n -> oo, M = floor(y), y = (n/(m(j+1)))^{1/(m-1)}; n = m(j+1) y^{m-1};
    # n^{(j+1)/(m-1)} theta = sqrt(m-1) (m(j+1))^{(j+1)/(m-1)} y^{j+1}/(floor(y)^{j+1}-1); check at y = K + 1/2 exact, large K
    for K in [10**3, 10**6]:
        y = sp.Rational(2*K+1, 2)
        val = sp.sqrt(m-1)*sp.Integer(m*(jj+1))**sp.Rational(jj+1, m-1)*y**(jj+1)/(sp.Integer(K)**(jj+1)-1)
        r = sp.nsimplify(val/U)
        assert abs(r - 1) < sp.Rational(2*(jj+2), K)
    if jj == dd-1:
        assert sp.simplify(U - sp.Integer(2*dd)**dd) == 0
print("3 U_{d,j} limit, U_{d,d-1}=(2d)^d OK")

# 4. omega_d/(omega_j omega_{d-j}) = (j/d) beta_{d,j} (Gamma form), exact
def omega(k): return sp.pi**sp.Rational(k, 2)/sp.gamma(sp.Rational(k, 2)+1)
def gam(dd, jj): return sp.gamma(sp.Rational(jj, 2))*sp.gamma(sp.Rational(dd-jj, 2)+1)/sp.gamma(sp.Rational(dd, 2))
for dd in range(2, 25):
    for jj in range(1, dd):
        lhs = omega(dd)/(omega(jj)*omega(dd-jj))
        assert sp.simplify(lhs - sp.Rational(jj, dd)*gam(dd, jj)) == 0
print("4 omega ratio = (j/d) * Gamma-expression OK (2<=d<=24, all j)")

# 5. Gamma expression: j=1 >1 for all d>=2; j=d-1: =pi/2 (d=2), =1 (d=3), <1 (d>=4);
#    2<=j<=d-2: beta<=1 (needed, as one central j-flat with rho=1 covers the ball)
for dd in range(2, 40):
    assert sp.gamma(sp.Rational(1,2))*sp.gamma(sp.Rational(dd+1,2))/sp.gamma(sp.Rational(dd,2)) > 1
    g = gam(dd, dd-1)
    if dd == 3: assert sp.simplify(g-1) == 0
    if dd >= 4: assert g < 1
    for jj in range(2, dd-1):
        b = gam(dd, jj)
        assert b <= 1 + sp.Rational(0), (dd, jj, b)
        if jj == 2: assert sp.simplify(b-1) == 0
print("5 Gamma-expression claims OK; beta_{d,2}=1, beta_{d,j}<=1")

# 6. eq:flats-bounds consistency: ((j+1)! beta)^{1/(d-j)} <= U_{d,j} for 1<=j<=d-2
def beta(dd, jj):
    return sp.Integer(1) if jj in (1, dd-1) else gam(dd, jj)
for dd in range(3, 30):
    for jj in range(1, dd-1):
        lo = (sp.factorial(jj+1)*beta(dd, jj))**sp.Rational(1, dd-jj)
        U = sp.sqrt(dd-jj)*sp.Integer((dd-jj+1)*(jj+1))**sp.Rational(jj+1, dd-jj)
        assert lo**(2*(dd-jj)) < U**(2*(dd-jj))  # compare even powers (both positive)
print("6 lower <= upper in eq:flats-bounds OK")

# 7. 'much stronger': (pi/2)(d+1)^{d-1} < (2d)^d, using pi < 22/7
for dd in range(2, 200):
    assert Fr(11, 7)*(dd+1)**(dd-1) < (2*dd)**dd
print("7 (pi/2)(d+1)^{d-1} < (2d)^d OK")

# 8. proof of (c): theta_k = pi(b_k+1/2)/N; d-sums mod pi equally spaced with gap pi/N.
#    Units of pi/(2N): theta_k = 2b_k+1; sum = 2*sum b + d; mod pi = mod 2N.
def covering_sets(n, dd, N):
    for b in combinations(range(N), n):
        if {sum(F) % N for F in combinations(b, dd)} == set(range(N)):
            yield b
for (n, dd) in [(3,2),(4,2),(5,2),(4,3),(5,3),(6,2)]:
    best = None
    for N in range(n, sp.binomial(n, dd)+1):
        for b in covering_sets(n, dd, N):
            best = (N, b); break
    N, b = best
    th = [2*x+1 for x in b]
    assert all(0 < t < 2*N for t in th) and len(set(th)) == n
    dirs = sorted({sum(F) % (2*N) for F in combinations(th, dd)})
    gaps = [dirs[i+1]-dirs[i] for i in range(len(dirs)-1)] + [dirs[0]+2*N-dirs[-1]]
    assert len(dirs) == N and max(gaps) == 2  # gap 2 units = pi/N
    # negation (direction of w_F is -sum) keeps the gap
    nd = sorted({(-x) % (2*N) for x in dirs}); assert len(nd) == N
    print("  n=%d d=%d: largest N found=%d b=%s gap=pi/N" % (n, dd, N, b))
print("8 gap pi/N OK")

# 9. Ellipsoid remark, exact with rational A,c,u (u not unit: compare squared distances with |u|^2)
import random
random.seed(1)
for trial in range(200):
    dd = random.choice([2,3,4])
    A = sp.Matrix(dd, dd, lambda a, b: sp.Rational(random.randint(-5,5), random.randint(1,4)))
    if A.det() == 0: continue
    c = sp.Matrix([sp.Rational(random.randint(-5,5), 3) for _ in range(dd)])
    u = sp.Matrix([sp.Rational(random.randint(-5,5), 2) for _ in range(dd)])
    if u.norm() == 0: continue
    h = sp.Rational(random.randint(-5,5), 7)
    y = sp.Matrix([sp.Rational(random.randint(-5,5), 5) for _ in range(dd)])
    up = A.T*u
    # dist(Phi(y),H)^2 * |u|^2 = (<u,c+Ay>-h)^2 ; dist(y,Phi^{-1}H)^2 |u'|^2 = (<u',y>-(h-<u,c>))^2
    lhs = ((u.T*(c+A*y))[0]-h)**2
    rhs = ((up.T*y)[0]-(h-(u.T*c)[0]))**2
    assert sp.simplify(lhs - rhs) == 0
    # width: support function of A*ball in direction u is |A^T u|
print("9 ellipsoid distance identity OK")
