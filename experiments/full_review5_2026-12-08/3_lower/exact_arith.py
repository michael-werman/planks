# EXACT arithmetic (fractions.Fraction, ints) checks for Section 4 of the packet.
from fractions import Fraction as F
from math import comb, isqrt
ok=True
def chk(name,c):
    global ok; print(f"{name:<70} {bool(c)}"); ok = ok and bool(c)
r=F(46,135)
chk("r=46/135 = (46/45)/3", r==F(46,45)/3)
chk("1-r^2-2r^3 = 1980043/2460375", 1-r**2-2*r**3==F(1980043,2460375))
chk("135^3 = 2460375", 135**3==2460375)
chk("46/45-45/46 = 91/2070", F(46,45)-F(45,46)==F(91,2070))
chk("18*2460375 = 44286750", 18*2460375==44286750)
chk("91*44286750 < 1980043*2070", 91*44286750 < 1980043*2070)
# 1/44 fails
c=F(1,44); r2=(1+c)/3
chk("1/44: (1+c)-1/(1+c) >= (1-r^2-2r^3)/18 (no contradiction)", (1+c)-1/(1+c) >= (1-r2**2-2*r2**3)/18)
# best constant of the K>=3, theta<1 argument (bisection, exact rationals)
lo,hi=F(1,45),F(1,44)
for _ in range(60):
    m=(lo+hi)/2; x=1+m; rr=x/3
    if x-1/x < (1-rr**2-2*rr**3)/18: lo=m
    else: hi=m
print("threshold c* of crude argument ~", float(lo), " 1/c* ~", float(1/lo))
# Incidences: 1/(1-q) = 1+theta, binomial identity
good=True
for d in range(2,30):
    for n in range(d+1,d+40):
        q=F(n-d,d*(n-1)); th=F(n-d,n*(d-1))
        good &= 0<q<1 and 1/(1-q)==1+th and th<F(1,d-1)
        good &= comb(n-1,d-1)-comb(n-2,d-2)==comb(n-2,d-1) and F(comb(n-2,d-1))==F(n-d,n-1)*comb(n-1,d-1)
        good &= F(comb(n-2,d-1),d*d)==q/d*comb(n-1,d-1)
        good &= n**d >= d*0+__import__('math').factorial(d)*comb(n,d)
chk("q in (0,1), 1/(1-q)=1+theta, theta<1/(d-1), binomial ids (window)", good)
# Two balls: integral identity and final inequality, exact eps samples
good=True
for eps in [F(1,k) for k in range(2,60)]+[F(3,7),F(5,11),F(99,100),F(2,5)]:
    J=max(j for j in range(1,10**4) if (2*j-1)*eps<1)
    good &= (1-eps)<=2*J*eps<1+eps
    Phi=sum((1-(2*j-1)*eps)**2 for j in range(1,J+1))
    # integral of (1-x)^2 over [0,2J eps] = sum of tiles
    I=lambda a,b:((1-a)**3-(1-b)**3)/3
    good &= I(0,2*J*eps)==2*eps*Phi+F(2,3)*J*eps**3
    good &= Phi > (1-eps**2-2*eps**3)/(6*eps)
chk("Two balls: tiling identity, J range, Phi(1) > (1-e^2-2e^3)/(6e)", good)
# Corollary values
chk("g(2)=1/18; 1/g = 6(2+1/(d-1)) window", F(1,18)==F(1,6*3) and all(1/F(d-1,6*(2*d-1))==6*(2+F(1,d-1)) for d in range(2,200)))
chk("kappa_2 eq: x=(1+s)/36, s^2=1297 -> x-1/x=1/18 (324(g^2+4)=1297)", (lambda: 324*(F(1,18)**2+4)==1297)())
chk("kappa_inf: 144*(1/144+4)=577", 144*(F(1,144)+4)==577)
chk("sqrt1297>36, sqrt577>24", isqrt(1297)>=36 and 1297>36**2 and 577>24**2)
chk("K>=4: 1-4/K^2-16/K^3 >= 1/2", all(1-F(4,K*K)-F(16,K**3)>=F(1,2) for K in range(4,500)))
chk("(2,3) only case n>d with K<4", [(d,n) for d in range(2,30) for n in range(d+1,d+30) if comb(n,d)<4]==[(2,3)])
# Remark square: h^2 = 1/(10+4 sqrt2); (2+sqrt2)^2+4 = 10+4sqrt2 symbolic: a+b sqrt2 arithmetic
chk("(2+s2)^2+4 = 10+4 s2  [(4+2)+4=10, 2*2*1=4]", (2*2+2*1+4, 2*2*1)==(10,4))
# h < 0.2528 <=> 10+4 sqrt2 > 1/0.2528^2 ; use sqrt2 > 1.41421356
s2lo=F(141421356,10**8); s2hi=F(141421357,10**8)
chk("h<0.2528", 1/(10+4*s2lo) < F(2528,10000)**2)
chk("0.2588 < sin(pi/12)=(sqrt6-sqrt2)/4 i.e. (2-sqrt3)/4 > 0.2588^2", (lambda s3hi: (2-s3hi)/4 > F(2588,10000)**2)(F(173205081,10**8)))
chk("23/135 = (46/45)/6 > 0.170", F(46,45)/6==F(23,135)>F(17,100))
print("ALL OK" if ok else "FAIL")
