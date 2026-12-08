# FLOATING POINT: rho(P_s) for the moment-curve clusters, compared with sin(G/2);
# affine independence of simplices; Lemma (ii) convergence; figure value rho(P_0.3) for d=3.
import numpy as np, itertools, math
rng=np.random.default_rng(0)
def pts(thetas,d,eta,s):
    P=[]
    for th in thetas:
        x=-1/math.tan(th)
        base=[eta*x**e for e in range(1,d-1)]
        z=s/(1j-x)
        P.append(base+[z.real,z.imag])
    return np.array(P)
def hyperplanes(P,d):
    H=[]
    for F in itertools.combinations(range(len(P)),d):
        Q=P[list(F)]; A=Q[1:]-Q[0]
        # normal = null vector of A
        u,sv,vt=np.linalg.svd(A); nrm=vt[-1]
        H.append((nrm,nrm@Q[0]))
    return H
def rho(P,d,M=200000):
    H=hyperplanes(P,d)
    X=rng.normal(size=(M,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    r=rng.random(M)**(1/d); r[:M//2]=1.0
    X=X*r[:,None]
    D=np.min(np.abs(np.stack([X@n-c for n,c in H])),axis=0)
    i=np.argmax(D); x=X[i]
    # local refinement by random search
    best=D[i]
    for step in [1e-2,1e-3,1e-4]:
        for _ in range(3000):
            y=x+step*rng.normal(size=d)
            if np.linalg.norm(y)>1: y/=np.linalg.norm(y)
            v=min(abs(y@n-c) for n,c in H)
            if v>best: best,x=v,y
    return best
for d in [2,3,4]:
    th=[(k-0.5)*math.pi/(d+1) for k in range(1,d+2)]
    xs=[-1/math.tan(t) for t in th]
    eta=0.99*math.sqrt(0.5)/max(math.sqrt(sum(x**(2*e) for e in range(1,d-1))) for x in xs) if d>2 else 1.0
    target=math.sin(math.pi/(2*(d+1)))
    for s in [0.3,0.05,0.005]:
        P=pts(th,d,eta,s)
        assert np.all(np.linalg.norm(P,axis=1)<=1)
        det=np.linalg.det(np.c_[P,np.ones(d+1)])
        dmax=max(abs(c) for n,c in hyperplanes(P,d))
        print(f"d={d} s={s}: rho~{rho(P,d):.5f} target {target:.5f} |det aff|={abs(det):.2e} max dist(0,H)={dmax:.2e}")
# figure: d=3, eta=1/4, s=0.3
th=[(k-0.5)*math.pi/4 for k in range(1,5)]
P=pts(th,3,0.25,0.3); print("figure d=3 eta=1/4 s=0.3 rho~",round(rho(P,3,400000),4),"norms",np.round(np.linalg.norm(P,axis=1),3))
# n=5, d=2, basis {0,1,2,4,7} of Z_9
N=9; th0=math.pi/(2*N); th=[math.pi*b/N+th0 for b in (0,1,2,4,7)]
for s in [0.01,0.001]:
    print("d=2 n=5 s",s,"rho~",round(rho(pts(th,2,1,s),2),5),"target",round(math.sin(math.pi/18),5))
# Lemma (ii): random j-flat clusters, sup |dist(x,M_s)-dist(x,L_w)| over |x|<=1
def dist_flat(X,base,B):
    Qm,_=np.linalg.qr(B); Y=X-base; return np.linalg.norm(Y-(Y@Qm)@Qm.T,axis=1)
for d,j in [(3,1),(3,2),(4,2),(5,3),(5,1)]:
    m=d-j+1
    t=rng.normal(size=(j+1,j-1)); a=rng.normal(size=(j+1,m))
    A=np.vstack([t.T,np.ones((1,j+1))])
    c=np.linalg.svd(A)[2][-1]; w=c@a
    X=rng.normal(size=(5000,d)); X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]
    Lb=np.zeros((d,j)); Lb[:j-1,:j-1]=np.eye(j-1); Lb[j-1:,j-1]=w
    out=[]
    for s in [1e-1,1e-2,1e-3]:
        y=np.c_[t,s*a]; B=(y[1:]-y[0]).T
        out.append(np.max(np.abs(dist_flat(X,y[0],B)-dist_flat(X,np.zeros(d),Lb))))
    print(f"(ii) d={d} j={j}: sup diff",["%.1e"%o for o in out])
