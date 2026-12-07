# EXACT (sympy rationals/radicals): conformal factor of St, chordal formula, pencil slack claim.
import sympy as sp
a,b,c,d=sp.symbols('a b c d',real=True)
St=lambda a,b: sp.Matrix([2*a,2*b,1-a**2-b**2])/(1+a**2+b**2)
J=St(a,b).jacobian([a,b])
G=sp.simplify(J.T*J)
print('J^T J =',G, ' expected 4/(1+a^2+b^2)^2 I:', sp.simplify(G-4/(1+a**2+b**2)**2*sp.eye(2))==sp.zeros(2))
v=St(a,b)-St(c,d)
print('chordal formula:', sp.simplify(v.dot(v)-4*((a-c)**2+(b-d)**2)/((1+a**2+b**2)*(1+c**2+d**2)))==0)
print('|St|=1:', sp.simplify(St(a,b).dot(St(a,b)))==1)
r2=sp.sqrt(2); s=sp.sin(sp.pi/8)
q=lambda k: sp.Matrix([sp.cos(k*sp.pi/4),sp.sin(k*sp.pi/4)])
for k in range(8):
    for j,(g,gp) in ((k+1,(r2,1)),(k+2,(1,r2))):
        w=q(j)-g*q(k)-gp*q(k+3)
        n=sp.sqrt(sp.nsimplify(sp.simplify(w.dot(w))))
        slack=sp.simplify(g*s+gp*s-n-s)
        assert sp.simplify(slack-r2*s)==0, (k,j,slack)
print('pencil slack = sqrt2*s for all 16 windows: OK')
# s value and h(3/5) (floating point, monitoring only)
print('s =',sp.N(s,40),' h(3/5) float =',sp.N(sp.pi-3*sp.asin(s+sp.Rational(3,5))-5*sp.asin(s-sp.Rational(3,5)),15))
print('s+3/5 < 1:', sp.N(s+sp.Rational(3,5))<1, '  Lemma W(a) bound 2sqrt4/5 =', sp.Rational(4,5), ' s+3/5 =',sp.N(s+sp.Rational(3,5),6))
# Bang/intro aside not needed. Degenerate: 1+|m|>s trivially.
