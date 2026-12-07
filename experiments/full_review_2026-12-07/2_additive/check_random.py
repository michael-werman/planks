from fractions import Fraction as F
from math import comb, log, exp, ceil, factorial, prod
# (1) EXACT: e^{1/2}<1.65 via e < sum_{k<=10} 1/k! + 1/(10!*10)  and 1.65^2 > that
eup=sum(F(1,factorial(k)) for k in range(11))+F(1,factorial(10)*10)
print("EXACT e^(1/2)<1.65:", F(165,100)**2>eup)
# polynomial 1+1.175t-1.65t^2>=1 on (0,1/4]  <=> t<=1175/1650
print("EXACT root 1175/1650 =",F(1175,1650),">=1/4:",F(1175,1650)>=F(1,4))
print("EXACT expansion:", (1+2*F(1,7))*(1-F(825,1000)*F(1,7)) == 1+F(1175,1000)*F(1,7)-F(165,100)*F(1,49))
# (2) EXACT: neighbour count bound and Bernoulli, for n0>=2d
bad=0
for d in range(1,9):
  for n0 in range(2*d,60):
    lhs=comb(n0,d)-comb(n0-d,d)-1
    if F(lhs)>F(comb(n0,d)*d*d,n0-d+1): bad+=1
    if F(comb(n0-d,d),comb(n0,d))<1-F(d*d,n0-d+1): bad+=1
print("EXACT neighbour/Bernoulli bound violations:",bad)
# (3) EXACT: prod_{i<d}(1-i/n0) >= 1-d^2/(2n0)
bad=0
for d in range(1,12):
  for n0 in range(d+1,80):
    if F(comb(n0,d)*factorial(d),n0**d)<1-F(d*d,2*n0): bad+=1
print("EXACT Step-3 product bound violations:",bad)
# (4) EXACT: Prop(a) example {0..n-1} sums form an interval of length d(n-d)+1
from itertools import combinations
bad=0
for d in range(2,5):
  for n in range(d+1,12):
    s=set(sum(c) for c in combinations(range(n),d))
    lo=d*(d-1)//2
    if s!=set(range(lo,lo+d*(n-d)+1)) or d*(n-d)+1<n or len({x%n for x in s})!=n: bad+=1
print("EXACT Prop(a) example violations:",bad)
# (5) FLOATING POINT: Janson constant sensitivity: if Delta were over ORDERED pairs, need (1+2t)(1-t e^{2t})>=1
f=lambda t:(1+2*t)*(1-t*exp(2*t))
print("FLOAT ordered-pair variant at t=1/4:",f(0.25)," unordered variant at 1/4:",(1+0.5)*(1-0.125*exp(0.5)))
lo,hi=1e-9,0.25
for _ in range(100):
  m=(lo+hi)/2
  (lo,hi)=(m,hi) if f(m)>=1 else (lo,m)
print("FLOAT ordered-pair variant holds for t <=",lo)
# (6) FLOATING POINT: Prop B-random parameters at some d
def params(d):
  dl=1/log(d); n0=ceil(d**3*log(d)**3); C=comb(n0,d)
  ok=lambda N: C/N>=(1+2*dl)*log(2*N)
  lo,hi=1,C
  while lo<hi:
    m=(lo+hi+1)//2
    if ok(m): lo=m
    else: hi=m-1
  N=lo; mu=C/N
  h2=mu*d*d<=dl*(n0-d+1); h3=n0**2<=N
  ratio=(C*factorial(d)/n0**d)/mu*2*d*log(d)
  return dict(d=d,n0=n0,mu_over_dlogd=mu/(d*log(d)),h2=h2,h3=h3,normalised=ratio)
for d in (55,80,97,98,100,200):
  print("FLOAT",params(d))
