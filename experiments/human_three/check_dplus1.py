# FLOATING POINT sanity checks for Section 6 of NOTES.md (d+1 points), by sampling (lower bounds for rho only).
# (a) simplices with a vertex at the centre: max over sampled sphere points of min_i dist >= sin(pi/(2(d+1))) ?
# (b) homothets of the regular simplex inside B^d: max over sampled ball points of min_i dist >= sin(pi/(2(d+1))) ?
import numpy as np, sys
rng=np.random.default_rng(0)
def facets(V):
    d=V.shape[1]; H=[]
    for i in range(d+1):
        W=np.delete(V,i,0); A=W[1:]-W[0]
        n=np.linalg.svd(A)[2][-1]; H.append((n,n@W[0]))
    return H
def best(H,pts): 
    N=np.array([h[0] for h in H]); m=np.array([h[1] for h in H])
    return np.abs(pts@N.T-m).min(1).max()
for d in (3,4):
    eps=np.sin(np.pi/(2*(d+1)))
    S=rng.normal(size=(200000,d)); S/=np.linalg.norm(S,axis=1)[:,None]
    worst=9
    for t in range(300):
        V=np.zeros((d+1,d)); X=rng.normal(size=(d,d)); X/=np.linalg.norm(X,axis=1)[:,None]
        V[1:]=X*rng.uniform(0.01,1,(d,1))**rng.choice([1,3])
        worst=min(worst,best(facets(V),S))
    print('FLOATING POINT d=%d vertex at centre: min over 300 simplices of sampled max_sphere min dist = %.4f (eps_d=%.4f)'%(d,worst,eps))
    # regular simplex homothets
    E=np.eye(d+1)-1/(d+1); U,s,Wt=np.linalg.svd(E); reg=E@Wt[:d].T; reg/=np.linalg.norm(reg[0])
    worst=9
    B=rng.normal(size=(200000,d)); B*= (rng.random(200000)**(1/d)/np.linalg.norm(B,axis=1))[:,None]
    for t in range(300):
        Q=np.linalg.qr(rng.normal(size=(d,d)))[0]; r=rng.uniform(0.001,1)
        c=rng.normal(size=d); c=c/np.linalg.norm(c)*rng.uniform(0,1-r)
        worst=min(worst,best(facets(r*reg@Q.T+c),np.vstack([B,S])))
    bound=np.sqrt(d)/(d+1) if d%2 else 1/np.sqrt(d+2)
    print('FLOATING POINT d=%d regular simplices: min sampled rho = %.4f (Bang bound %.4f, eps_d %.4f)'%(d,worst,bound,eps))
