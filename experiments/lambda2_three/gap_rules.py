# FLOATING POINT: which gap k to choose?  Minimise over b the min-slack of the gap chosen by a rule.
import numpy as np
from scipy.optimize import minimize
from gap_conditions import slacks, T, E, P
def normb(z): a=np.abs(z); return P*a/a.sum()
def val(b,k):
    s=slacks(b,k); return -1.0 if not np.isfinite(s).all() else s.min()
rules={'oracle':None,
 'argmax b_k':lambda b:int(np.argmax(b)),
 'argmax slack(1)':lambda b:int(np.argmax([b[k]-E(T(b,k))-E(T(b,k-2)) if min(T(b,k),T(b,k-2))>=P/3 else -9 for k in range(6)])),
}
rng=np.random.default_rng(8)
for name,r in rules.items():
    F=(lambda b:max(val(b,k) for k in range(6))) if r is None else (lambda b,r=r: val(b,r(b)))
    res=sorted(((F(b),b) for b in (normb(rng.random(6)**rng.choice([1,2,4,8])) for _ in range(20000))),key=lambda t:t[0])
    best=(9,None)
    for v,z in res[:8]:
        for _ in range(3):
            o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
        if o.fun<best[0]: best=(o.fun,normb(z))
    print('FLOATING POINT %-18s random min slack %.5f  NM min %.3e at b(deg)=%s'%(name,res[0][0],best[0],np.round(np.degrees(best[1]),3)))
