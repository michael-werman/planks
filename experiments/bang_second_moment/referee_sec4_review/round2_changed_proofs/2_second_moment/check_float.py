# FLOATING POINT exploration only
import numpy as np, itertools, math
rng=np.random.default_rng(0)
def hyper(F):
    A=np.array(F); d=A.shape[1]
    M=A[1:]-A[0]
    if np.linalg.matrix_rank(M,tol=1e-9)<d-1: return None
    _,_,Vt=np.linalg.svd(M); u=Vt[-1]; return u, u@A[0]
def rand_ball(n,d):
    X=rng.normal(size=(n,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    return X*rng.uniform(0,1,size=(n,1))**(1/d)
worst=0; cnt=0
for trial in range(3000):
    d=int(rng.integers(2,5)); n=int(rng.integers(d+1,d+5))
    P=rand_ball(n,d)
    mode=trial%4
    if mode==1 and d>=3:  # put many points on a common hyperplane -> coincident H
        P[:, -1]=np.where(np.arange(n)<d+1, 0.3, P[:,-1]); P=np.clip(P,-1,1); P/=np.maximum(1,np.linalg.norm(P,axis=1))[:,None]
    if mode==2 and d>=3:  # collinear triple -> dependent subsets
        P[2]=0.5*(P[0]+P[1])
    if mode==3: P[0]=P[0]/np.linalg.norm(P[0])
    v=rng.normal(size=d); v/=np.linalg.norm(v)
    t=P@v; m0=t.mean(); theta=(n-d)/(n*(d-1))
    Hs={}; sumsF=0
    for F in itertools.combinations(range(n),d):
        h=hyper(P[list(F)])
        if h is None: sumsF+=1; continue
        u,m=h
        if u@v<0: u,m=-u,-m
        a=u@v; s=math.sqrt(max(0,1-a*a)); tau=m*a
        # localisation check on points
        for i in F: assert abs(t[i]-tau)<=s+1e-9
        key=tuple(np.round(np.r_[u,m]*1e7).astype(int))
        Hs[key]=(s,tau); sumsF+=s*s
    if not Hs: continue
    lhs=sum(s*s+(m0-tau)**2 for s,tau in Hs.values())
    r=lhs/((2+theta)*sumsF); worst=max(worst,r); cnt+=1
    assert r<=1+1e-9,(r,d,n)
print("second-moment ratio max over",cnt,"trials:",worst)
# localisation for random y near H
for _ in range(20000):
    d=int(rng.integers(2,5)); u=rng.normal(size=d);u/=np.linalg.norm(u); v=rng.normal(size=d);v/=np.linalg.norm(v)
    if u@v<0:u=-u
    m=rng.uniform(-1,1); y=rand_ball(1,d)[0]; eps=abs(y@u-m)
    a=u@v; s=math.sqrt(max(0,1-a*a))
    assert abs(y@v-m*a)<=s+eps+1e-12
print("localisation ok")
