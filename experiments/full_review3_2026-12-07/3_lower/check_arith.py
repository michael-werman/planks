# Exact checks of the arithmetic in sec:lower (Fractions / sympy exact).
from fractions import Fraction as Fr
import sympy as sp

# Prop alld
r = Fr(46, 135)
val = 1 - r**2 - 2*r**3
print("1-r^2-2r^3 =", val, val == Fr(1980043, 2460375))
print("46/45-45/46 =", Fr(46,45)-Fr(45,46), Fr(46,45)-Fr(45,46) == Fr(91,2070))
print("val/18 =", val/18, val/18 == Fr(1980043, 44286750))
print("contradiction (91/2070 < val/18):", Fr(91,2070) < val/18, 91*44286750, 1980043*2070)
print("46/(45*3) =", Fr(46,45)/3)
# 1/44 claim: with r=45/(44*3), is there NO contradiction?
r44 = Fr(45,44)/3
lhs44 = Fr(45,44)-Fr(44,45); rhs44 = (1-r44**2-2*r44**3)/18
print("1/44: lhs", lhs44, float(lhs44), "rhs", rhs44, float(rhs44), "fails (lhs>rhs):", lhs44 > rhs44)
# best constant c with K>=3, theta<1: find sup c s.t. (1+c)-1/(1+c) <= (1-r^2-2r^3)/18, r=(1+c)/3
c = sp.symbols('c', positive=True)
x = 1+c; rr = x/3
sol = sp.nsolve(x-1/x-(1-rr**2-2*rr**3)/18, c, 0.022)
print("float: threshold constant c* =", sol, " 1/c* =", 1/sol)
# 23/135
print("23/135 =", Fr(46,45)/6, float(Fr(23,135)))

# Corollary bang-large-n
for d in [2,3,4,10,100]:
    g = Fr(d-1, 6*(2*d-1))
    print("d",d,"g",g, "1/g == 6(2+1/(d-1)):", 1/g == 6*(2+Fr(1,d-1)))
g2 = sp.Rational(1,18); k2 = (g2+sp.sqrt(g2**2+4))/2
print("kappa2 == (1+sqrt1297)/36:", sp.simplify(k2-(1+sp.sqrt(1297))/36)==0, sp.N(k2,12))
gi = sp.Rational(1,12); ki = (gi+sp.sqrt(gi**2+4))/2
print("kappa_inf == (1+sqrt577)/24:", sp.simplify(ki-(1+sp.sqrt(577))/24)==0, sp.N(ki,12))
print("1297 > 36^2:", 1297 > 36**2, " 577 > 24^2:", 577 > 24**2)
for K in [3,4,5,6]:
    print("K",K,"1-4/K^2-16/K^3 =", 1-Fr(4,K**2)-Fr(16,K**3))
print("kappa2 > 46/45:", sp.N(k2) > sp.N(sp.Rational(46,45)))

# Remark square
s2 = sp.sqrt(2)
h = 1/sp.sqrt(10+4*s2)
print("(4+(2+sqrt2)^2) h^2 == 1:", sp.simplify((4+(2+s2)**2)*h**2) == 1)
print("h =", sp.N(h, 15), " h<0.2528:", sp.N(h,30) < sp.Rational(2528,10000))
sp12 = sp.sin(sp.pi/12)
print("sin(pi/12) == (sqrt6-sqrt2)/4:", sp.simplify(sp12-(sp.sqrt(6)-s2)/4)==0, sp.N(sp12,15), " >0.2588:", sp.N(sp12,30)>sp.Rational(2588,10000))
print("16h =", sp.N(16*h,10), " 16 sin(pi/12) =", sp.N(16*sp12,10))
# distances from (0,1) to six lines
P = sp.Matrix([0,1])
dists = [sp.Abs(0-h), sp.Abs(0+h), sp.Abs(1-h), sp.Abs(1+h), sp.Abs(1-0)/s2, sp.Abs(1+0)/s2]
print("distances from (0,1):", [sp.N(t,6) for t in dists], " min == h:", sp.simplify(min(dists, key=lambda t: sp.N(t)) - h) == 0)
print("|vertex| = sqrt2 h < 1:", sp.N(s2*h) < 1)

# Prop nearcentral: arccos(1-2e) = 2 arcsin sqrt(e)
e = sp.symbols('e', positive=True)
for ev in [sp.Rational(1,10), sp.Rational(1,2), sp.Rational(9,10)]:
    print("arccos(1-2e)-2asin(sqrt e) at", ev, sp.N(sp.acos(1-2*ev)-2*sp.asin(sp.sqrt(ev)), 30))
# arccos(-x)-arccos(x) = 2 arcsin x
print("acos(-x)-acos(x)-2asin(x) at 1/3:", sp.N(sp.acos(-sp.Rational(1,3))-sp.acos(sp.Rational(1,3))-2*sp.asin(sp.Rational(1,3)),30))
# f' formula
mu, ep = sp.symbols('mu ep', positive=True)
f = sp.acos(mu-ep)-sp.acos(mu+ep)
fp = sp.diff(f, mu)
print("f' check:", sp.simplify(fp - ((1-(mu+ep)**2)**sp.Rational(-1,2) - (1-(mu-ep)**2)**sp.Rational(-1,2))))
# Cor barrier: 1-3c/2 > -(1-c/2) iff c<1
cc = sp.symbols('cc')
print("1-3c/2+(1-c/2) =", sp.expand(1-sp.Rational(3,2)*cc+(1-cc/2)))
# Integral identity in two-caps
b, E, X = sp.symbols('b E X', positive=True)
print("int_{b-E}^{b+E}(1-x)^2 - (2E(1-b)^2+2E^3/3) =", sp.simplify(sp.integrate((1-X)**2,(X,b-E,b+E)) - (2*E*(1-b)**2+sp.Rational(2,3)*E**3)))
print("int_0^{1-E}(1-x)^2 - (1-E^3)/3 =", sp.simplify(sp.integrate((1-X)**2,(X,0,1-E)) - (1-E**3)/3))
print("(1-E^3)/3 - (1+E)E^2/3 - (1-E^2-2E^3)/3 =", sp.simplify((1-E**3)/3-(1+E)*E**2/3-(1-E**2-2*E**3)/3))
# sm-tilt identity
Kk, z = sp.symbols('K z', positive=True)
zz = 1-1/(Kk*E)
print("K(2z-z^2) - (1/E)(KE-1/(KE)) =", sp.simplify(Kk*(2*zz-zz**2) - (Kk*E-1/(Kk*E))/E))
# incidences constants
n, d = sp.symbols('n d', positive=True)
q = (n-d)/(d*(n-1)); th = (n-d)/(n*(d-1))
print("1/(1-q) - (1+theta) =", sp.simplify(1/(1-q)-(1+th)))
print("q<1 iff n(d-1)>0: d(n-1)-(n-d) =", sp.expand(d*(n-1)-(n-d)))
