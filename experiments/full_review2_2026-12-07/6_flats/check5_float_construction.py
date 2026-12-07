# FLOATING POINT exploration (not a certificate): build P_s of Prop flats-constr for (d,j,M),
# compute the covering radius in B^d of ALL spanned j-flats by sampling, compare to theta_M.
import numpy as np, itertools
rng = np.random.default_rng(0)
def build(d, j, M, s, eta=0.1):
    m = d-j+1; nu = (M**(j+1)-1)/2
    G = list(itertools.product(range(M), repeat=m-1))
    c = [1/np.prod([l-lp for lp in range(j+1) if lp!=l]) for l in range(j+1)]
    t = [eta*np.array([l**e for e in range(1,j)],float) for l in range(j+1)]
    pts=set()
    for i in range(m):
        for l in range(j+1):
            for g in G:
                b = np.array([gh-nu for gh in g]+[nu]) if l==0 else np.array([M**l*gh for gh in g]+[0.0])
                a = np.roll(b, i)/c[l]
                pts.add(tuple(np.round(np.concatenate([t[l], s*a]),12)))
    return np.array(sorted(pts))
def covrad(P, j, d, X):
    best = np.full(len(X), np.inf)
    for F in itertools.combinations(range(len(P)), j+1):
        V = P[list(F)]; B = (V[1:]-V[0]).T
        if np.linalg.matrix_rank(B, tol=1e-12) < j: continue
        Qm,_ = np.linalg.qr(B)
        Y = X - V[0]; R = Y - (Y@Qm)@Qm.T
        best = np.minimum(best, np.linalg.norm(R,axis=1))
    return best.max()
for (d,j,M) in [(3,1,2),(2,1,3),(3,2,2)]:
    m=d-j+1; th = np.sqrt(m-1)/(M**(j+1)-1)
    Z = rng.normal(size=(20000,d)); X = Z/np.linalg.norm(Z,axis=1)[:,None]
    for s in [1e-2,1e-4]:
        P = build(d,j,M,s)
        assert np.all(np.linalg.norm(P,axis=1)<=1)
        print((d,j,M),"s=",s,"|P|=",len(P),"n_M=",m*(j+1)*M**(m-1),"sampled cov radius ~",round(covrad(P,j,d,X),4),"theta_M=",round(th,4))
