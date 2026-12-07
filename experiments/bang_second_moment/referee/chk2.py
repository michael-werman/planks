# floating point checks
import numpy as np, itertools, math
rng=np.random.default_rng(0)
# Lemma 1 brute force
for _ in range(300):
    d=rng.integers(2,4); N=rng.integers(1,7)
    U=rng.normal(size=(N,d)); U/=np.linalg.norm(U,axis=1)[:,None]
    m=rng.normal(size=N); w=rng.uniform(0.1,2,size=N)
    best=max(itertools.product([1,-1],repeat=N),key=lambda e:np.sum((np.array(e)*w)@U**0+0) if False else np.linalg.norm((np.array(e)*w)@U)**2-2*np.dot(np.array(e)*w,m))
    x=(np.array(best)*w)@U
    assert np.all(np.abs(U@x-m)>=w-1e-9)
print("lemma ok")
def rand_ball(n,d):
    X=rng.normal(size=(n,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    return X*rng.uniform(0,1,size=(n,1))**(1/d)
worst=1e9
for trial in range(400):
    d=int(rng.integers(2,4)); n=int(rng.integers(d+1,d+4))
    P=rand_ball(n,d)
    if trial%3==0: P[:,0]*=0.05  # nearly flat configurations
    v=rng.normal(size=d); v/=np.linalg.norm(v)
    t=P@v; tb=t.mean()
    K=math.comb(n,d); Ssum=0; xs=[]; ss=[]; Dsq=0
    for S in itertools.combinations(range(n),d):
        Q=P[list(S)]
        A=np.hstack([Q,np.ones((d,1))])
        # normal: null space of [Q,1]
        _,sv,Vt=np.linalg.svd(A)
        nv=Vt[-1]; u=nv[:d]; nu=np.linalg.norm(u)
        u/=nu; mm=-nv[d]/nu
        if u@v<0: u,mm=-u,-mm
        a=u@v; s=math.sqrt(max(0,1-a*a)); tau=mm*a
        assert np.all(np.abs(t[list(S)]-tau)<=s+1e-9)
        D=abs(tau-tb)+s; xS=abs(t[list(S)].mean()-tb)
        assert D<=xS+2*s+1e-9
        Dsq+=D*D; xs.append(xS); ss.append(s)
    xs=np.array(xs); ss=np.array(ss)
    assert (xs**2).sum()<=(ss**2).sum()+1e-12
    assert Dsq<=9*(ss**2).sum()+1e-9
print("step2/4 ok")
