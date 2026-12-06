# FLOATING POINT grid checks of R1,R2,R3,R5,R6 and concavity
import math
P=math.pi
r=lambda t: math.acos(0.5+math.sin(t))
n=20000
print("R1 min",min(r(t)-(P/3-2*t) for t in [P/6*i/n for i in range(n+1)]))
print("R2 min",min(r(-t)-(P/3+t) for t in [P/6*i/n for i in range(n+1)]))
print("R3 min",min(r(-t)-P/2 for t in [P/6+(P/3)*i/n for i in range(n)]))
K=lambda p: r(p)+r(-p)+2*r(min(p,P/6-p))
ks=[(K(P/6*i/n)-P,P/6*i/n) for i in range(n+1)];print("R5 min",min(ks))
m=400;best=(9,0,0)
for i in range(m+1):
  for j in range(m+1):
    p=P/12*i/m; q=p+(P/6-2*p)*j/m
    v=3*r(p)+r(q)+p+q-P
    best=min(best,(v,p,q))
print("R6 min",best)
ts=[-P/2+1e-9+(2*P/3-2e-9)*i/n for i in range(n+1)]
print("max 2nd diff",max(r(ts[i-1])-2*r(ts[i])+r(ts[i+1]) for i in range(1,n)))
