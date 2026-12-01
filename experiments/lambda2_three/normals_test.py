# FLOATING POINT: is the best of the six points +-u_i (unit normals of the side lines, on the circle) always >= 1/2?
import numpy as np
from scipy.optimize import minimize
from rho import lines_of, fmin
def best_normal(P):
    L=lines_of(P); C=np.array([s*u for u,c in L for s in (1,-1)]); return fmin(L,C).max()
n=3
def proj(z):
    P=z.reshape(n,2); r=np.hypot(P[:,0],P[:,1]); return P/np.maximum(1,r)[:,None]
rng=np.random.default_rng(4); res=[]
for s in range(20000):
    r=np.sqrt(rng.random(n)); t=rng.random(n)*2*np.pi
    if s%3==1: r=r*rng.random()*0.3
    if s%3==2: r=np.ones(n)
    P=np.c_[r*np.cos(t),r*np.sin(t)]; res.append((best_normal(P),P.ravel()))
res.sort(key=lambda t:t[0]); best=(9,None)
for v,z in res[:10]:
    for _ in range(3):
        o=minimize(lambda z:best_normal(proj(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=4000)); z=o.x
    if o.fun<best[0]: best=(o.fun,proj(z))
P=best[1]
print('FLOATING POINT best of six normals: sample min %.5f, NM min %.6f; radii %s angles %s'%(res[0][0],best[0],np.round(np.hypot(P[:,0],P[:,1]),4),np.round(np.degrees(np.arctan2(P[:,1],P[:,0]))%360,2)))
