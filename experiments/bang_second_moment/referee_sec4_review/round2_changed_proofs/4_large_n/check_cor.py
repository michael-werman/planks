from fractions import Fraction as F
from math import comb, isqrt
for d in range(2,12):
    g=F(d-1,6*(2*d-1)); assert 1/g==6*(2+F(1,d-1)); assert g<F(1,12)
    if d>2: assert g>F(d-2,6*(2*d-3))
    # kappa via kappa-1/kappa=g: kappa^2-g kappa-1=0 ; disc=g^2+4
    for n in range(d+1,d+40):
        K=comb(n,d); th=F(n-d,n*(d-1)); assert th<F(1,d-1)
        assert K<=F(n**d,1)/__import__('math').factorial(d)
        if K<4: print("K<4 at d,n",d,n); continue
        c=(1-F(4,K**2)-F(16,K**3))*g; assert 0<c<g
        # x_K<2 iff c < 3/2
        assert c<F(3,2)
        # eps<2/K => 1-eps^2-2eps^3 > 1-4/K^2-16/K^3, check at eps=2/K boundary equals
        e=F(2,K); assert 1-e**2-2*e**3==1-F(4,K**2)-F(16,K**3)
# d=2: g=1/18, disc = 1/324+4 = 1297/324
assert F(1,18)**2+4==F(1297,324); assert F(1,12)**2+4==F(577,144)
assert isqrt(1297)==36 and 36**2<1297 and isqrt(577)==24 and 24**2<577
print("K=4 c:",(1-F(4,16)-F(16,64)))
print("ok")
