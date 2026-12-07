# EXACT (sympy rationals/radicals): pencil slack, St conformal factor, chordal formula, s bracket.
import sympy as sp
r2 = sp.sqrt(2); s = sp.sin(sp.pi/8)
assert sp.simplify(s - sp.sqrt(2 - r2)/2) == 0
q = lambda k: sp.Matrix([sp.cos(k*sp.pi/4), sp.sin(k*sp.pi/4)])
slacks = set()
for k in range(8):
    for j, (g, gp) in ((k+1, (r2, 1)), (k+2, (1, r2))):
        w = q(j) - g*q(k) - gp*q(k+3)
        val = g*s + gp*s - sp.sqrt(sp.simplify(w.dot(w))) - s
        slacks.add(sp.nsimplify(sp.simplify(val - r2*s)))
print('pencil slack minus sqrt2*s over 16 windows:', slacks)
a, b = sp.symbols('a b', real=True)
St = sp.Matrix([2*a, 2*b, 1-a**2-b**2])/(1+a**2+b**2)
Sa, Sb = St.diff(a), St.diff(b)
print('|St_a|^2*(1+r^2)^2/4 :', sp.simplify(Sa.dot(Sa)*(1+a**2+b**2)**2/4))
print('|St_b|^2*(1+r^2)^2/4 :', sp.simplify(Sb.dot(Sb)*(1+a**2+b**2)**2/4))
print('St_a . St_b          :', sp.simplify(Sa.dot(Sb)))
print('|St|^2               :', sp.simplify(St.dot(St)))
c, d = sp.symbols('c d', real=True)
St2 = St.subs({a: c, b: d}, simultaneous=True)
lhs = (St - St2).dot(St - St2)
rhs = 4*((a-c)**2+(b-d)**2)/((1+a**2+b**2)*(1+c**2+d**2))
print('chordal identity residual:', sp.simplify(lhs - rhs))
# inverse on closed upper hemisphere: (a,b)=(x,y)/(1+z)
x,y,z = St
print('inverse residual:', sp.simplify(sp.Matrix([x/(1+z) - a, y/(1+z) - b])))
# u2 third coordinate
print('<e3,St(a,0)> =', sp.simplify(St.subs(b,0)[2]), ' derivative:', sp.factor(sp.diff(St.subs(b,0)[2], a)))
