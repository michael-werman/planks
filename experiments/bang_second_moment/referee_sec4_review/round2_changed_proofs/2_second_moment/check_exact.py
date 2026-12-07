from fractions import Fraction as Fr
from math import comb
from itertools import combinations
import random
# 1. combinatorial identities and moment identities, exact, random rational heights
random.seed(1)
for d in range(2,6):
    for n in range(d+1,d+6):
        K=comb(n,d)
        assert comb(n-1,d-1)*n==K*d
        assert comb(n-1,d-1)-comb(n-2,d-2)==comb(n-2,d-1)
        assert comb(n-2,d-1)*n*(n-1)==K*d*(n-d)
        t=[Fr(random.randint(-100,100),100) for _ in range(n)]
        m0=sum(t)/n; V=sum((x-m0)**2 for x in t)/n
        sb=sv=0
        for F in combinations(range(n),d):
            mu=sum(t[i] for i in F)/d
            sb+=(mu-m0)**2; sv+=sum((t[i]-mu)**2 for i in F)/d
        th=Fr(n-d,n*(d-1))
        assert sb==K*V*Fr(n-d,d*(n-1)), (d,n)
        assert sv==K*V*Fr(n*(d-1),d*(n-1))
        assert sb==th*sv
print("identities ok")
# 2. Phi(1) bound, tiling, eps-grid exact
def Phi(a,e):
    s=0;j=1
    while (2*j-1)*e<a:
        s+=(a-(2*j-1)*e)**2; j+=1
    return s
worst=None
for q in range(2,400):
    for p in range(1,q):
        e=Fr(p,q)
        P1=Phi(Fr(1),e)
        J=0
        while (2*(J+1)-1)*e<1: J+=1
        assert J>=1 and 1-e<=2*J*e<1+e
        # exact integral of (1-x)^2 over [0,2Je] = (1-(1-2Je)^3)/3
        I=(1-(1-2*J*e)**3)/3
        assert I==2*e*P1+Fr(2,3)*J*e**3
        assert Fr(1,3)*(1-e**3)<=I
        rhs=(1-e**2-2*e**3)/(6*e)
        assert P1>rhs
        r=P1/rhs if rhs>0 else None
        if r is not None and (worst is None or r<worst[0]): worst=(r,e)
print("Phi bound ok; min ratio Phi(1)/bound", float(worst[0]), worst[1])
# 3. convexity midpoint
for q in range(2,60):
  for p in range(1,q):
    e=Fr(p,q)
    for k in range(0,41):
        m=Fr(k,20)-1
        assert Phi(1+m,e)+Phi(1-m,e)>=2*Phi(Fr(1),e)
print("convexity ok")
# 4. tilt algebra: K(2z-z^2) = (1/e)(Ke-1/(Ke))
for K in range(1,30):
  for e in [Fr(1,K),Fr(1,3),Fr(7,10),Fr(99,100)]:
    if K*e<1: continue
    z=1-1/(K*e)
    assert K*(2*z-z*z)==(K*e-1/(K*e))/e
# 5. CS form
for _ in range(2000):
    b=Fr(random.randint(0,50),7); c=Fr(random.randint(0,50),7); th=Fr(random.randint(1,50),13)
    assert (b+c)**2<=(1+th)*(b*b/th+c*c)
print("algebra ok")
