from fractions import Fraction as F
from math import comb
def crit(c,tb,r): # returns LHS, RHS, holds?
    L=6*(2+tb)*((1+c)-1/(1+c)); R=1-r**2-2*r**3; return L,R,L<=R
rows=[("d=2,n=3",F(1,36),F(1,3),3,F(37,108)),("d=2,n=4",F(1,36),F(1,2),6,F(37,216)),
("d=2,n>=5",F(1,36),F(1),10,F(37,360)),("d>=3,n=d+1",F(1,30),F(1,8),4,F(31,120)),
("d>=3,n>=d+2",F(1,30),F(1,2),10,F(31,300)),("d>=8",F(1,26),F(1,7),9,F(3,26)),("d>=11",F(1,25),F(1,10),12,F(13,150))]
for name,c,tb,K,r in rows:
    L,R,ok=crit(c,tb,r)
    print(name,"r==(1+c)/K:",r==(1+c)/K,"0<r<1:",0<r<1,"crit:",ok,"slack R-L=",R-L,float(R-L))
print("next fractions (r=(1+c)/K):")
for name,c,tb,K in [("d=2,n>=5",F(1,35),F(1),10),("n>=d+2",F(1,29),F(1,2),10),("d>=8",F(1,25),F(1,7),9),("d>=11",F(1,24),F(1,10),12),
  ("d=2,n=3 @1/35",F(1,35),F(1,3),3),("d=2,n=4 @1/35",F(1,35),F(1,2),6),("d>=3,n=d+1 @1/29",F(1,29),F(1,8),4)]:
    r=(1+c)/K; L,R,ok=crit(c,tb,r); print(name,"holds:",ok,float(R-L))
# best c for each row (float exploration via bisection on exact crit)
for name,c0,tb,K,_ in rows:
    lo,hi=F(0),F(1)
    for _ in range(60):
        m=(lo+hi)/2; ok=crit(m,tb,(1+m)/K)[2]; lo,hi=(m,hi) if ok else (lo,m)
    print(name,"sup c ~ 1/%.3f (float)"%(1/float(lo)))
# coverage: brute check theta<=tb, K>=Krow for parameter ranges
def theta(n,d): return F(n-d,n*(d-1))
bad=[]
for d in range(2,40):
  for n in range(d+1,d+60):
    K=comb(n,d); t=theta(n,d)
    cases=[]
    if d==2: cases.append(rows[0] if n==3 else rows[1] if n==4 else rows[2])
    if d>=3: cases.append(rows[3] if n==d+1 else rows[4])
    if d>=8: cases.append(rows[5])
    if d>=11: cases.append(rows[6])
    for row in cases:
      if not (t<=row[2] and K>=row[3]): bad.append((d,n,row[0]))
print("coverage violations:",bad)
