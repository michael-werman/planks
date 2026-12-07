# FLOATING POINT (mpmath, 50 digits) exploration of Prop B-random: for given d, compute the
# Step-1 parameters and test the hypotheses of Lemma B-random. N is taken as the real root of
# log C - x = log(1+2delta) + log(log 2 + x), x = log N (relative error ~1/N, negligible). Not a certificate.
import mpmath as mp
mp.mp.dps=50
def logbinom(n,k): return mp.loggamma(n+1)-mp.loggamma(k+1)-mp.loggamma(n-k+1)
for d in [55,100,300,1000,10**4,10**5,10**6]:
    L=mp.log(d); delta=1/L
    n0=int(mp.ceil(d**3*L**3))
    lC=logbinom(n0,d)
    x=mp.findroot(lambda x: lC-x-mp.log(1+2*delta)-mp.log(mp.log(2)+x), lC-mp.log(lC))
    mu=mp.e**(lC-x)
    h2=mu*d*d/(delta*(n0-d+1)); h3=2*mp.log(n0)<=x
    lprod=lC+mp.loggamma(d+1)-d*mp.log(n0)
    lb=mp.e**lprod/mu
    print(f"d={d}: n0={n0:.3e} mu/(d log d)={float(mu/(d*L)):.4f} hyp2 ratio(<=1 needed)={float(h2):.3f} hyp3={h3}  lower bound*2d log d={float(lb*2*d*L):.4f}")
