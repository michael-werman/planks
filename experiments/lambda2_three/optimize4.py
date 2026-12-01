# FLOATING POINT exploration: minimise rho over 4 points in the closed unit disc; prints after every start (flush).
# Random starts (uniform / small cluster / on circle / perturbed square) + Nelder-Mead, points projected radially into B.
import numpy as np, sys, time
from scipy.optimize import minimize
from rho import rho
starts=int(sys.argv[1]); seed=int(sys.argv[2]); rng=np.random.default_rng(seed); n=4
h=1/np.sqrt(10+4*np.sqrt(2))
def proj(z): P=z.reshape(n,2); r=np.hypot(P[:,0],P[:,1]); return P/np.maximum(1,r)[:,None]
F=lambda z: rho(proj(z))
print('FLOATING POINT n=4, square value h=%.10f'%h,flush=True); best=9; t0=time.time()
for s in range(starts):
    r=np.sqrt(rng.random(n)); t=rng.random(n)*2*np.pi
    if s%4==1: r=r*rng.random()*0.3
    if s%4==2: r=np.ones(n)
    z=np.c_[r*np.cos(t),r*np.sin(t)].ravel()
    if s%4==3: z=(np.array([[h,h],[-h,h],[-h,-h],[h,-h]])+rng.normal(size=(4,2))*0.05).ravel()
    for k in range(2):
        o=minimize(F,z,method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-11,maxiter=3000,maxfev=6000,adaptive=True)); z=o.x
    P=proj(z); best=min(best,o.fun)
    print('start %3d rho=%.9f (best %.9f, best-h=%+.2e) radii %s %.0fs'%(s,o.fun,best,best-h,np.round(np.hypot(P[:,0],P[:,1]),4),time.time()-t0),flush=True)
