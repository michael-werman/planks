# FLOATING POINT: in case B (all b_j < pi/3) does "largest triangle angle alpha_k = b_k+b_{k+3}, better of gaps k, k+3" work?
import numpy as np
from scipy.optimize import minimize
from gap_conditions import slacks, P
def gapval(b,k):
    s=slacks(b,k); return -1.0 if not np.isfinite(s).all() else s.min()
def F(b):
    if b.max()>=P/3: return 1.0
    k=int(np.argmax([b[k]+b[k+3] for k in range(3)])); return max(gapval(b,k),gapval(b,k+3))
def normb(z): a=np.abs(z); return P*a/a.sum()
rng=np.random.default_rng(5); S=[]
while len(S)<40000:
    a=rng.random(6)**rng.choice([1,2,4]); b=P*a/a.sum()
    if b.max()<P/3: S.append(b)
res=sorted(((F(b),b) for b in S),key=lambda t:t[0])
best=(9,None)
for v,z in res[:10]:
    for _ in range(3):
        o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
    if o.fun<best[0]: best=(o.fun,normb(z))
print('FLOATING POINT case B, largest angle better-of-two: sample min %.5f, NM min %.3e at b(deg) %s'%(res[0][0],best[0],np.round(np.degrees(best[1]),3)))
