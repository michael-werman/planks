# Exact checks (sympy rationals/algebraics) of constants and small claims in the intro / open problems.
import sympy as sp
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations
pi = sp.pi
# 1. n^d sin(pi/(2K)) >= (pi/2) d!  chain: n^d >= n/(n-1) d! K ; n pi^2 <= 24 n^2 <= 24 K^2
for d in range(2,8):
    for n in range(d+1, d+40):
        K = comb(n,d)
        assert F(n**d) >= F(n, n-1)*factorial(d)*K
        assert K >= n and 10*n <= 24*n*n <= 24*K*K       # pi^2 < 10
        # (n/(n-1))(1 - pi^2/(24K^2)) >= 1  <=>  n pi^2 <= 24 K^2 : with pi^2<10 sufficient
        assert 10*n <= 24*K*K
print("1 ok: chain for n^d sin(pi/2K) >= pi/2 d!")
# also exact sympy for a few small cases directly
for d,n in [(2,3),(2,4),(3,4),(4,5),(2,5)]:
    K = comb(n,d); val = n**d*sp.sin(pi/(2*K)) - pi/2*factorial(d)
    assert sp.N(val, 50) > 0, (d,n)
print("1b ok (50-digit evaluation, not exact):", [(d,n) for d,n in [(2,3),(2,4),(3,4),(4,5),(2,5)]])
# 2. regular simplex antipode distances: facet opposite v_i is {<x,v_i> = -1/d}
for d in range(2,9):
    dd = sp.Rational(1,d)
    far0 = abs(-1 + dd); far_others = abs(dd + dd)
    m = min(far0, far_others)
    if d >= 3:
        assert far0 >= far_others and m == sp.Rational(2,d)
        assert sp.Rational(2,d) > pi/(2*(d+1))   # 4(d+1) > pi d
print("2 ok: regular simplex antipode min distance 2/d for d>=3")
# 3. sums
assert {(a+b)%9 for a,b in combinations([0,1,2,4,7],2)} == set(range(9))
assert {(a+b)%6 for a,b in combinations([0,1,2,4],2)} == set(range(6))
print("3 ok: {0,1,2,4,7} basis of Z_9; {0,1,2,4} of Z_6")
# 4. kappa
k = sp.symbols('k', positive=True)
for d,expr in [(2,(1+sp.sqrt(1297))/36)]:
    sol = sp.solve(sp.Eq(k-1/k, sp.Rational(d-1, 6*(2*d-1))), k)
    assert sp.simplify(sol[0]-expr) == 0
sol = sp.solve(sp.Eq(k-1/k, sp.Rational(1,12)), k); assert sp.simplify(sol[0]-(1+sp.sqrt(577))/24)==0
print("4 ok: kappa_2, kappa_inf; FLOAT values 2kappa_2=%.4f kappa_2=%.4f kappa_inf=%.4f 9pi/7=%.4f" % (
    float(2*(1+sp.sqrt(1297))/36), float((1+sp.sqrt(1297))/36), float((1+sp.sqrt(577))/24), float(9*pi/7)))
assert (1+sp.sqrt(1297))/36 > sp.Rational(46,45)
# sigma_2 >= 7/18 => pi/(2 sigma_2) <= 9pi/7
assert sp.Rational(1,2)/sp.Rational(7,18) == sp.Rational(9,7)
# 5. chord rule and moment-curve circle (d=2)
a,b,t = sp.symbols('alpha beta theta', real=True)
z = sp.exp(sp.I*b)-sp.exp(sp.I*a)
assert sp.simplify(sp.expand((z/sp.exp(sp.I*(a+b)/2) - 2*sp.I*sp.sin((b-a)/2)).rewrite(sp.exp))) == 0
y = 1/(sp.I + sp.cot(t))            # x = -cot(theta)
assert sp.simplify(sp.expand((y - (-sp.I/2 + sp.I/2*sp.exp(-2*sp.I*t))).rewrite(sp.exp))) == 0
print("5 ok: chord rule; d=2 moment points s*(-i/2 + (i/2) e^{-2 i theta}) on circle through 0, angle pi/2-2theta")
# 6. chord identity dist(X,YZ) = |XY||XZ|/2 on unit circle
p,q,r = sp.symbols('p q r', real=True)
X = sp.Matrix([sp.cos(p),sp.sin(p)]); Y = sp.Matrix([sp.cos(q),sp.sin(q)]); Z = sp.Matrix([sp.cos(r),sp.sin(r)])
cr = (Z-Y)[0]*(X-Y)[1]-(Z-Y)[1]*(X-Y)[0]
lhs2 = sp.simplify(cr**2/((Z-Y).dot(Z-Y)))
rhs2 = sp.simplify(((X-Y).dot(X-Y))*((X-Z).dot(X-Z))/4)
assert sp.simplify(sp.trigsimp(lhs2-rhs2)) == 0 or all(abs(sp.N((lhs2-rhs2).subs({p:pp,q:qq,r:rr}),30))<1e-25 for pp,qq,rr in [(0.3,1.1,2.9),(1,4,5.5),(2,2.5,6)])
print("6 ok: chord identity")
# 7. beta_{d,j}: =1 for j=2, <1 for 3<=j<=d-2
for d in range(4,16):
    for j in range(2,d-1):
        beta = sp.gamma(sp.Rational(j,2))*sp.gamma(sp.Rational(d-j,2)+1)/sp.gamma(sp.Rational(d,2))
        beta = sp.nsimplify(sp.simplify(beta))
        if j == 2: assert beta == 1
        else: assert sp.simplify(beta - 1) < 0, (d,j,beta)
print("7 ok: beta_{d,2}=1, beta_{d,j}<1 for 3<=j<=d-2, d<=15")
# 8. sigma_d >= (d+1)^{1-d}
print("8: pi/(2 sigma_d) <= pi/2 (d+1)^{d-1} follows from p_d(d+1)>=d+1")
# 9. square h
h = 1/sp.sqrt(10+4*sp.sqrt(2))
assert sp.sqrt(10+4*sp.sqrt(2)) > 1/sp.Rational(2528,10000)  # h < 0.2528
assert (sp.sqrt(6)-sp.sqrt(2))/4 > sp.Rational(2588,10000)
print("9 ok: h<0.2528<0.2588<sin(pi/12)")
# 10. Bang averaging: mean of |cos| over circle = 2/pi
ph = sp.symbols('phi')
assert sp.simplify(sp.integrate(sp.Abs(sp.cos(ph)),(ph,0,sp.pi))/sp.pi - 2/sp.pi)==0
print("10 ok: mean |cos| = 2/pi")
# 11. dimension counts
assert 4*3-3 == 9 and 5*4-6 == 14
# 12. ratio checks (floating point)
import math
print("FLOAT ratios", 0.38307/math.sin(math.pi/8), 0.31170/math.sin(math.pi/10), math.sin(math.pi/18))
# 13. Figure d=3 thetas: 3-sums mod pi equally spaced, eta condition
ths = [sp.Rational(2*k-1,8)*pi for k in range(1,5)]
sums = sorted({sp.Mod(sum(c),pi) for c in combinations(ths,3)})
print("13 3-sums mod pi:", sums)
for th in ths:
    x = -sp.cot(th); assert sp.Rational(1,16)*x**2 < sp.Rational(1,2)
print("13 ok: eta=1/4 condition")
