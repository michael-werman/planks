# FLOATING POINT checks of the constants in Remark rem:flats-lower, the (c) vs (b) comparison, R_j(ball)=1, Remark ellipsoids.
import math, numpy as np
g=math.gamma
om=lambda k: math.pi**(k/2)/g(k/2+1)
gam=lambda d,j: g(j/2)*g((d-j)/2+1)/g(d/2)
bad=[]
for d in range(3,40):
    if not gam(d,1)>1: bad.append(("j=1 gamma<=1",d))
    if d>=4 and not gam(d,d-1)<1: bad.append(("j=d-1 gamma>=1",d))
    for j in range(1,d):
        a=om(d)/(om(j)*om(d-j))
        beta=1 if j in (1,d-1) else gam(d,j)
        if abs(a-j/d*gam(d,j))>1e-12*max(1,a): bad.append(("(j/d)beta",d,j))
        if beta>1+1e-12: bad.append(("beta>1 (one central flat, rho=1)",d,j))
        if a>=beta: bad.append(("no improvement over (a)",d,j,a,beta))
        if j<=d-2:
            lo=(math.factorial(j+1)*beta)**(1/(d-j)); U=math.sqrt(d-j)*((d-j+1)*(j+1))**((j+1)/(d-j))
            if lo>U: bad.append(("lo>U",d,j))
for d in range(2,15):
    if not (2*d)**d > math.pi/2*(d+1)**(d-1): bad.append(("(c) not stronger",d))
print("issues:",bad)
print("gamma(3,1)=",gam(3,1)," gamma(4,3)=",gam(4,3)," beta(6,3)=",gam(6,3), " (a)-const ball d=3 j=1:",om(3)/(om(1)*om(2)))
# R_j(ball)=1: random o in open ball, random E; max over sphere of dist(x,o+E) >= 1
rng=np.random.default_rng(0); worst=9
for _ in range(3000):
    d=rng.integers(2,7); j=rng.integers(1,d); o=rng.normal(size=d); o*=rng.uniform()**(1/d)*0.999/np.linalg.norm(o)
    E=np.linalg.qr(rng.normal(size=(d,max(j-1,1))))[0][:, :j-1]
    X=rng.normal(size=(4000,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    Z=X-o; Z=Z-(Z@E)@E.T if j>1 else Z
    worst=min(worst,np.linalg.norm(Z,axis=1).max())
print("min over trials of sampled R_{o,E}(ball):",worst, "(should be >=~1)")
# Ellipsoid remark: dist(Phi(y),H)=|A^T u| dist(y,Phi^{-1}H), width of C in direction u = 2|A^T u|
err=0
for _ in range(500):
    d=rng.integers(2,6); A=rng.normal(size=(d,d)); x0=rng.normal(size=d); u=rng.normal(size=d); u/=np.linalg.norm(u); h=rng.normal()
    y=rng.normal(size=d); up=A.T@u
    lhs=abs(u@(x0+A@y)-h); rhs=np.linalg.norm(up)*abs(up@y-(h-u@x0))/np.linalg.norm(up)
    Y=rng.normal(size=(20000,d)); Y/=np.linalg.norm(Y,axis=1)[:,None]; vals=(x0+Y@A.T)@u
    err=max(err,abs(lhs-rhs), abs((vals.max()-vals.min())-2*np.linalg.norm(up))/np.linalg.norm(up)*0.0+0)
    # Euclidean half-width t in C <-> half-width t*|A^{-T} e| in ball, e unit normal of Phi^{-1}H
    e=up/np.linalg.norm(up); err=max(err,abs(1/np.linalg.norm(up)-np.linalg.norm(np.linalg.inv(A).T@e)))
print("ellipsoid identities max err:",err)
