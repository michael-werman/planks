from fractions import Fraction as F
from math import comb
def crit(c,tb,K):
    r=(1+c)/K
    L=6*(2+tb)*((1+c)-1/(1+c)); R=1-r*r-2*r**3
    return L<=R, r, L, R, float(R-L)
rows=[("d2n3",F(1,36),F(1,3),3,F(37,108)),("d2n4",F(1,36),F(1,2),6,F(37,216)),("d2n5+",F(1,36),F(1),10,F(37,360)),
("d3+",F(1,36),F(1,2),4,F(37,144)),("d3+n=d+1",F(1,30),F(1,8),4,F(31,120)),("d3+n>=d+2",F(1,30),F(1,2),10,F(31,300)),
("d8+",F(1,26),F(1,7),9,F(3,26)),("d11+",F(1,25),F(1,10),12,F(13,150))]
for name,c,tb,K,r in rows:
    ok,rr,L,R,m=crit(c,tb,K); print(name,ok,rr==r,m)
print("next fractions")
nxt={"d2n3":F(1,35),"d2n4":F(1,35),"d2n5+":F(1,35),"d3+n=d+1":F(1,29),"d3+n>=d+2":F(1,29),"d8+":F(1,25),"d11+":F(1,24)}
for name,c,tb,K,r in rows:
    if name in nxt: print(name,nxt[name],crit(nxt[name],tb,K)[0],crit(nxt[name],tb,K)[4])
# theta and K checks
for d in range(2,40):
    for n in range(d+1,d+60):
        th=F(n-d,n*(d-1)); K=comb(n,d)
        assert th<F(1,d-1)
        if n==d+1: assert th==F(1,(d+1)*(d-1))
        assert K>=d+1
        if n>=d+2 and d>=3: assert K>=comb(d+2,2)>=10
        if d==2:
            tb,Km = (F(1,3),3) if n==3 else (F(1,2),6) if n==4 else (F(1),10)
            assert th<=tb and K>=Km
        if d>=3:
            assert th<=F(1,2) and K>=4
            if n==d+1: assert th<=F(1,8)
        if d>=8: assert th<=F(1,7) and K>=9
        if d>=11: assert th<=F(1,10) and K>=12
        assert n**d>=comb(n,d)*__import__('math').factorial(d)
print("case asserts ok")
# corollary: K=4 positivity, kappa values
K=4; print("1-4/K^2-16/K^3 at K=4:",1-F(4,K*K)-F(16,K**3))
import math
for d in [2,3,4,10,100,10**6]:
    g=(d-1)/(6*(2*d-1)); k=(g+math.sqrt(g*g+4))/2; print(d,k)
print((1+math.sqrt(1297))/36,(1+math.sqrt(577))/24, 37/36, 25/24)
# alt splits for d>=8, c=1/25 (refinement check, float of margin)
print("d8 split n=d+1:",crit(F(1,25),F(1,63),9)[0],"n>=d+2:",crit(F(1,25),F(1,7),45)[0])
print("d11 split c=1/24 n=d+1:",crit(F(1,24),F(1,120),12)[0],"n>=d+2:",crit(F(1,24),F(1,10),78)[0])
