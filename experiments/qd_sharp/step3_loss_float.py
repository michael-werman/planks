# FLOATING POINT exploration: how lossy is Step 3 of Theorem A (Paper I)?
# barG(s) = E[r^{-1} U 1{|s|<r}], U = (s a/r^2 - m0)^2 + (1 - s^2/r^2) beta b^2/(2 r^2), r^2 = a^2 + beta b^2,
# beta ~ Beta(1,k), k=(d-3)/2.  G(s) = (s a - m0)^2 + (1-s^2) b^2/2.  kappa = 1-a.
import numpy as np
from math import gamma, sqrt, pi
def nodes(k, N=4000):
    # beta = 1-(1-u)^(1/k) maps u~U(0,1) to Beta(1,k): use midpoint in u
    u=(np.arange(N)+0.5)/N
    return 1-(1-u)**(1.0/k)
def C(d): return sqrt(pi)*gamma((d-1)/2)/gamma((d-2)/2)
def true_err(d,a,m0,ns=401):
    k=(d-3)/2; be=nodes(k); b2=1-a*a; r=np.sqrt(a*a+be*b2)
    best=-1e9
    for s in np.linspace(-0.999,0.999,ns):
        ind=np.abs(s)<r
        U=(s*a/r**2-m0)**2+(1-s*s/r**2)*be*b2/(2*r**2)
        Gb=np.mean(np.where(ind,U/r,0.0))
        G=(s*a-m0)**2+(1-s*s)*b2/2
        best=max(best,Gb-G)
    return best
def comb_err(d,a,m0):
    # proposed provable bound: E[ a(1-r^2)(a/r+a+2m0)/r + (1/r-1)((a/r+m0)^2+(1-a^2/r^2)/2) ]
    k=(d-3)/2; be=nodes(k); b2=1-a*a; r=np.sqrt(a*a+be*b2)
    return np.mean(a*(1-r*r)*(a/r+a+2*m0)/r+(1/r-1)*((a/r+m0)**2+(1-a*a/(r*r))/2))
for d in (4,5,6,8,12,20):
    A=(3*d-1)/(d-1); Ab=2/(d-1); Cd=C(d)
    for m0 in (0.0,0.3,0.6,1.0):
        aa=np.linspace(0.0,0.999,60)
        t=max(true_err(d,a,m0)/(1-a) for a in aa[::3])
        c=max(comb_err(d,a,m0)/(1-a) for a in aa)
        old=(1+m0)**2*(Cd-1)+4*(1+m0)*(1-Ab)
        print(f"d={d:2d} m0={m0:.1f}  old={old:7.3f}  combined={c:7.3f}  true_sup~{t:7.3f}")
