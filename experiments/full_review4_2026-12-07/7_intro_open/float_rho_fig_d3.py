# FLOATING POINT (evidence only): rho(P_s) for the d=3 figure, theta_k=(k-1/2)pi/4, eta=1/4.
import numpy as np, itertools
from scipy.optimize import minimize
def pts(s):
    P=[]
    for k in range(1,5):
        th=(k-0.5)*np.pi/4; x=-1/np.tan(th); z=s/(1j-x)
        P.append(np.array([0.25*x, z.real, z.imag]))
    return P
def rho(P):
    H=[]
    for F in itertools.combinations(P,3):
        n=np.cross(F[1]-F[0],F[2]-F[0]); n/=np.linalg.norm(n); H.append((n,n@F[0]))
    best=0
    for sg in itertools.product([1,-1],repeat=4):
        for x0 in np.random.default_rng(0).normal(size=(20,3)):
            x0=x0/np.linalg.norm(x0)*0.9
            cons=[{'type':'ineq','fun':lambda v:1-v[:3]@v[:3]}]+[
                {'type':'ineq','fun':(lambda v,n=n,m=m,s=s_: s*(n@v[:3]-m)-v[3])} for (n,m),s_ in zip(H,sg)]
            r=minimize(lambda v:-v[3],np.r_[x0,0],constraints=cons,method='SLSQP')
            if r.success: best=max(best,min(abs(n@r.x[:3]-m) for n,m in H))
    return best
for s in [0.3,0.1,0.01,1e-4]:
    P=pts(s); assert all(np.linalg.norm(p)<=1 for p in P)
    print("FLOAT s=",s,"rho~",rho(P))
print("FLOAT sin(pi/8)=",np.sin(np.pi/8))
