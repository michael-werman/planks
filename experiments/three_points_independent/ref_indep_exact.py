import sympy as sp
s,t=sp.symbols('s t',real=True)
num=sp.expand(-2*s*(sp.Rational(3,4)-s-s**2)+(1-s**2)*(1+2*s))
print("h' numerator:",num, " disc:",sp.discriminant(num,s))
# R4 exact
lhs=sp.Rational(1,2)+sp.sin(sp.pi/12); rhs=sp.cos(5*sp.pi/24)
print("R4: cos(5pi/24)-(1/2+sin(pi/12)) =",sp.N(rhs-lhs,30))
print("half-angle identity:",sp.simplify(sp.cos(5*sp.pi/12)-sp.sin(sp.pi/12)))
sv=(sp.sqrt(6)-sp.sqrt(2))/4
print("s^2+s/2-1/4 at s=sin(pi/12):",sp.nsimplify(sp.expand(sv**2+sv/2-sp.Rational(1,4))), sp.N(sv**2+sv/2-sp.Rational(1,4)))
print("10>6:",10>6)
# derivative of r
r=sp.acos(sp.Rational(1,2)+sp.sin(t))
rp=sp.diff(r,t)
print("r'^2 - h(sin t):",sp.simplify(rp**2-(1-sp.sin(t)**2)/(sp.Rational(3,4)-sp.sin(t)-sp.sin(t)**2)))
# values
for v in [sp.pi/6,0,-sp.pi/6,-sp.pi/2]: print(v, sp.simplify(r.subs(t,v)))
# Lemma1 f'^2
rho=sp.symbols('rho',positive=True)
f=sp.asin(rho*sp.cos(t)); print("f'^2:",sp.simplify(sp.diff(f,t)**2))
