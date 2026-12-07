# FLOATING-POINT exploration only (not a certificate): rho(P_s) for Lemma B-moment / Cor. simplex.
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def pts(thetas,d,s,eta):
    out=[]
    for th in thetas:
        x=-1/math.tan(th); a=1/(1j-x)
        out.append([eta*x**e for e in range(1,d-1)]+[s*a.real,s*a.imag])
    return np.array(out)
def rho_est(P,d,M=400000):
    # sample sphere (max of min dist over ball is attained... sample ball + sphere)
    Z=rng.normal(size=(M,d)); Z/=np.linalg.norm(Z,axis=1)[:,None]
    r=rng.random(M)**(1/d); X=np.vstack([Z,Z*r[:,None]])
    best=np.full(len(X),np.inf)
    for F in itertools.combinations(range(len(P)),d):
        Q=P[list(F)]; A=np.hstack([Q,np.ones((d,1))])
        nv=np.linalg.svd(A)[2][-1]; nrm=np.linalg.norm(nv[:d])
        best=np.minimum(best,np.abs(X@nv[:d]+nv[d])/nrm)
    return best.max()
for d in [2,3]:
    n=d+1; th=[(k-0.5)*math.pi/(d+1) for k in range(1,n+1)]
    xs=[-1/math.tan(t) for t in th]; eta=0.5/max(1e-9,max(np.linalg.norm([x**e for e in range(1,d-1)]) for x in xs)) if d>2 else 1
    for s in [0.5,0.1,0.01,0.001]:
        print("d",d,"s",s,"rho~",round(rho_est(pts(th,d,s,eta),d),4),"target",round(math.sin(math.pi/(2*(d+1))),4))
# Construction thm d=2 n=4, N=6, A=(0,1,2,4)
N=6; A=[0,1,2,4]; th=[math.pi*b/N+math.pi/(2*N) for b in A]
for s in [0.1,0.001]:
    print("d2 n4 s",s,"rho~",round(rho_est(pts(th,2,s,1),2),4),"target",round(math.sin(math.pi/(2*N)),4))
