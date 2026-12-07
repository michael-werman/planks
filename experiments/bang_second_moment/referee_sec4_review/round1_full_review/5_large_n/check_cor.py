from fractions import Fraction as F
from math import comb, isqrt
# exact checks
assert isqrt(1297)==36 and 36**2<1297; assert isqrt(577)==24 and 24**2<577
# kappa_2: kappa-1/kappa=1/18 <=> 18k^2-k-18=0 ; root (1+sqrt(1+4*18*18))/36
assert 1+4*18*18==1297 and 1+4*12*12==577
# bound at eps=2/K equals 1-4/K^2-16/K^3, positive for K>=4
for K in range(4,50):
    e=F(2,K); assert 1-e**2-2*e**3==1-F(4,K**2)-F(16,K**3)>0
# theta<1/(d-1), 1/(6(2+theta))>(d-1)/(6(2d-1)); g increasing
for d in range(2,30):
    for n in range(d+1,d+60):
        th=F(n-d,n*(d-1)); assert th<F(1,d-1); assert F(1,6*(2+th))>F(d-1,6*(2*d-1))
    assert F(d,6*(2*d+1))>F(d-1,6*(2*d-1))
# float exploration: root x_K -> kappa_d, x_K<2, n^d/d! >= K
import math
for d in (2,3,5):
    g=(d-1)/(6*(2*d-1)); kap=(g+math.sqrt(g*g+4))/2
    for n in (d+3,50,1000,10**5):
        K=comb(n,d); c=(1-4/K**2-16/K**3)*g; x=(c+math.sqrt(c*c+4))/2
        assert F(n**d,math.factorial(d))>=K and x<2
        print(d,n,K,x,kap)
print("ok")
