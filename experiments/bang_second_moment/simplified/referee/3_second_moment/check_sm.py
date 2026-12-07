from fractions import Fraction as Fr
import random
random.seed(1)
# identity K(2z-z^2) = (1/e)(Ke - 1/(Ke)), z = 1-1/(Ke)
for K in [3,4,10,56]:
    for e in [Fr(1,K),Fr(1,3),Fr(1,2),Fr(9,10),Fr(99,100)]:
        if K*e<1: continue
        z=1-1/(K*e)
        assert K*(2*z-z*z)==(1/e)*(K*e-1/(K*e))
# random gammas with sum <= K-1/e: check sum(2g-g^2) <= (1/e)(Ke-1/(Ke))
bad=0
for trial in range(20000):
    K=random.randint(2,30); e=Fr(random.randint(1,999),1000)
    if K*e<1: continue
    budget=K-1/e
    g=[Fr(random.randint(0,1000),1000) for _ in range(K)]
    S=sum(g)
    if S>budget:
        if budget<0: continue
        g=[x*budget/S for x in g] if S>0 else g
    assert sum(g)<=budget and all(0<=x<=1 for x in g)
    lhs=sum(2*x-x*x for x in g); rhs=(1/e)*(K*e-1/(K*e))
    if lhs>rhs: bad+=1
print("violations",bad)
# eps>=1 : RHS negative; n=d+1 theta
for e in [Fr(1),Fr(2),Fr(101,100)]:
    assert 1-e**2-2*e**3<0
for d in [2,3,5]:
    for n in [d+1,d+2,100]:
        th=Fr(n-d,n*(d-1)); assert th>0
# final algebra: (1-e^2-2e^3)/(6e) < (2+th)/e * X  <=> X > (1-e^2-2e^3)/(6(2+th))
print("ok")
