# FLOATING POINT: are conditions (3),(8) implied by feasibility + (1)?  Search for violations.
import numpy as np
from scipy.optimize import minimize
from gap_conditions import slacks, T, P
def normb(z): a=np.abs(z); return P*a/a.sum()
def G(b,k=0):
    if min(T(b,k),T(b,k-1),T(b,k-2))<P/3: return 1.0
    s=slacks(b,k)
    if s[0]<0: return 1.0
    return min(s[1],s[2])
rng=np.random.default_rng(1)
res=sorted(((G(b),b) for b in (normb(rng.random(6)**rng.choice([1,2,4])) for _ in range(100000))),key=lambda t:t[0])
best=(9,None)
for v,z in res[:10]:
    for _ in range(3):
        o=minimize(lambda z:G(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
    if o.fun<best[0]: best=(o.fun,normb(z))
print('FLOATING POINT: min of min(slack3,slack8) given feasibility and slack1>=0: sample %.5f, NM %.4e at b(deg) %s'%(res[0][0],best[0],np.round(np.degrees(best[1]),3)))
