# Referee's independent recomputation (exact Fractions unless marked FLOAT).
from fractions import Fraction as Q
from math import comb
import math

def fexact(r):
    tot=Q(0); k=1
    while k*r<1:
        tot+=(1-k*r)**2; k+=2
    return r*tot

def m(r):
    if r<=Q(1,5): return (1-r**2-2*r**3)/6
    return min(Q(59,375), fexact(r))

# Lemma 3 sanity
assert fexact(Q(1,5))==Q(4,25) and fexact(Q(1,3))==Q(4,27)
assert (1-Q(1,25)-Q(2,125))/6==Q(59,375)
for k in range(1,2000):   # check (b) formula on grid
    r=Q(1,5)+Q(k,2000)*(Q(1,3)-Q(1,5))
    assert fexact(r)==2*r-8*r**2+10*r**3
# FLOAT: inf_{rho<r} f vs m(r) on a grid
import numpy as np
rs=np.linspace(1e-4,0.999,20000)
fv=np.array([float(fexact(Q(x).limit_denominator(10**9))) for x in rs[::10]])
rr=rs[::10]
run=np.minimum.accumulate(fv)
bad=[(rr[i],run[i],float(m(Q(rr[i]).limit_denominator(10**9)))) for i in range(1,len(rr)) if run[i-1]< float(m(Q(rr[i]).limit_denominator(10**9)))-1e-12]
print("FLOAT Lemma3(c) violations:",bad[:3])
print("FLOAT max f on grid:",fv.max()," (ceiling 1/6=",1/6,")")

# Theorem A numbers
r0=Q(41,122); print("ThmA", 3*r0, fexact(r0), fexact(r0)>=Q(9,61), Q(59,375)>=Q(9,61), Q(9,61)/18)

def gam(c): k=1+c; return k-1/k
def theta(n,d): return Q(n-d, n*(d-1))
def crit(d0,c,K1):
    worst=None
    # tail
    r=(1+c)/K1; assert r<=Q(1,5)
    tail = (2+Q(1,d0-1))*gam(c) <= (1-r**2-2*r**3)/6
    allok=tail; cnt=0
    d=d0
    while d+1<K1:
        n=d+1
        while True:
            K=comb(n,d)
            if K>=K1: break
            rr=(1+c)/K; assert rr<1
            lhs=(2+theta(n,d))*gam(c); rhs=m(rr)
            cnt+=1
            if lhs>rhs: allok=False
            sl=rhs-lhs
            if worst is None or sl<worst[0]: worst=(sl,d,n,K)
            n+=1
        d+=1
    return tail, allok, cnt, (float(worst[0]),)+worst[1:]
for d0,c in [(2,Q(1,36)),(3,Q(1,30)),(8,Q(1,26)),(11,Q(1,25))]:
    print("main",d0,c,crit(d0,c,3000))
    print("  K>=1000 tail only:", (2+Q(1,d0-1))*gam(c) <= (1-((1+c)/1000)**2-2*((1+c)/1000)**3)/6)
for d0,c in [(2,Q(5,178)),(3,Q(5,148)),(8,Q(10,253)),(11,Q(5,124))]:
    print("finer",d0,c,crit(d0,c,10**5))
# limits
for d0 in [2,3,8,11]:
    g=(d0-1)/(6*(2*d0-1)); k=(g+math.sqrt(g*g+4))/2
    print("FLOAT limit d0=",d0," 1/(kinf-1)=",1/(k-1))
g=1/12; k=(g+math.sqrt(g*g+4))/2; print("FLOAT d->inf",1/(k-1))
# monotonic: does c slightly above finer value fail? (is the tail or small K binding)
for d0,c in [(2,Q(10,355)),(3,Q(10,295))]:
    print("next grid",d0,c,crit(d0,c,10**5)[:2])
