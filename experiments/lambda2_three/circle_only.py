# FLOATING POINT exploration: is there always a point of the unit CIRCLE at distance >= 1/2 from the three side lines?
# rho_circ(P) = max_{|x|=1} min_i dist(x,L_i), candidates (b),(c) of rho.py only. Minimised by random starts + NM.
import numpy as np, time
from scipy.optimize import minimize
from rho import lines_of, fmin, candidates
def rho_circ(P):
    L=lines_of(P); C=candidates(L); C=C[np.abs(np.hypot(C[:,0],C[:,1])-1)<1e-9]
    return fmin(L,C).max()
rng=np.random.default_rng(5); n=3
def proj(z):
    P=z.reshape(n,2); r=np.hypot(P[:,0],P[:,1]); return P/np.maximum(1,r)[:,None]
F=lambda z: rho_circ(proj(z))
t0=time.time(); res=[]
for s in range(150):
    r=np.sqrt(rng.random(n)); t=rng.random(n)*2*np.pi
    if s%3==1: r=r*rng.random()*0.3
    if s%3==2: r=np.ones(n)
    z=np.c_[r*np.cos(t),r*np.sin(t)].ravel()
    for k in range(3):
        o=minimize(F,z,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=4000,adaptive=True)); z=o.x
    res.append((o.fun,proj(o.x)))
res.sort(key=lambda a:a[0])
print('FLOATING POINT circle-only: %.1fs, best %.10f'%(time.time()-t0,res[0][0]))
for v,P in res[:8]:
    print('%.9f radii %s angles %s'%(v,np.round(np.hypot(P[:,0],P[:,1]),5),np.round(np.sort(np.degrees(np.arctan2(P[:,1],P[:,0]))%360),3)))
