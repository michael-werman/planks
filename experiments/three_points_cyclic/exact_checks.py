# EXACT checks (sympy symbolic identities; inequalities between algebraic numbers reduced by hand-verifiable
# squaring chains to comparisons of integers, asserted here).  Run: python3 -I -B exact_checks.py
import sympy as sp

pi, sqrt = sp.pi, sp.sqrt
t, x, z, w = sp.symbols('t x z w', real=True)
ok = []

def check(name, cond):
    assert cond, name
    ok.append(name)

# E1. chord product: |e(x)-e(z)|^2 |e(x)-e(w)|^2 = 4 (cos(x-(z+w)/2) - cos((w-z)/2))^2
lhs = (2 - 2 * sp.cos(x - z)) * (2 - 2 * sp.cos(x - w))
rhs = 4 * (sp.cos(x - (z + w) / 2) - sp.cos((w - z) / 2)) ** 2
check("E1 chord product identity", sp.simplify(sp.expand_trig(sp.expand(lhs - rhs)).rewrite(sp.exp)) == 0)

# E2. (R3) concavity identity: sin t (1-w^2) + w cos^2 t = (1 - w sin t)/2 for w = 1/2 - sin t
W = sp.Rational(1, 2) - sp.sin(t)
check("E2 R'' numerator identity", sp.simplify(sp.sin(t) * (1 - W**2) + W * sp.cos(t)**2 - (1 - W * sp.sin(t)) / 2) == 0)
# and R'' formula itself: R = acos(1/2 - sin t)
Rt = sp.acos(sp.Rational(1, 2) - sp.sin(t))
R2 = sp.diff(Rt, t, 2)
target = -(1 - W * sp.sin(t)) / (2 * (1 - W**2) ** sp.Rational(3, 2))
for tv in [sp.Rational(-1, 3), sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(6, 5)]:   # symbolic spot values
    check(f"E2' R'' formula at t={tv} [50-digit FLOAT spot check, not exact]", sp.nsimplify(sp.N(R2.subs(t, tv) - target.subs(t, tv), 50)) == 0)

# E3. exact values of R
def R(v): return sp.acos(sp.Rational(1, 2) - sp.sin(v))
check("E3 R(-pi/6)=0", sp.simplify(R(-pi / 6)) == 0)
check("E3 R(0)=pi/3", sp.simplify(R(0) - pi / 3) == 0)
check("E3 R(pi/6)=pi/2", sp.simplify(R(pi / 6) - pi / 2) == 0)
# R(-pi/10)=pi/5:  1/2 + sin(pi/10) = 1/2 + (sqrt5-1)/4 = (1+sqrt5)/4 = cos(pi/5)
check("E3 sin(pi/10)", sp.simplify(sp.sin(pi / 10) - (sqrt(5) - 1) / 4) == 0)
check("E3 cos(pi/5)", sp.simplify(sp.cos(pi / 5) - (1 + sqrt(5)) / 4) == 0)
check("E3 R(-pi/10)=pi/5", sp.simplify(sp.Rational(1, 2) + (sqrt(5) - 1) / 4 - (1 + sqrt(5)) / 4) == 0)
# R(pi/10) > 2pi/5  <=>  1/2 - (sqrt5-1)/4 = (3-sqrt5)/4 < cos(2pi/5) = (sqrt5-1)/4  <=>  4 < 2 sqrt5  <=> 16 < 20
check("E3 cos(2pi/5)", sp.simplify(sp.cos(2 * pi / 5) - (sqrt(5) - 1) / 4) == 0)
check("E3 R(pi/10)>2pi/5 (16<20)", 16 < 20)

# E4. averaging identity: S6+S1+S2 = 2R(a)+g(b)+g(c)-2pi when alpha1+alpha2+alpha3 = pi
a, b, c, a1, a2 = sp.symbols('a b c alpha1 alpha2', real=True)
Rf = sp.Function('R')
a3 = pi - a1 - a2
S6 = Rf(a) + Rf(-b) + a1 - pi
S1 = Rf(b) + Rf(-c) + a2 - pi
S2 = Rf(a) + Rf(c) + a3 - pi
check("E4 S6+S1+S2 identity", sp.simplify(S6 + S1 + S2 - (2 * Rf(a) + Rf(b) + Rf(-b) + Rf(c) + Rf(-c) - 2 * pi)) == 0)
# (R5) endpoint values 2R(s)+R(-s) at s=0 and s=pi/6 equal pi
check("E4 R5 at 0", sp.simplify(2 * R(0) + R(0) - pi) == 0)
check("E4 R5 at pi/6", sp.simplify(2 * R(pi / 6) + R(-pi / 6) - pi) == 0)

# E5. one-variable facts (L10), (M1), (M2) of proof.md Section 4: endpoint values (the functions are concave).
#   Rp := R(pi/10) satisfies Rp > 2pi/5 (E3); every right-hand value below is then > pi or = pi exactly.
Rp = sp.Symbol('Rp', real=True)   # stands for R(pi/10); only Rp > 2pi/5 is used
def gt_pi_given_Rp(expr):          # expr is affine in Rp with coefficient 1: expr > pi  <=  expr|_{Rp=2pi/5} >= pi
    return sp.simplify(sp.diff(expr, Rp) - 1) == 0 and sp.simplify(expr.subs(Rp, 2 * pi / 5) - pi) >= 0
check("E5 L10a at 0: 3R(0)+R(0) = 4pi/3", sp.simplify(4 * R(0) - 4 * pi / 3) == 0)
check("E5 L10a at pi/10: 3pi/5 + Rp > pi", gt_pi_given_Rp(3 * pi / 5 + Rp))
check("E5 L10b at 0: R(0)+2R(0)+0 = pi", sp.simplify(3 * R(0) - pi) == 0)
check("E5 L10b at pi/10: Rp + 2pi/5 + pi/5 > pi", gt_pi_given_Rp(Rp + 2 * pi / 5 + pi / 5))
check("E5 L10c at pi/10: Rp + pi/5 + 4pi/10 > pi", gt_pi_given_Rp(Rp + pi / 5 + 4 * pi / 10))
check("E5 L10c at pi/6: R(pi/6)+R(-pi/6)+4pi/6 = 7pi/6", sp.simplify(R(pi / 6) + R(-pi / 6) + 4 * pi / 6 - 7 * pi / 6) == 0)
check("E5 M2: Rp + pi/10 > pi/2", sp.simplify((Rp + pi / 10).subs(Rp, 2 * pi / 5) - pi / 2) >= 0)
# (M1) R(-t)+t nonincreasing on [0,pi/6]: concave, derivative at t=0 is 1 - R'(0), R'(0) = 1/sqrt(3/4) = 2/sqrt3 > 1 (4 > 3)
check("E5 M1: R'(0) = 2/sqrt(3)", sp.simplify(sp.diff(Rt, t).subs(t, 0) - 2 / sqrt(3)) == 0)
check("E5 M1: (2/sqrt3)^2 = 4/3 > 1", sp.Rational(4, 3) > 1)
# g(pi/6) = pi/2, g(0) = 2pi/3 (R4 endpoints)
check("E5 g(pi/6)=pi/2", sp.simplify(R(pi / 6) + R(-pi / 6) - pi / 2) == 0)

# E6. Claim Y at the extremal point beta=gamma=a=pi/10: both upper bounds on alpha_2 equal 3pi/5 exactly
#   U1 = pi - R(-pi/10) - R(-pi/10) = 3pi/5 ;  U2 = pi - 2a - beta - gamma = 3pi/5 ;
#   slack = g(pi/10) - 3pi/5 = R(pi/10) - 2pi/5 > 0 (E3).
check("E6 U1=U2=3pi/5", sp.simplify((pi - 2 * pi / 5) - (pi - 4 * pi / 10)) == 0)

print("EXACT checks passed:", len(ok))
for n in ok:
    print("  ", n)
