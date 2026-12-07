from fractions import Fraction as F
from math import comb, factorial, acos, asin, sin, pi, sqrt
# exact: n^d/C(n,d) -> d!, and C(a,d) <= a^d/d!
for d in (2,3,5):
    print(d, [float(F(n**d, comb(n,d))/factorial(d)) for n in (d+1, 100, 10**4)])
    assert all(comb(a,d)*factorial(d) <= a**d for a in range(0,200))
# exact: corollary, c in (0,1), 0<=eps<c/2 => -(1-c/2) < 1-c-eps and 1-c+eps < 1-c/2
for c in (F(1,100),F(1,2),F(99,100)):
    for eps in (F(0),c/4,c/2-F(1,10**6)):
        lo,hi=1-c-eps,1-c+eps
        assert -(1-c/2)<lo and hi<1-c/2, (c,eps)
print("cor |y| bound ok")
# float exploration: 2asin y <= pi y; (a) bracket limit; Prop w bound vs MVT
assert all(2*asin(k/1000) <= pi*k/1000+1e-15 for k in range(1001))
for K in (3,10,100):
    e=sin(pi/(2*K)); print(K, K*(acos(-e)-acos(e)))  # should be pi
for dl in (0,0.3,0.9):
    for e in (1e-3,1e-6):
        f=acos(dl-e)-acos(dl+e); print(dl,e,f/(2*e/sqrt(1-dl*dl)))
