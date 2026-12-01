# FLOATING POINT: k concurrent lines in the unit disc through a point at distance q from the centre.
# rho = max over the disc of min_i dist(x, line_i); minimise over the k directions.
# These configurations are limits of d-simplices with vertices in B^d, d = k-1 (facet normals in a 2-plane E,
# tiny simplex at a point P; if P is in E the 2D picture is the disc section through P... see NOTES.md Section 4).
import numpy as np, sys
from scipy.optimize import minimize
P=np.pi
def rho(betas,q,n=1441):
    # point C=(0,-q); lines through C with direction angles betas; x on the circle suffices? no: use disc grid + circle
    th=np.linspace(0,2*P,n,endpoint=False)
    X=np.stack([np.cos(th),np.sin(th)],1)
    r=np.linspace(0,1,121)[:,None,None]*X[None]
    pts=np.concatenate([X,r.reshape(-1,2)])
    C=np.array([0,-q]); d=pts-C
    nrm=np.stack([-np.sin(betas),np.cos(betas)],1)
    D=np.abs(d@nrm.T).min(1)
    return D.max()
def rho_circle_boundary(betas,n=20001):
    # q=1: lines through P=(0,-1); x on circle at angle phi from inward normal: dist = 2cos(phi)|sin(phi-beta)|
    ph=np.linspace(-P/2,P/2,n)
    return (2*np.cos(ph)[:,None]*np.abs(np.sin(ph[:,None]-np.asarray(betas)[None]))).min(1).max()
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for k in (3,4,5,6,8):
        target=np.sin(P/(2*k)); best=(9,None)
        for s in range(60):
            b0=np.sort(rng.uniform(-P/2,P/2,k))
            o=minimize(lambda b:rho_circle_boundary(b,4001),b0,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=20000))
            v=rho_circle_boundary(o.x)
            if v<best[0]: best=(v,np.sort((o.x+P/2)%P-P/2))
        print('FLOATING POINT k=%d lines through a BOUNDARY point: min rho %.6f  vs sin(pi/2k)=%.6f  dirs(deg from normal)=%s'%(k,best[0],target,np.round(np.degrees(best[1]),2)))
