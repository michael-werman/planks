# Lemma B-random (App. B) inequalities and Prop B-random parameters.
from math import comb, log, exp, ceil, prod
from fractions import Fraction as F
# (1) FLOATING POINT: (1+2δ)(1-δ/2 e^{2δ}) >= 1 on (0,1/4]; also with ordered-pair Delta convention (1-δ e^{2δ})
mn=min((1+2*t)*(1-t/2*exp(2*t)) for t in [k/10**5 for k in range(1,25001)])
print("min unordered-convention factor on (0,1/4]:",mn)
print("ordered-convention factor at δ=1/4:",(1.5)*(1-0.25*exp(0.5)), " fails above δ≈",
      max(k/10**4 for k in range(1,2501) if (1+2*k/1e4)*(1-k/1e4*exp(2*k/1e4))>=1))
print("e^{1/2}<1.65:",exp(0.5))
# (2) EXACT: binom ratio bound and neighbour count bound
for n0 in range(6,60):
    for d in range(3,n0//2+1):
        lhs=comb(n0,d)-comb(n0-d,d)-1
        assert F(lhs) <= F(comb(n0,d)*d*d, n0-d+1)
        assert F(comb(n0-d,d),comb(n0,d)) >= (1-F(d,n0-d+1))**d >= 1-F(d*d,n0-d+1)
print("neighbour bound exact ok for 6<=n0<60, 3<=d<=n0/2")
# (3) FLOATING POINT (logs; binomials exact): Prop B-random parameters
def largestN(B,c):
    lo,hi=1,B
    while lo<hi:
        mid=(lo+hi+1)//2
        if log(B)-log(mid) >= log(c*log(2*mid)): lo=mid
        else: hi=mid-1
    return lo
for d in [55,100,300,1000,3000]:
    L=log(d); delta=1/L; n0=ceil(d**3*L**3); B=comb(n0,d)
    N=largestN(B,1+2*delta); mu=float(F(B,N))
    h2=mu*d*d<=delta*(n0-d+1); h3=n0*n0<=N
    from math import factorial
    sig=F(N*factorial(d), n0**d)
    print(f"d={d} n0={n0} mu={mu:.1f} mu/(d log d)={mu/(d*L):.3f} hyp2={h2} hyp3={h3} "
          f"sigma*d!*2dlogd={float(sig)*2*d*L:.4f} mu*d^2/delta/(n0-d+1)={mu*d*d/delta/(n0-d+1):.3f}")
