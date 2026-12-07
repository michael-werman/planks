from fractions import Fraction as Fr
from math import comb
from itertools import combinations
import random
# binomial identities, exact
for d in range(2,7):
  for n in range(d,14):
    K=comb(n,d)
    assert comb(n-1,d-1)-comb(n-2,d-2)==comb(n-2,d-1)
    assert Fr(comb(n-2,d-1))==Fr(K*d*(n-d),n*(n-1))
    assert Fr(comb(n-2,d-2))==Fr(K*d*(d-1),n*(n-1))
    assert n-d<=(d-1)*n
print("binom ok")
# variance identities, exact rationals
random.seed(1)
for trial in range(200):
  d=random.randint(2,5); n=random.randint(d,9); K=comb(n,d)
  t=[Fr(random.randint(-100,100),100) for _ in range(n)]
  m0=sum(t)/n; X=[x-m0 for x in t]; V=sum(x*x for x in X)/n
  sd=sum(((sum(t[i] for i in F)/d)-m0)**2 for F in combinations(range(n),d))
  assert sd==K*V*Fr(n-d,d*(n-1))
  sVF=0
  for F in combinations(range(n),d):
    mu=sum(t[i] for i in F)/d
    VF=sum((t[i]-mu)**2 for i in F)/d
    assert d*VF==Fr(1,d)*sum((t[p]-t[q])**2 for p,q in combinations(F,2))
    sVF+=VF
  assert sum((t[p]-t[q])**2 for p,q in combinations(range(n),2))==n*n*V
  assert V==Fr(n-1,(d-1)*n*K)*d*sVF
print("variance ok")
# caps integral chain, exact
for k in range(1,400):
  e=Fr(k,400)
  J=1
  while (2*J+1)*e<1: J+=1
  assert 1-e<=2*J*e<1+e
  S=sum((1-(2*j-1)*e)**2 for j in range(1,J+1))
  # exact integral over tile
  I=sum(2*e*(1-(2*j-1)*e)**2+Fr(2,3)*e**3 for j in range(1,J+1))
  assert I==((1)**3-(1-2*J*e)**3)/3
  assert Fr(1,3)*(1-e**3)<=I
  assert S> (1-e**2-2*e**3)/(6*e)
print("caps ok")
# eps>=1 case
for k in range(0,100):
  e=1+Fr(k,10); assert 1+(1-e**2-2*e**3)/108<1
print("eps>=1 ok")
