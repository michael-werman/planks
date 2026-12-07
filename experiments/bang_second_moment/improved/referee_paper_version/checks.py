from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import random
random.seed(1)
# 1. G(1) bound, exact, many eps in (0,1)
def G(a,e):
    s=Fr(0); j=1
    while (2*j-1)*e<a:
        s+=(a-(2*j-1)*e)**2; j+=1
    return s
bad=0
for q in range(2,80):
    for p in range(1,q):
        e=Fr(p,q)
        g=G(Fr(1),e)
        if not g> (1-e**2-2*e**3)/(6*e): bad+=1; print("G fail",e)
        # integral identity: int_0^{1-e}(1-x)^2 <= 2eG + 2/3 J e^3
        J=1
        while (2*J+1)*e<1: J+=1
        assert 1-e<=2*J*e<1+e
        assert Fr(1,3)*(1-e**3) <= 2*e*g+Fr(2,3)*J*e**3
print("G bound failures:",bad)
# convexity check G(1+m)+G(1-m)>=2G(1)
for _ in range(2000):
    e=Fr(random.randint(1,99),100); m=Fr(random.randint(-100,100),100)
    assert G(1+m,e)+G(1-m,e)>=2*G(Fr(1),e)
print("convexity ok")
# 2. counting identities exact
for n in range(3,9):
  for d in range(2,n):
    X=[Fr(random.randint(-50,50),37) for _ in range(n)]
    m0=sum(X)/n; X=[x-m0 for x in X]
    K=comb(n,d); V=sum(x*x for x in X)/n
    sb=Fr(0); sv=Fr(0)
    for F in combinations(range(n),d):
        mu=sum(X[i] for i in F)/d
        sb+=mu*mu; sv+=sum((X[i]-mu)**2 for i in F)/d
    th=Fr(n-d,n*(d-1))
    assert sb==K*V*Fr(n-d,d*(n-1)), (n,d)
    assert sv==K*V*Fr(n*(d-1),d*(n-1))
    assert sb==th*sv
    assert comb(n-2,d-1)*n*(n-1)==K*d*(n-d)
print("counting ok")
# 3. tilt algebra
for _ in range(1000):
    K=random.randint(2,50); e=Fr(random.randint(1,1000),1000*random.randint(1,K)) 
    if K*e<1: continue
    z=1-1/(K*e)
    assert K*(2*z-z*z)==(K*e-1/(K*e))/e
print("tilt identity ok")
