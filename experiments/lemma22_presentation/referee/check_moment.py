"""Checks for Lemma (Moment-curve clusters).
Exact parts use sympy Rationals / symbolic algebra; floating parts are labelled.
"""
import itertools, random, math
import sympy as sp
from fractions import Fraction as Fr

I = sp.I
random.seed(1)

def cw(xs):  # divided-difference weights c_k = 1/prod_{l!=k}(x_k-x_l)
    out = []
    for k, xk in enumerate(xs):
        p = sp.Integer(1)
        for l, xl in enumerate(xs):
            if l != k:
                p *= (xk - xl)
        out.append(1 / p)
    return out

# 1. Moment identities and eq:pf first equality at z=i, exact, d=2..7
for d in range(2, 8):
    for trial in range(20):
        xs = []
        while len(xs) < d:
            x = sp.Rational(random.randint(-30, 30), random.randint(1, 9))
            if x not in xs:
                xs.append(x)
        c = cw(xs)
        for e in range(d - 1):
            assert sum(ck * xk**e for ck, xk in zip(c, xs)) == 0
        assert sum(ck * xk**(d - 1) for ck, xk in zip(c, xs)) == 1
        lhs = sp.nsimplify(sp.expand(sum(ck / (I - xk) for ck, xk in zip(c, xs))))
        rhs = 1 / sp.prod([I - xk for xk in xs])
        assert sp.simplify(lhs - rhs) == 0
print("1. moment identities + first equality of eq:pf at z=i: exact OK (d=2..7)")

# 2. second equality, symbolic
th = sp.symbols('theta', positive=True)
expr = (I + sp.cos(th)/sp.sin(th)) - (sp.cos(th) + I*sp.sin(th))/sp.sin(th)
assert sp.expand(sp.together(expr)) == 0  # e^{it}=cos t + i sin t
mod2 = sp.together(1 + (sp.cos(th)/sp.sin(th))**2)
assert sp.simplify(mod2 - 1/sp.sin(th)**2) == 0  # |i-x|^2 = 1/sin^2
print("2. i + cot(t) = e^{it}/sin(t): symbolic OK")

# 3. floating point: arg(1/prod(i-x_k)) == -sum theta_k mod 2pi
for trial in range(1000):
    d = random.randint(2, 7)
    ths = [random.uniform(0.01, math.pi - 0.01) for _ in range(d)]
    w = 1
    for t in ths:
        w /= complex(-(-1/math.tan(t)), 1) if False else (1j + 1/math.tan(t))
    ang = math.atan2(w.imag, w.real)
    diff = (ang + sum(ths)) % (2*math.pi)
    assert min(diff, 2*math.pi - diff) < 1e-9
    assert abs(abs(w) - math.prod(math.sin(t) for t in ths)) < 1e-9
print("3. [floating point] arg and modulus of w_F: OK")

# 4. exact: normal of hyperplane through y_k(s), k in F, lowest order in s
s = sp.symbols('s')
for d in (2, 3, 4, 5):
    for trial in range(5):
        xs = []
        while len(xs) < d:
            x = sp.Rational(random.randint(-12, 12), random.randint(1, 5))
            if x not in xs:
                xs.append(x)
        eta = sp.Rational(1, 1000)
        pts = []
        for x in xs:
            a = sp.expand(1 / (I - x))
            pts.append([eta * x**e for e in range(1, d - 1)] + [s * sp.re(a), s * sp.im(a)])
        M = sp.Matrix([[p[i] - pts[0][i] for i in range(d)] for p in pts[1:]])  # (d-1) x d
        normal = [sp.expand((-1)**i * M[:, [j for j in range(d) if j != i]].det()) for i in range(d)]
        # lowest power of s present
        low = min(sp.Poly(nc, s).monoms()[-1][0] for nc in normal if nc != 0)
        lead = [sp.Poly(nc, s).coeff_monomial(s**low) if nc != 0 else 0 for nc in normal]
        w = sp.expand(1 / sp.prod([I - x for x in xs]))
        nw = (-sp.im(w), sp.re(w))  # normal of R w in R^2
        assert all(sp.simplify(l) == 0 for l in lead[:d - 2])
        # lead[-2:] parallel to nw
        assert sp.simplify(lead[-2] * nw[1] - lead[-1] * nw[0]) == 0 and (lead[-2], lead[-1]) != (0, 0)
        # affine independence for s>0: some component nonzero as polynomial
        assert any(nc != 0 for nc in normal)
print("4. limiting normal of hyperplane through y_k(s) is (0, normal of w_F): exact OK (d=2..5)")
