# FLOATING POINT: rho(P_s) for Lemma B-moment, d=3, theta_k=(k-1/2)pi/4, eta=1/4
import math, itertools, numpy as np
from scipy.optimize import minimize
def pts(s,eta=0.25):
    out=[]
    for k in range(1,5):
        t=(k-0.5)*math.pi/4; x=-1/math.tan(t); z=s/(1j-x)
        out.append(np.array([eta*x,z.real,z.imag]))
    return out
def planes(P):
    H=[]
    for F in itertools.combinations(P,3):
        n=np.cross(F[1]-F[0],F[2]-F[0]); n/=np.linalg.norm(n); H.append((n,n@F[0]))
    return H
def rho(P,N=300000):
    H=planes(P); U=np.array([h[0] for h in H]); m=np.array([h[1] for h in H])
    x=np.random.randn(N,3); x/=np.linalg.norm(x,axis=1)[:,None]; x*=np.random.rand(N,1)**(1/3)
    x=np.vstack([x, np.random.randn(N,3)]); x[N:]/=np.linalg.norm(x[N:],axis=1)[:,None]
    f=np.abs(x@U.T-m).min(1); best=x[np.argsort(-f)[:30]]
    val=f.max()
    for x0 in best:  # local refine with penalty on ball
        g=lambda y: -np.abs(U@y-m).min()+1e3*max(0,y@y-1)**2
        r=minimize(g,x0,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':4000})
        y=r.x/ max(1,np.linalg.norm(r.x)); val=max(val,np.abs(U@y-m).min())
    return val
for s in (0.3,0.1,0.01,1e-4):
    P=pts(s); print(s,[round(float(np.linalg.norm(p)),3) for p in P],rho(P))
print('sin pi/8',math.sin(math.pi/8))
