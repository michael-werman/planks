# FLOATING POINT: probe small triangles near a boundary point P whose side directions are near (-30,0,30) deg relative to
# the inward normal at P (degenerate equality configuration found by the B&B prototype).
import numpy as np
from scipy.optimize import minimize
from rho import rho
P0=np.array([0.0,-1.0])   # boundary point, inward normal = (0,1)
def tri(params):
    # params: eps scale, centre offset (s along tangent, h inward depth>=0 via abs), 3 direction perturbations, ...
    # build triangle from three lines through points near P0 with directions near 90-30,90,90+30 degrees
    s,h,d1,d2,d3,o1,o2,o3,eps=params
    eps=abs(eps)
    base=np.array([0,-1])+np.array([s,abs(h)])*eps
    dirs=np.radians(np.array([60+d1,90+d2,120+d3]))
    offs=np.array([o1,o2,o3])*eps
    L=[]
    for th,o in zip(dirs,offs):
        u=np.array([-np.sin(th),np.cos(th)]); c=u@base+o; L.append((u,c))
    V=[]
    for i,j in ((0,1),(1,2),(0,2)):
        A=np.array([L[i][0],L[j][0]]); b=np.array([L[i][1],L[j][1]]); V.append(np.linalg.solve(A,b))
    return np.array(V)
def F(p):
    V=tri(p)
    if np.max(np.hypot(V[:,0],V[:,1]))>1: return 1+np.max(np.hypot(V[:,0],V[:,1]))
    return rho(V)
rng=np.random.default_rng(0); best=(9,None)
for _ in range(3000):
    p=np.r_[rng.normal(size=2),rng.normal(size=3)*3,rng.normal(size=3),10**rng.uniform(-4,-1)]
    v=F(p)
    if v<best[0]: best=(v,p)
print('random best',best[0])
z=best[1]
for _ in range(10):
    o=minimize(F,z,method='Nelder-Mead',options=dict(xatol=1e-13,fatol=1e-15,maxiter=6000)); z=o.x
V=tri(z)
print('FLOATING POINT boundary-cluster probe: min rho found %.12f ; eps=%.3e ; vertices radii %s'%(o.fun,abs(z[-1]),np.hypot(V[:,0],V[:,1])))
print('vertices',V)
