from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import random
random.seed(1)
# 1. combinatorial identities, exact, random rational heights
for n in range(3,9):
  for d in range(2,n):
    K=comb(n,d)
    t=[Fr(random.randint(-100,100),100) for _ in range(n)]
    m0=sum(t)/n; X=[x-m0 for x in t]; V=sum(x*x for x in X)/n
    sb=Fr(0); sV=Fr(0)
    for F in combinations(range(n),d):
      mu=sum(t[i] for i in F)/d
      sb+=(mu-m0)**2; sV+=sum((t[i]-mu)**2 for i in F)/d
    th=Fr(n-d,n*(d-1))
    assert comb(n-2,d-1)*n*(n-1)==K*d*(n-d)
    assert sb==K*V*Fr(n-d,d*(n-1)), (n,d)
    assert sV==K*V*Fr(n*(d-1),d*(n-1))
    if V: assert sb==th*sV
print("identities ok")
# 2. G(1) > (1-e^2-2e^3)/(6e), and integral identity, exact for many rational eps in (0,1)
def G(a,e):
  s=Fr(0); j=1
  while (2*j-1)*e<a: s+=(a-(2*j-1)*e)**2; j+=1
  return s
worst=None
for q in range(1,400):
  for p in range(1,q):
    e=Fr(p,q)
    g=G(Fr(1),e); b=(1-e**2-2*e**3)/(6*e)
    assert g>b,(e)
    J=max(j for j in range(1,q+2) if (2*j-1)*e<1)
    assert 1-e<=2*J*e<1+e
    # integral over [0,2J e] of (1-x)^2 = 2e G + 2/3 J e^3
    I=(1-(1-2*J*e)**3)/3
    assert I==2*e*g+Fr(2,3)*J*e**3
    r=g-b
    if worst is None or r<worst[0]: worst=(r,e)
print("G bound ok, min gap",float(worst[0]),"at eps",worst[1])
# convexity midpoint with m0 near +-1
for q in range(2,60):
  for p in range(1,q):
    e=Fr(p,q)
    for m0 in [Fr(-1),Fr(-99,100),Fr(0),Fr(1,3),Fr(99,100),Fr(1)]:
      assert G(1+m0,e)+G(1-m0,e)>=2*G(Fr(1),e)
print("convexity ok")
