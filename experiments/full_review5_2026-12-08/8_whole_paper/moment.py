import numpy as np, itertools
from math import pi,sin
def pts(th,d,s,eta):
    x=-1/np.tan(th); P=[]
    for xk in x:
        z=s/(1j-xk); P.append(np.r_[eta*np.array([xk**e for e in range(1,d-1)]),z.real,z.imag])
    return np.array(P)
def rho(P,d,samples=200000,seed=0):
    rng=np.random.default_rng(seed); X=rng.normal(size=(samples,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    D=[]
    for F in itertools.combinations(range(len(P)),d):
        Q=P[list(F)]; A=Q[1:]-Q[0]; u=np.linalg.svd(A)[2][-1]; m=u@Q[0]; D.append(np.abs(X@u-m))
    return np.min(D,axis=0).max()
d=3; th=(np.arange(1,5)-.5)*pi/4
for s in [0.3,1e-3]:
    P=pts(th,d,s,0.25); print(s,np.abs(P).max(),np.linalg.norm(P,axis=1).max(),rho(P,d))
print(sin(pi/8))
d=2; th=np.array([0,1,2,4,7])*pi/9+0.01
print("d2 n5",rho(pts(th,2,1e-4,1),2,400000),sin(pi/18))
