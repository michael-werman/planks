# FLOATING POINT: more selection rules for the gap k (exact gap criterion of gap_conditions.py).
import numpy as np
from scipy.optimize import minimize
from gap_conditions import slacks, T, E, P
def normb(z): a=np.abs(z); return P*a/a.sum()
def val(b,k):
    s=slacks(b,k); return -1.0 if not np.isfinite(s).all() else s.min()
def alpha(b,k): return b[k%6]+b[(k+3)%6]
def rho(b,j):
    c=np.cos(T(b,j)); return np.arccos(0.5+c) if 0.5+c<=1 else -9
rules={
 'largest angle, better of k,k+3':lambda b:max(val(b,k) for k in [int(np.argmax([alpha(b,k) for k in range(3)]))+s for s in (0,3)]),
 'c=argmax T_c, gap c+1':lambda b:val(b,int(np.argmax([T(b,j) for j in range(6)]))+1),
 'argmax rho_{k-2}+rho_k+alpha_k':lambda b:val(b,int(np.argmax([rho(b,k-2)+rho(b,k)+alpha(b,k) for k in range(6)]))),
 'argmax min(three cap conditions)':lambda b:val(b,int(np.argmax([min(rho(b,k-2)+rho(b,k)+alpha(b,k)-P, rho(b,k-2)+rho(b,k-1)-alpha(b,k-2), rho(b,k-1)+rho(b,k)-alpha(b,k-1)) for k in range(6)]))),
}
rng=np.random.default_rng(9)
for name,F in rules.items():
    res=sorted(((F(b),b) for b in (normb(rng.random(6)**rng.choice([1,2,4,8])) for _ in range(20000))),key=lambda t:t[0])
    best=(9,None)
    for v,z in res[:8]:
        for _ in range(3):
            o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
        if o.fun<best[0]: best=(o.fun,normb(z))
    print('FLOATING POINT %-34s random min %.5f  NM min %.3e at b(deg)=%s'%(name,res[0][0],best[0],np.round(np.degrees(best[1]),3)))
