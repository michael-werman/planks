# Exact checks for the elementary inequalities in Lemma B-random / Prop B-random.
from fractions import Fraction as F
from math import comb, factorial
# e < 2.7225 = 1.65^2  (so e^{1/2} < 1.65): e < sum_{k<=10} 1/k! + 2/11!
eup=sum(F(1,factorial(k)) for k in range(11))+F(2,factorial(11))
print("e upper bound",float(eup),"< 1.65^2:",eup<F(165,100)**2)
# (1+2δ)(1-0.825δ) >= 1 on (0,1/4]: polynomial 1.175δ-1.65δ^2 >=0 iff δ<=1.175/1.65
print("root 1.175/1.65 =",F(1175,1650),">= 1/4:",F(1175,1650)>=F(1,4))
# 4 log2 d^2 >= d+1 : use log 2 > 0.69
print("4*0.69*d^2>=d+1 for d>=1:",all(4*F(69,100)*d*d>=d+1 for d in range(1,200)))
# C(n0-d,d)/C(n0,d) >= 1 - d^2/(n0-d+1) for n0>=2d
ok=all(F(comb(n0-d,d),comb(n0,d))>=1-F(d*d,n0-d+1) for d in range(1,15) for n0 in range(2*d,2*d+80))
print("Bernoulli step ok:",ok)
# number of d-sets meeting J other than J
ok2=all(comb(n0,d)-comb(n0-d,d)-1<=F(comb(n0,d)*d*d,n0-d+1) for d in range(1,15) for n0 in range(2*d,2*d+80))
print("degree bound ok:",ok2)
# prod_{i<d}(1-i/n0) >= 1-d^2/(2n0), and binom(n0,d) d!/n0^d equals the product
ok3=True
for d in range(1,15):
  for n0 in range(d,d+80):
    p=F(1)
    for i in range(d): p*=1-F(i,n0)
    ok3&= p==F(comb(n0,d)*factorial(d),n0**d) and p>=1-F(d*d,2*n0)
print("Step-3 product ok:",ok3)
# binom(n,d) >= (n/d)^d
print("binom >= (n/d)^d:",all(comb(n,d)*d**d>=n**d for d in range(1,12) for n in range(d,d+60)))
# d=2 vacuity of Lemma B-random: mu=C(n0,2)/N <= 1/2 when n0^2<=N, but mu >= log 2 > 0.69
print("d=2: max mu with n0^2<=N is", max(F(comb(n0,2),n0*n0) for n0 in range(2,500)), "< 0.69")
# Prop (a) count: d(n-d)+1 >= n iff (d-1)(n-d-1)>=0
print("(a) identity:",all(d*(n-d)+1-n==(d-1)*(n-d-1) for d in range(1,30) for n in range(d+1,60)))
# (a) sums of d distinct elements of {0..n-1} are exactly an interval
from itertools import combinations
okA=all({sum(c) for c in combinations(range(n),d)}==set(range(d*(d-1)//2,d*(d-1)//2+d*(n-d)+1)) for d in range(1,6) for n in range(d+1,13))
print("(a) interval claim:",okA)
