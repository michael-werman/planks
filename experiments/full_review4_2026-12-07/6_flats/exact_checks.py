# Exact checks for packet 6_flats (Fractions / sympy rationals).
from fractions import Fraction as Fr
from itertools import product
import random, sympy as sp
random.seed(1)

# 1. divided-difference coefficients c_l: sum c_l = 0, sum c_l l^k = 0 for k<j, nonzero for k=j
for j in range(1,8):
    c=[Fr(1) for _ in range(j+1)]
    for l in range(j+1):
        for lp in range(j+1):
            if lp!=l: c[l]/= (l-lp)
    for k in range(0,j):
        assert sum(c[l]*Fr(l)**k for l in range(j+1))==0
    assert sum(c[l]*Fr(l)**j for l in range(j+1))==1
    if j==1: assert c==[-1,1]
print("1. c_l divided differences OK j=1..7")

# 2. chart sumset lemma, exact, and grid covering bound
def chart(j,m,M):
    nu=Fr(M**(j+1)-1,2)
    G=list(product(range(M),repeat=m-1))
    B0=[tuple(Fr(g)-nu for g in gg)+(nu,) for gg in G]
    Bl=[[tuple(Fr(M**l*g) for g in gg)+(Fr(0),) for gg in G] for l in range(1,j+1)]
    S=set()
    for choice in product(B0,*Bl):
        S.add(tuple(sum(v[h] for v in choice) for h in range(m)))
    X=[Fr(k)-nu for k in range(M**(j+1))]
    target=set(tuple(xi)+(nu,) for xi in product(X,repeat=m-1))
    assert S==target, (j,m,M)
    # multiplicity: number of choices = |target|
    assert len(B0)*len(G)**j==len(target)
    # covering: random rational p in [-1,1]^{m-1}, plus grid midpoints and corners
    for _ in range(300):
        p=[Fr(random.randint(-1000,1000),1000) for _ in range(m-1)]
        best=min(sum((p[h]-xi[h]/nu)**2 for h in range(m-1)) for xi in product(X,repeat=m-1))
        assert best<= Fr(m-1)/(4*nu*nu)
    return nu
for (j,m,M) in [(1,2,2),(1,2,3),(1,3,2),(2,2,2),(2,3,2),(1,4,2),(3,2,2),(2,2,3),(1,3,3)]:
    chart(j,m,M)
print("2. chart sumset = {(xi,nu)}, grid bound OK")

# 3. U_{d,j}: at n=n_M exactly, n^{(j+1)/(m-1)}*theta_M / U = M^{j+1}/(M^{j+1}-1) -> 1
for d in range(2,7):
    for j in range(1,d):
        m=d-j+1
        for M in [2,5,50]:
            n=m*(j+1)*M**(m-1)
            lhs=sp.Rational(n)**sp.Rational(j+1,m-1)*sp.sqrt(m-1)/(M**(j+1)-1)
            U=sp.sqrt(d-j)*sp.Rational((d-j+1)*(j+1))**sp.Rational(j+1,d-j)
            assert sp.simplify(lhs/U - sp.Rational(M**(j+1),M**(j+1)-1))==0
        if j==d-1: assert sp.simplify(sp.sqrt(d-j)*sp.Rational((d-j+1)*(j+1))**sp.Rational(j+1,d-j)-(2*d)**d)==0
print("3. U_{d,j} and U_{d,d-1}=(2d)^d OK")

# 4. omega identities and beta
def om(k): return sp.pi**sp.Rational(k,2)/sp.gamma(sp.Rational(k,2)+1)
def beta(d,j): return sp.gamma(sp.Rational(j,2))*sp.gamma(sp.Rational(d-j,2)+1)/sp.gamma(sp.Rational(d,2))
for d in range(3,30):
    assert sp.simplify(beta(d,1))>1
    for j in range(2,d-1):
        assert sp.simplify(om(d)/(om(j)*om(d-j)) - sp.Rational(j,d)*beta(d,j))==0
        b=sp.nsimplify(beta(d,j)); 
        assert sp.N(b,50)<=1  # single central flat: k=1,rho=1 must satisfy bound
    if d>=4: assert sp.N(beta(d,d-1),50)<1
    assert sp.N(om(d)/(2*om(d-1)),50)<1  # (a) constant for j=1 or d-1 below 1
print("4. omega_d/(omega_j omega_{d-j}) = (j/d) beta; beta(d,1)>1; beta(d,d-1)<1 (d>=4); beta<=1 for 2<=j<=d-2  (sympy, comparisons via 50-digit N)")
print("   beta(3,2)=",sp.simplify(beta(3,2)),"beta(5,3)=",sp.simplify(beta(5,3)))

# 5. lower <= upper in eq:flats-bounds; (c) vs (b) comparison
for d in range(3,25):
    for j in range(1,d-1):
        b=1 if j==1 else beta(d,j)
        lo=(sp.factorial(j+1)*b)**sp.Rational(1,d-j)
        U=sp.sqrt(d-j)*sp.Rational((d-j+1)*(j+1))**sp.Rational(j+1,d-j)
        assert sp.N(lo,40)<sp.N(U,40)
for d in range(2,60):
    assert sp.N(sp.pi/2*(d+1)**(d-1),40) < (2*d)**d
print("5. eq bounds consistent; pi/2 (d+1)^{d-1} < (2d)^d for d<60")

# 6. ellipsoid remark with random rational A, x0, u (squared quantities)
for _ in range(200):
    d=random.choice([2,3,4])
    A=sp.Matrix(d,d,lambda a,b: sp.Rational(random.randint(-9,9),random.randint(1,5)))
    if A.det()==0: continue
    x0=sp.Matrix(d,1,lambda a,b: sp.Rational(random.randint(-9,9),7))
    u=sp.Matrix(d,1,lambda a,b: sp.Rational(random.randint(-9,9),5))
    if u.norm()==0: continue
    h=sp.Rational(random.randint(-9,9),3)
    y=sp.Matrix(d,1,lambda a,b: sp.Rational(random.randint(-9,9),4))
    up=A.T*u
    # dist(Phi(y),H)^2 * |u|^2 = (<u,x0+Ay>-h)^2 ;  dist(y,Phi^-1 H)^2*|u'|^2 = (<u',y>-(h-<u,x0>))^2
    lhs=((u.T*(x0+A*y))[0]-h)**2/(u.T*u)[0]
    rhs=(up.T*up)[0]/(u.T*u)[0]*(((up.T*y)[0]-(h-(u.T*x0)[0]))**2/(up.T*up)[0])
    assert sp.simplify(lhs-rhs)==0
    # equal Euclidean widths: e unit normal of Phi^{-1}H, ball half-width t*|A^{-T}e| ; check |A^T u_hat| * |A^{-T} e| = 1
    e=up/sp.sqrt((up.T*up)[0]); uh=u/sp.sqrt((u.T*u)[0])
    assert sp.simplify(sp.sqrt(((A.T*uh).T*(A.T*uh))[0])*sp.sqrt(((A.T.inv()*e).T*(A.T.inv()*e))[0])-1)==0
print("6. ellipsoid scaling identities OK")

# 7. 'the ball': dist(x,o+E) >= 1 - <x,o> for unit x in E^perp (exact, rational o, coordinate E)
for _ in range(500):
    d=random.choice([2,3,4,5]); j=random.randint(1,d-1)
    o=[Fr(random.randint(-99,99),100*d) for _ in range(d)]
    # E = span(e_0..e_{j-2}); E^perp = coords j-1..d-1; take x = +-e_{d-1}
    x=[0]*d; x[d-1]=Fr(-1) if o[d-1]>0 else Fr(1)
    dist2=sum((x[h]-o[h])**2 for h in range(j-1,d))
    assert dist2>=(1-sum(x[h]*o[h] for h in range(d)))**2 and 1-sum(x[h]*o[h] for h in range(d))>=1
print("7. R_j(ball)>=1 inequality OK")
