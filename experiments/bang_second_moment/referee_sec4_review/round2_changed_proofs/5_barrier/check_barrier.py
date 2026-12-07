from fractions import Fraction as F
from math import acos, asin, sqrt, pi, comb, factorial, sin
# EXACT: corollary chain -(1-c/2) < 1-3c/2 iff c<1; eps<c/2 => 1-c in [0,1-eps], eta<1-c => eps<1-eta
for c in [F(1,100),F(1,3),F(2,3),F(9,10),F(99,100)]:
    assert -(1-c/2) < 1-F(3,2)*c
    for eps in [c/2-F(1,10**6), c/4]:
        assert 0 <= 1-c <= 1-eps and 1-c+eps < 1-c/2 and 1-c-eps > 1-F(3,2)*c > -1
        for eta in [F(0), (1-c)/2, (1-c)-F(1,10**6)]:
            assert eps < 1-eta
print("exact chain ok; boundary c=1 gives equality:", -(1-F(1)/2) == 1-F(3,2))
# FLOAT (exploration): f_eps(1-c) <= 2eps/sqrt(1-(1-c/2)^2)
worst=0
for c in [0.01,0.3,0.67,0.9,0.99,0.999]:
    for t in [1e-9,0.1,0.5,0.9,0.999999]:
        e=t*c/2; f=acos(1-c-e)-acos(1-c+e); b=2*e/sqrt(1-(1-c/2)**2)
        worst=max(worst,f/b)
print("float max f(1-c)/bound =",worst)
# FLOAT: 2 arcsin y <= pi y on [0,1]
print("float min pi*y-2asin y:",min(pi*y-2*asin(y) for y in [i/1000 for i in range(1001)]))
# FLOAT: (a) limit arccos(-e)-arccos(e)=2 asin e
print("float (a) limit err:",max(abs(acos(-e)-acos(e)-2*asin(e)) for e in [0,0.1,0.5,0.99]))
# EXACT: n^d/C(n,d) -> d!, binom(a,d)<=a^d/d!
for d in [2,3,5]:
    print(d, [float(F(n**d, comb(n,d))) for n in [10,1000,10**6]], factorial(d))
    assert all(comb(a,d)*factorial(d) <= a**d for a in range(0,200))
# FLOAT: MVT rearrangement in (b): eps >= sqrt(1-y^2)(pi-T)/(2K) consistent
print("done")
