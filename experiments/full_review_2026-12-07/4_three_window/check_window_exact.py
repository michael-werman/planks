# EXACT checks for lem:W(b) and prop:window constants (Fractions / sympy rationals and radicals).
from fractions import Fraction as Fr
import sympy as sp
s_up = Fr(382684, 10**6)
# s = sin(pi/8) = sqrt(2-sqrt2)/2 < s_up  <=>  2 - sqrt2 < 4 s_up^2  <=> sqrt2 > 2 - 4 s_up^2 (=: a>0) <=> 2 > a^2
a = 2 - 4*s_up**2
print("s<0.382684:", a > 0 and 2 > a*a)
print("3/5 < 1 - s:", Fr(3,5) < 1 - s_up)   # s < s_up so 1-s > 1-s_up
# W(3/5) >= -pi/2 + 3 sqrt(1-(s+3/5)^2) + 5(3/5-s), decreasing in s; use s_up, pi < 3.1416
X = 1 - (s_up + Fr(3,5))**2
rest = Fr(7,100) + Fr(31416,20000) - 5*(Fr(3,5) - s_up)   # need 3 sqrt(X) > rest
print("X>0:", X > 0, " rest>0:", rest > 0, " W(3/5) > 0.07:", rest < 0 or 9*X > rest**2)
print("margin (float):", float(3*(float(X)**0.5) - rest))
s = sp.sin(sp.pi/8)
print("3/5-s in [0,1]:", sp.N(Fr(3,5)) - sp.N(s))
tau = (sp.sqrt(64+225*s**2)-17*s)/8
print("tau =", sp.N(tau, 12), " root check:", sp.simplify(sp.expand(16*tau**2+68*s*tau-16*(1-s**2))))
# quadratic derivation: 25(1-(s+t)^2) - 9(1-(s-t)^2) == -(16t^2+68st-16(1-s^2))
S, T = sp.symbols('S T')
print("quadratic:", sp.expand(25*(1-(S+T)**2) - 9*(1-(S-T)**2) + (16*T**2+68*S*T-16*(1-S**2))) == 0)
print("W(0)=0:", sp.simplify(sp.pi - 8*sp.asin(s)) == 0, sp.N(sp.pi - 8*sp.asin(s)))
print("W(3/5) float:", sp.N(sp.pi - 3*sp.asin(s+sp.Rational(3,5)) - 5*sp.asin(s-sp.Rational(3,5)), 15))

# prop:window: 12 pi < 41 (pi<3.1416), 41 <= 24 sqrt3 ; 3pi(K+1) <= 8K^{3/2} at K=3
print("12*3.1416<41:", 12*Fr(31416,10000) < 41, " 41^2<=1728:", 41**2 <= 24**2*3)
for K in range(3, 30):
    lhs = 3*sp.pi*(K+1); rhs = 8*sp.sqrt(K)**3
    assert sp.N(rhs - lhs) > 0
print("3pi(K+1) <= 8K^1.5 for K=3..29 (floats via sympy N): ok")
# bound values
for d in [2,3,4]:
    K = d+1; sK = sp.sin(sp.pi/(2*K)); cK = sp.cos(sp.pi/K)
    b = sK*cK/(1+cK)
    print(f"d={d}: bound =", sp.nsimplify(sp.simplify(b)), sp.N(b, 10))
print("d=3 claim (sqrt2-1)sin(pi/8):", sp.simplify(sp.sin(sp.pi/8)*sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4)) - (sp.sqrt(2)-1)*sp.sin(sp.pi/8)))
print("d=4 claim (5-sqrt5)/20:", sp.simplify(sp.sin(sp.pi/10)*sp.cos(sp.pi/5)/(1+sp.cos(sp.pi/5)) - (5-sp.sqrt(5))/20),
      sp.simplify(sp.sin(sp.pi/10)/sp.sqrt(5) - (5-sp.sqrt(5))/20))
# g = 3-4s^2 = 1+2cos(pi/K); gamma identities
x = sp.symbols('x')
print("sin3x/sinx = 3-4sin^2x = 1+2cos2x:", sp.simplify(sp.expand_trig(sp.sin(3*x))/sp.sin(x) - (3-4*sp.sin(x)**2)) == 0,
      sp.simplify(3-4*sp.sin(x)**2 - 1 - 2*sp.cos(2*x)) == 0)
a_, b_, c_ = sp.symbols('a b c')
v = lambda th: sp.Matrix([sp.cos(th), sp.sin(th)])
print("sin(b-a)v(c) = sin(b-c)v(a)+sin(c-a)v(b):",
      sp.simplify(sp.expand_trig(sp.sin(b_-a_)*v(c_) - sp.sin(b_-c_)*v(a_) - sp.sin(c_-a_)*v(b_))) == sp.zeros(2,1))
for K in range(3, 9):
    for i in range(1, K-1):
        gi = sp.sin((i+1)*sp.pi/K)/sp.sin(sp.pi/K) + sp.sin(i*sp.pi/K)/sp.sin(sp.pi/K)
        gi2 = sp.sin((2*i+1)*sp.pi/(2*K))/sp.sin(sp.pi/(2*K))
        g = 1+2*sp.cos(sp.pi/K)
        assert abs(sp.N(gi-gi2, 30)) < 1e-25 and sp.N(gi - g, 30) > -1e-25
print("g_i formula and g_i >= g for K=3..8 (30-digit numerics): ok")
print("K=4 gammas:", [ (sp.nsimplify(sp.sin((i+1)*sp.pi/4)/sp.sin(sp.pi/4)), sp.nsimplify(sp.sin(i*sp.pi/4)/sp.sin(sp.pi/4))) for i in (1,2)])
