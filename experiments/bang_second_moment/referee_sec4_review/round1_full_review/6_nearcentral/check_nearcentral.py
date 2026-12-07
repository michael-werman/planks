# Floating-point exploration (NOT a certificate) for prop:nearcentral.
import math, random
from fractions import Fraction as F
def w(mu,e): return math.acos(min(1,mu-e))-math.acos(min(1,mu+e))
# 1. bound and monotonicity, identity arccos(1-2e)=2arcsin sqrt e
worst=0
for e in [0,1e-3,0.1,0.3,0.5,0.7,0.9,0.999]:
    B=2*math.asin(math.sqrt(e))
    assert abs(math.acos(1-2*e)-B)<1e-12
    xs=[i*(1-e)/2000 for i in range(2001)]
    vals=[w(x,e) for x in xs]
    assert all(vals[i]<=vals[i+1]+1e-14 for i in range(2000)),e
    for k in range(4000):
        mu=k*3/4000; v=w(mu,e); assert -1e-15<=v<=B+1e-12,(mu,e)
    assert abs(w(1-e,e)-B)<1e-12
# exact: (mu+e)^2-(mu-e)^2 = 4 mu e
for mu in [F(0),F(1,3),F(7,9)]:
    for e in [F(0),F(1,5),F(9,10)]:
        assert (mu+e)**2-(mu-e)**2==4*mu*e
# 2. d=2 random line families: eps = covering radius of the circle, check sum w >= pi
random.seed(1)
M=20000
pts=[(math.cos(2*math.pi*i/M),math.sin(2*math.pi*i/M)) for i in range(M)]
minratio=9
for trial in range(300):
    k=random.randint(2,7)
    L=[]
    for _ in range(k):
        t=random.uniform(0,2*math.pi); m=random.uniform(0,1.3)*random.random()
        L.append((math.cos(t),math.sin(t),m))
    eps=max(min(abs(x*a+y*b-m) for a,b,m in L) for x,y in pts)
    if eps>=1: continue
    s=sum(w(m,eps) for a,b,m in L)
    minratio=min(minratio,s/math.pi)
# tight example: k lines through 0, eps=sin(pi/2k)
for k in range(2,8):
    e=math.sin(math.pi/(2*k)); assert abs(k*w(0,e)-math.pi)<1e-12
print("min sum/pi over random d=2 families (grid eps, slightly underestimates):",minratio)
