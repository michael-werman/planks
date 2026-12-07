# FLOATING-POINT exploration (not a certificate): Proposition flats-constr on small cases.
import numpy as np, itertools
from fractions import Fraction as Fr
rng=np.random.default_rng(0)
def build(d,j,M,s,eta=0.1):
    m=d-j+1; nu=(M**(j+1)-1)/2
    G=list(itertools.product(range(M),repeat=m-1))
    c=[1.0]*(j+1)
    for l in range(j+1):
        for lp in range(j+1):
            if lp!=l: c[l]/=(l-lp)
    t=[eta*np.array([l**k for k in range(1,j)],float) for l in range(j+1)]
    B=[[np.array([g-nu for g in gg]+[nu]) for gg in G]]+[[np.array([M**l*g for g in gg]+[0.0]) for gg in G] for l in range(1,j+1)]
    pts=[]; groups={}
    for i in range(m):
        for l in range(j+1):
            groups[(i,l)]=[]
            for b in B[l]:
                p=np.concatenate([t[l], s*np.roll(b,i)/c[l]])
                groups[(i,l)].append(len(pts)); pts.append(p)
    return np.array(pts),groups,m,nu
def dist_to_flat(X,pts):
    p0=pts[0]; V=(pts[1:]-p0).T
    Qm,_=np.linalg.qr(V)
    Y=X-p0; return np.linalg.norm(Y-(Y@Qm)@Qm.T,axis=1)
def sphere(n,d):
    Z=rng.normal(size=(n,d)); return Z/np.linalg.norm(Z,axis=1,keepdims=True)
for (d,j,M) in [(3,1,2),(3,2,2),(4,2,2),(2,1,2),(4,1,2)]:
    m=d-j+1; theta=np.sqrt(m-1)/(M**(j+1)-1)
    # phi_* from limiting directions w_T = S^i(xi,nu)
    nu=(M**(j+1)-1)/2; X=[k-nu for k in range(M**(j+1))]
    W=np.array([np.roll(np.array(list(xi)+[nu]),i) for i in range(m) for xi in itertools.product(X,repeat=m-1)])
    W/=np.linalg.norm(W,axis=1,keepdims=True)
    V=sphere(200000,m); sinmin=np.sqrt(np.maximum(0,1-np.max(np.abs(V@W.T),axis=1)**2))
    # covering radius of ball by all spanned j-flats, small s
    s=1e-4; pts,groups,_,_=build(d,j,M,s)
    U=np.unique(np.round(pts,14),axis=0)
    Xs=np.concatenate([sphere(20000,d),sphere(5000,d)*rng.random((5000,1))**(1/d)])
    best=np.full(len(Xs),np.inf); cnt=0
    for comb in itertools.combinations(range(len(U)),j+1):
        P=U[list(comb)]
        if np.linalg.matrix_rank(P[1:]-P[0],tol=1e-12)<j: continue
        best=np.minimum(best,dist_to_flat(Xs,P)); cnt+=1
    print(f"d={d} j={j} M={M}: n_M={m*(j+1)*M**(m-1)} distinct={len(U)} flats={cnt} theta_M={theta:.4f} sin phi*~{sinmin.max():.4f} rho(P_s,s=1e-4)~{best.max():.4f} all|p|<=1:{np.all(np.linalg.norm(pts,axis=1)<=1)}")
