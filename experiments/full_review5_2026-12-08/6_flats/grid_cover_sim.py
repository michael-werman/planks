# FLOATING POINT: build P_s of Prop flats-constr, compute (i) sin(phi_*) over transversal directions w_T,
# (ii) covering radius in the unit ball of all spanned j-flats of P_s (sampled, lower estimate), vs theta_M.
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def build(d,j,M,s):
    m=d-j+1; nu=(M**(j+1)-1)/2
    G=np.array(list(itertools.product(range(M),repeat=m-1)),float)
    B=[np.hstack([G-nu,np.full((len(G),1),nu)])]+[np.hstack([M**l*G,np.zeros((len(G),1))]) for l in range(1,j+1)]
    c=[1/np.prod([l-lp for lp in range(j+1) if lp!=l]) for l in range(j+1)]
    eta=0.5/max(1,np.linalg.norm([j**r for r in range(1,j)])) if j>1 else 1
    t=[eta*np.array([l**r for r in range(1,j)],float) for l in range(j+1)]
    pts=[];W=[]
    for i in range(m):
        for l in range(j+1):
            for b in B[l]:
                pts.append(np.concatenate([t[l],s*np.roll(b,i)/c[l]]))
        for combo in itertools.product(*B):
            W.append(np.roll(sum(combo),i))
    P=np.unique(np.round(np.array(pts),14),axis=0)
    return P,np.array(W),m,nu
def sinphi(W,m,K=200000):
    V=rng.normal(size=(K,m)); V/=np.linalg.norm(V,axis=1)[:,None]
    Wn=W/np.linalg.norm(W,axis=1)[:,None]
    best=np.zeros(K)
    for a in range(0,len(Wn),500):
        best=np.maximum(best,np.abs(V@Wn[a:a+500].T).max(1))
    return math.sqrt(max(0,1-best.min()**2))
def cover(P,j,d,K=20000):
    flats=[]
    for S in itertools.combinations(range(len(P)),j+1):
        Y=P[list(S)]; D=(Y[1:]-Y[0]).T
        if np.linalg.matrix_rank(D,tol=1e-12)<j: continue
        Qm,_=np.linalg.qr(D); flats.append((Y[0],Qm))
    X=rng.normal(size=(K,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    X=np.vstack([X,X*rng.uniform(0,1,(K,1))**(1/d)])
    best=np.full(len(X),np.inf)
    for y0,Qm in flats:
        Z=X-y0; Z=Z-(Z@Qm)@Qm.T; best=np.minimum(best,np.linalg.norm(Z,axis=1))
    return best.max(),len(flats)
for d,j,M in [(2,1,2),(3,2,2),(3,1,2),(4,2,2),(4,1,2)]:
    m=d-j+1; th=math.sqrt(m-1)/(M**(j+1)-1)
    P,W,m,nu=build(d,j,M,1e-4)
    assert np.all(np.linalg.norm(P,axis=1)<=1)
    sp=sinphi(W,m)
    r,nf=cover(P,j,d) if math.comb(len(P),j+1)<80000 else (float('nan'),0)
    print(f"d={d} j={j} M={M}: |P_s|={len(P)} n_M={m*(j+1)*M**(m-1)} theta_M={th:.4f} sin(phi*)~{sp:.4f} rho_ball(P_s), s=1e-4 ~{r:.4f} (#flats {nf})")
