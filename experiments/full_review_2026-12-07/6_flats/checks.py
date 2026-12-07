# Exact checks for packet 6_flats (sec:flats, app:flats). Run: python3 -I -B checks.py
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp

random.seed(1)
ok = True
def check(c, msg):
    global ok
    if not c:
        ok = False
        print("FAIL:", msg)

# 1. Lemma chart-sumset: B_0+...+B_j = {(xi,nu): xi in X^{m-1}}, as a bijection
for j in (1, 2, 3):
    for m in (2, 3):
        for M in (2, 3):
            G = list(itertools.product(range(M), repeat=m-1))
            nu = Fr(M**(j+1) - 1, 2)
            B = [[tuple([Fr(g[h]) - nu for h in range(m-1)] + [nu]) for g in G]]
            for l in range(1, j+1):
                B.append([tuple([Fr(M**l*g[h]) for h in range(m-1)] + [Fr(0)]) for g in G])
            sums = [tuple(sum(c) for c in zip(*bs)) for bs in itertools.product(*B)]
            X = [Fr(k) - nu for k in range(M**(j+1))]
            target = set(tuple(list(xi) + [nu]) for xi in itertools.product(X, repeat=m-1))
            check(len(sums) == len(set(sums)) and set(sums) == target, f"sumset j={j} m={m} M={M}")
            # grid X/nu: -1..1 step 1/nu
            check(X[0]/nu == -1 and X[-1]/nu == 1, "grid endpoints")
print("1 chart-sumset ok")

# 2. divided differences: sum c_l l^k = 0 for k<j, = 1 for k=j
for j in range(1, 8):
    c = [Fr(1) / sp.prod([l - lp for lp in range(j+1) if lp != l]) for l in range(j+1)]
    c = [Fr(int(sp.Rational(x).p), int(sp.Rational(x).q)) if not isinstance(x, Fr) else x for x in c]
    for k in range(j+1):
        s = sum(c[l] * l**k for l in range(j+1))
        check(s == (1 if k == j else 0), f"divided difference j={j} k={k}")
print("2 divided differences ok")

# 3. U_{d,j}: (n^{(j+1)/(d-j)} theta_M)^{d-j} / U^{d-j} = n^{j+1} / ((M^{j+1}-1)^{d-j} (m(j+1))^{j+1}) -> 1
def iroot(a, k):  # floor(a^(1/k)) for int a
    lo, hi = 0, 1
    while hi**k <= a: hi *= 2
    while hi - lo > 1:
        mid = (lo+hi)//2
        if mid**k <= a: lo = mid
        else: hi = mid
    return lo
for d in range(2, 7):
    for j in range(1, d):
        m = d - j + 1
        for n in (10**12, 10**30, 10**60):
            M = iroot(n // (m*(j+1)), m-1)  # floor((n/(m(j+1)))^(1/(m-1))) (exact since floor(n/a) then root)
            nM = m*(j+1)*M**(m-1)
            check(M >= 2 and nM <= n, "n_M <= n")
            r = Fr(n**(j+1), (M**(j+1)-1)**(d-j) * (m*(j+1))**(j+1))
            if n == 10**60:
                check(abs(r - 1) < Fr(1, 10**5), f"U limit d={d} j={j} r~{float(r)}")
        # U_{d,d-1} = (2d)^d
        if j == d-1:
            check(1 * (2*d)**d == ((d-j+1)*(j+1))**((j+1)//(d-j)), "U_{d,d-1}")
print("3 U_{d,j} limit ok (ratio within 1e-5 at n=1e60)")

# 4. Gamma identities (sympy exact)
g = sp.gamma
def omega(k): return sp.pi**sp.Rational(k, 2) / g(sp.Rational(k, 2) + 1)
def beta_gamma(d, j): return g(sp.Rational(j, 2)) * g(sp.Rational(d-j, 2) + 1) / g(sp.Rational(d, 2))
for d in range(3, 16):
    for j in range(1, d):
        lhs = sp.simplify(omega(d) / (omega(j)*omega(d-j)))
        check(sp.simplify(lhs - sp.Rational(j, d)*beta_gamma(d, j)) == 0, f"omega identity d={d} j={j}")
        b = sp.nsimplify(sp.simplify(beta_gamma(d, j)))
        if j == 1:
            check(sp.simplify(b - 1) > 0, f"beta_gamma(d,1) > 1, d={d}")
        elif j == d-1:
            if d >= 4: check(sp.simplify(b - 1) < 0, f"beta_gamma(d,d-1)<1 d={d}")
            else: check(sp.simplify(b - 1) == 0, "d=3,j=2 equals 1")
        else:
            check(sp.simplify(b - 1) <= 0, f"beta <= 1 for 2<=j<=d-2 (d={d},j={j})")
            if j == 2: check(sp.simplify(b - 1) == 0, "j=2 beta=1")
print("4 Gamma identities ok")

# 5. pi/2 (d+1)^{d-1} < (2d)^d using pi < 22/7
for d in range(2, 30):
    check(Fr(22, 7) / 2 * (d+1)**(d-1) < (2*d)**d, "c vs b")
print("5 comparison ok")

# 6. Prop flats-constr, small cases: transversals affinely independent, w_T = S^i(xi,nu),
#    and sin^2 phi_* <= theta_M^2 at random rational directions y (exact).
def shift(v, i):  # cyclic shift S^i: (S v)_h = v_{h-1}
    m = len(v); return tuple(v[(h - i) % m] for h in range(m))
def rank(rows):
    A = [list(r) for r in rows]; r = 0; ncol = len(A[0]) if A else 0
    for col in range(ncol):
        piv = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col] / A[r][col]
                A[i] = [a - f*b for a, b in zip(A[i], A[r])]
        r += 1
    return r
for (d, j, M) in [(3, 1, 2), (4, 2, 2), (4, 1, 2), (5, 2, 2), (3, 2, 3), (4, 3, 2)]:
    m = d - j + 1
    eta = Fr(1, 10 * max(1, j)**(j))
    t = [tuple(eta * l**k for k in range(1, j)) for l in range(j+1)]
    c = [Fr(1, 1)]
    c = []
    for l in range(j+1):
        p = 1
        for lp in range(j+1):
            if lp != l: p *= (l - lp)
        c.append(Fr(1, p))
    G = list(itertools.product(range(M), repeat=m-1))
    nu = Fr(M**(j+1) - 1, 2)
    B = [[tuple([Fr(gg[h]) - nu for h in range(m-1)] + [nu]) for gg in G]]
    for l in range(1, j+1):
        B.append([tuple([Fr(M**l*gg[h]) for h in range(m-1)] + [Fr(0)]) for gg in G])
    s = Fr(1, 1000)
    pts = set(); W = []
    for i in range(m):
        for bs in itertools.product(*B):
            ys = [t[l] + tuple(s * x / c[l] for x in shift(bs[l], i)) for l in range(j+1)]
            for y in ys: pts.add(y)
            diffs = [tuple(a - b for a, b in zip(ys[l], ys[0])) for l in range(1, j+1)]
            check(rank(diffs) == j, f"transversal independent d={d} j={j}")
            w = tuple(sum(c[l] * shift(bs[l], i)[h] / c[l] for l in range(j+1)) for h in range(m))
            # w = sum_l c_l a_l with a_l = S^i b_l / c_l
            check(w == shift(tuple(sum(z) for z in zip(*bs)), i), "w_T = S^i sum b_l")
            W.append(w)
        for y in []: pass
    for y in pts:
        check(sum(x*x for x in y) <= 1, "points in ball")
    nM = m*(j+1)*M**(m-1)
    check(len(pts) <= nM, "count")
    theta2 = Fr(m-1, (M**(j+1)-1)**2)
    for _ in range(300):
        y = tuple(Fr(random.randint(-50, 50), random.randint(1, 50)) for _ in range(m))
        if all(x == 0 for x in y): continue
        yy = sum(x*x for x in y)
        best = min(1 - Fr(sum(a*b for a, b in zip(y, w))**2) / (yy * sum(b*b for b in w)) for w in W)
        check(best <= theta2, f"sin^2 bound d={d} j={j} M={M}")
    print(f"6 prop check d={d} j={j} M={M}: |P|={len(pts)} <= n_M={nM}, transversals={len(W)}")

# 7. Ellipsoid remark: dist(Phi(y),H) = |A^T u| dist(y, Phi^{-1}H); width of C in direction u = 2|A^T u|;
#    Euclidean half-width delta pulls back to delta*|A^{-T} e| (squared, exact)
for _ in range(50):
    d = 3
    A = sp.Matrix(d, d, lambda a, b: sp.Rational(random.randint(-5, 5), random.randint(1, 4)))
    if A.det() == 0: continue
    cvec = sp.Matrix([sp.Rational(random.randint(-3, 3), 2) for _ in range(d)])
    v = sp.Matrix([random.randint(-4, 4) for _ in range(d)])
    if v.norm() == 0: continue
    u = v / v.norm(); h = sp.Rational(random.randint(-3, 3), 5)
    y = sp.Matrix([sp.Rational(random.randint(-9, 9), 7) for _ in range(d)])
    up = A.T * u
    lhs = (u.dot(cvec + A*y) - h)**2
    rhs = up.dot(up) * ((up.dot(y) - (h - u.dot(cvec)))**2 / up.dot(up))
    check(sp.simplify(lhs - rhs) == 0, "ellipsoid distance scaling")
    e = sp.Matrix([random.randint(-4, 4) for _ in range(d)])
    if e.norm() == 0: continue
    e = e / e.norm()
    uu = A.inv().T * e; uu = uu / uu.norm()
    check(sp.simplify((A.T*uu).norm() * (A.inv().T*e).norm() - 1) == 0, "half-width proportional to |A^{-T}e|")
print("7 ellipsoid ok")
print("ALL OK" if ok else "SOME FAILURES")
