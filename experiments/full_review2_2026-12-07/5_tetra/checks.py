# Exact checks for packet 5_tetra (sympy rationals / exact algebraic numbers, Python Fractions).
import sympy as sp
from fractions import Fraction as F
import random

print("== 1. Run bookkeeping (exact ints)")
total, leaves = 27066615, 13533308
parts = dict(DOM=137686, ORD=2272016, INF=2923504, WIN=68782, WIT=8131320)
print("sum of test counts =", sum(parts.values()), "== leaves:", sum(parts.values()) == leaves)
splits = total - leaves
print("splits =", splits, "leaves-splits =", leaves - splits, "; total == 2*leaves-1:", total == 2*leaves-1)

print("== 2. Stereographic map St")
a, b = sp.symbols('a b', real=True)
St = sp.Matrix([2*a, 2*b, 1-a**2-b**2]) / (1+a**2+b**2)
print("|St|^2 - 1 =", sp.simplify(St.dot(St)-1))
J = St.jacobian([a, b])
G = sp.simplify(J.T*J)
print("J^T J =", G, " (expect 4/(1+a^2+b^2)^2 * I)")
print("check:", sp.simplify(G - 4/(1+a**2+b**2)**2*sp.eye(2)) == sp.zeros(2))
# third coordinate >=0 iff a^2+b^2<=1 ; inverse a=x/(1+z), b=y/(1+z)
print("inverse check:", sp.simplify(St[0]/(1+St[2]) - a), sp.simplify(St[1]/(1+St[2]) - b))
# third coordinate of St(a2,0)
print("<e3,St(a2,0)> =", sp.simplify(St.subs(b, 0)[2]))
# monotone decreasing on [0,1]
print("d/da (1-a^2)/(1+a^2) =", sp.simplify(sp.diff((1-a**2)/(1+a**2), a)))

print("== 3. Random exact test of r_i bound (squared, Fractions)")
def St_q(x, y):
    d = 1 + x*x + y*y
    return (2*x/d, 2*y/d, (1-x*x-y*y)/d)
random.seed(1)
bad = 0; N = 20000
for _ in range(N):
    lo_a = F(random.randint(-64, 63), 64); ha = F(random.randint(1, 16), 128)
    lo_b = F(random.randint(-64, 63), 64); hb = F(random.choice([0] + list(range(1, 17))), 128)
    a0, b0 = lo_a + ha, lo_b + hb
    def mn(lo, h):
        hi = lo + 2*h
        return F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi)
    den = 1 + mn(lo_a, ha) + mn(lo_b, hb)
    r2 = 4*(ha*ha + hb*hb)/(den*den)  # r^2
    # test corners and random points of the box
    pts = [(lo_a + 2*ha*i, lo_b + 2*hb*j) for i in (0, 1) for j in (0, 1)]
    pts += [(lo_a + 2*ha*F(random.randint(0, 100), 100), lo_b + 2*hb*F(random.randint(0, 100), 100)) for _ in range(3)]
    u0 = St_q(a0, b0)
    for (x, y) in pts:
        u = St_q(x, y)
        d2 = sum((p-q)**2 for p, q in zip(u, u0))
        if d2 > r2: bad += 1
print("violations of |St(w)-St(w0)|<=r over", N, "boxes:", bad)

print("== 4. Regular pencil: slack in (caps-G) with K=4 (exact algebraic)")
s = sp.sin(sp.pi/8)
q = [sp.Matrix([sp.cos(k*sp.pi/4), sp.sin(k*sp.pi/4)]) for k in range(8)]  # c_k = q_k, t_k = s
for k in range(8):
    for j, (g, gp) in ((k+1, (sp.sqrt(2), 1)), (k+2, (1, sp.sqrt(2)))):
        v = q[j % 8] - g*q[k] - gp*q[(k+3) % 8]
        nv = sp.sqrt(sp.nsimplify(sp.simplify(v.dot(v))))
        slack = sp.simplify(g*s + gp*s - nv - s - sp.sqrt(2)*s)
        assert sp.simplify(v.dot(v)) == 0 and slack == 0, (k, j, v, slack)
print("all 16 (k,j): residual vector 0 and slack exactly sqrt(2)*s")

print("== 5. Pencil in normalised coordinates")
r2 = sp.sqrt(2)
u = {1: sp.Matrix([0, 0, 1]), 2: sp.Matrix([1, 0, 0]),
     3: sp.Matrix([1, 0, 1])/r2, 4: sp.Matrix([-1, 0, 1])/r2}
for i in (3, 4):
    x_, y_, z_ = u[i]
    print("u%d stereographic (a,b) =" % i, sp.simplify(x_/(1+z_)), sp.simplify(y_/(1+z_)))
ips = {(i, j): sp.Abs(u[i].dot(u[j])) for i in u for j in u if i < j}
print("|<ui,uj>| =", ips, "; min attained at (1,2):", min(ips.values()) == ips[(1, 2)])
print("a2 =", sp.simplify(u[2][0]/(1+u[2][2])), "(boundary of D)")

print("== 6. WIN rearrangement (symbolic)")
g, gp, tk, tk3, tj, hk, hk3, hj, rk, rk3, rj, N0 = sp.symbols('g gp tk tk3 tj hk hk3 hj rk rk3 rj N0', real=True)
win_lhs = g*(tk-hk-rk) + gp*(tk3-hk3-rk3) - N0
win_rhs = tj + hj + rj
# worst case at p in Q: tk->tk-hk, tk3->tk3-hk3, N -> N0+rj+g rk+gp rk3, tj -> tj+hj
worst_lhs = g*(tk-hk) + gp*(tk3-hk3) - (N0 + rj + g*rk + gp*rk3)
worst_rhs = tj + hj
print("(worst_lhs-worst_rhs)-(win_lhs-win_rhs) =", sp.simplify((worst_lhs-worst_rhs)-(win_lhs-win_rhs)))

print("== 7. Constants")
K = 4
print("Lemma W(a) bound for K=4: s+mu <= 2sqrtK/(K+1) =", sp.Rational(4, 5), "-> mu <=", sp.N(sp.Rational(4,5)-s, 12), "(float display)")
print("Window bound s cos(pi/4)/(1+cos(pi/4)) =", sp.nsimplify(sp.simplify(s*sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4)))), "~", sp.N(s*sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4)), 12))
print("sin(pi/8) == sqrt(2-sqrt2)/2:", sp.simplify(s - sp.sqrt(2-sp.sqrt(2))/2) == 0)
