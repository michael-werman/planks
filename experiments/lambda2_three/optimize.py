# FLOATING POINT exploration: minimise rho over n points in the closed unit disc (n=3 default, n=4 with arg).
# Random starts + Nelder-Mead on the 2n coordinates, points projected radially into the disc.
import numpy as np, sys, time
from scipy.optimize import minimize
from rho import rho
n=int(sys.argv[1]) if len(sys.argv)>1 else 3
starts=int(sys.argv[2]) if len(sys.argv)>2 else 400
seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
rng=np.random.default_rng(seed)
def proj(z):
    P=z.reshape(n,2); r=np.hypot(P[:,0],P[:,1]); return P/np.maximum(1,r)[:,None]
def F(z): return rho(proj(z))
res=[]; t0=time.time()
for s in range(starts):
    r=np.sqrt(rng.random(n)); t=rng.random(n)*2*np.pi
    if s%3==1: r=r*rng.random()*0.3      # small clusters
    if s%3==2: r=np.ones(n)               # on the circle
    z=np.c_[r*np.cos(t),r*np.sin(t)].ravel()
    best=None
    for k in range(4):
        o=minimize(F,z,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=4000,maxfev=8000,adaptive=True))
        z=o.x+(rng.normal(size=2*n)*1e-3 if k<3 else 0)
        if best is None or o.fun<best[0]: best=(o.fun,o.x.copy())
    P=proj(best[1]); res.append((best[0],P))
res.sort(key=lambda a:a[0])
print('FLOATING POINT. n=%d, %d starts, seed %d, %.1fs'%(n,starts,seed,time.time()-t0))
vals=np.array([a[0] for a in res])
print('best rho %.10f ; quantiles 1%%,10%%,50%%: %s'%(vals[0],np.round(np.quantile(vals,[.01,.1,.5]),6)))
print('number of runs with rho < 0.5-1e-9:',(vals<0.5-1e-9).sum())
for v,P in res[:12]:
    r=np.hypot(P[:,0],P[:,1]); ang=np.degrees(np.arctan2(P[:,1],P[:,0]))
    print('rho=%.9f radii=%s angles=%s'%(v,np.round(r,5),np.round(np.sort(ang%360),3)))
np.save('opt_n%d_seed%d.npy'%(n,seed),np.array([np.r_[v,P.ravel()] for v,P in res]))
