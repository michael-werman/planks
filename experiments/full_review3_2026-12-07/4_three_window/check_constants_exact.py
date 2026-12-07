# EXACT checks (Fractions / sympy rationals and algebraic numbers).
from fractions import Fraction as F
import sympy as sp
# Lemma W(b): s=sin(pi/8)=sqrt(2-sqrt2)/2 < 0.382684 : s^2=(2-sqrt2)/4 < a^2 <=> sqrt2 > 2-4a^2 (rhs>0) <=> 2 > (2-4a^2)^2
a=F(382684,10**6); print("s<0.382684:", 2-4*a*a>0 and (2-4*a*a)**2<2)
print("s>0.38268 (sanity):", (2-4*F(38268,10**5)**2)**2>2)
s=sp.sin(sp.pi/8); print("sin(pi/8) symbolic check:", sp.simplify(s**2-(2-sp.sqrt(2))/4)==0)
# W(3/5) lower bound: -pi/2+3*sqrt(1-(s+3/5)^2)+5*(3/5-s), decreasing in s, use s<=a, pi<3.1416
# need rational lower bound L for sqrt(1-(a+3/5)^2): L^2<=1-(a+3/5)^2
X=1-(a+F(3,5))**2; L=F(185288,10**6); print("L^2<=X:",L*L<=X)
lb=-F(31416,20000)+3*L+5*(F(3,5)-a); print("lower bound W(3/5) >=",float(lb),"> 0.07:",lb>F(7,100))
# pi<3.1416 (sympy exact comparison)
print("pi<3.1416:", bool(sp.pi<sp.Rational(31416,10000)))
# root tau of 16t^2+68st-16(1-s^2)
t=sp.symbols('t'); r=sp.solve(16*t**2+68*s*t-16*(1-s**2),t); print("roots:",[sp.N(x,8) for x in r]," claimed",sp.N((sp.sqrt(64+225*s**2)-17*s)/8,8))
print("3/5<1-s:", bool(sp.Rational(3,5)<1-s))
# 3pi(K+1)<=8K^{3/2} at K=3: 12pi<41 and 41^2<=64*27
print("12pi<41:",bool(12*sp.pi<41),"41<=8*3^1.5:",41**2<=64*27)
# constants M+alpha bound
for K in (3,4,5):
    sK=sp.sin(sp.pi/(2*K)); c=sp.cos(sp.pi/K); b=sp.nsimplify(sp.simplify(sK*c/(1+c)))
    print("K=",K,"bound",sp.simplify(b),sp.N(b,10))
s4=sp.sin(sp.pi/8);print("d=3 (sqrt2-1)s:",sp.simplify(s4*sp.cos(sp.pi/4)/(1+sp.cos(sp.pi/4))-(sp.sqrt(2)-1)*s4)==0)
s5=sp.sin(sp.pi/10);v=s5*sp.cos(sp.pi/5)/(1+sp.cos(sp.pi/5));print("d=4:",sp.simplify(v-s5/sp.sqrt(5))==0,sp.simplify(sp.sqrt(5)-1)/(4*sp.sqrt(5)) ,sp.simplify((sp.sqrt(5)-1)/(4*sp.sqrt(5))-(5-sp.sqrt(5))/20)==0)
# g identities: sin(3x)/sin(x)=3-4 sin^2 x = 1+2cos(2x); gamma, gamma' for K=4; g_i formula
x=sp.symbols('x')
print("g identity:",sp.simplify(sp.expand_trig(sp.sin(3*x))/sp.sin(x)-(3-4*sp.sin(x)**2))==0, sp.simplify(3-4*sp.sin(x)**2-(1+2*sp.cos(2*x)))==0)
for K in range(3,9):
    ok=True
    for i in range(1,K-1):
        gi=(sp.sin((i+1)*sp.pi/K)+sp.sin(i*sp.pi/K))/sp.sin(sp.pi/K)
        ok&= abs(sp.N(gi-sp.sin((2*i+1)*sp.pi/(2*K))/sp.sin(sp.pi/(2*K)),30))<1e-25
        ok&= sp.N(gi-(1+2*sp.cos(sp.pi/K)),30)>-1e-25
    print("K",K,"g_i formula & g_i>=g (30-digit numeric):",ok)
print("K=4 gammas:",[sp.nsimplify(sp.sin((i+1)*sp.pi/4)/sp.sin(sp.pi/4)) for i in (1,2)],[sp.nsimplify(sp.sin(i*sp.pi/4)/sp.sin(sp.pi/4)) for i in (1,2)])
