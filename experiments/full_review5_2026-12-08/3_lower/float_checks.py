# FLOATING POINT checks (numpy) of Section 4 lemmas on random data.
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def hyper(F):
    F=np.array(F); d=F.shape[1]
    A=F[1:]-F[0]
    if np.linalg.matrix_rank(A,tol=1e-12)<d-1: return None
    u=np.linalg.svd(A)[2][-1]; u/=np.linalg.norm(u); return u, u@F[0]
def rho2(P,grid=500):
    # d=2 approximate covering radius: grid on disc + boundary circle (floating; underestimates)
    Hs=[h for F in itertools.combinations(P,2) if (h:=hyper(F))]
    t=np.linspace(-1,1,grid); X,Y=np.meshgrid(t,t); pts=np.c_[X.ravel(),Y.ravel()]
    pts=pts[(pts**2).sum(1)<=1]; a=np.linspace(0,2*np.pi,20000,endpoint=False)
    pts=np.vstack([pts,np.c_[np.cos(a),np.sin(a)]])
    D=np.min([np.abs(pts@u-m) for u,m in Hs],axis=0); return D.max(),Hs
# 1. Bang flip argument
bad=0
for _ in range(300):
    k=rng.integers(1,7); d=rng.integers(2,4); U=rng.normal(size=(k,d)); U/=np.linalg.norm(U,axis=1)[:,None]
    m=rng.normal(size=k); e=rng.uniform(.01,1)
    best=max(itertools.product([-1,1],repeat=k),key=lambda xi:(lambda x:x@x-2*e*np.dot(xi,m))(e*np.array(xi)@U))
    x=e*np.array(best)@U; bad+= np.any(np.array(best)*(U@x-m) < e-1e-12)
print("Bang flip: violations", bad)
# 2. localisation + incidences + two balls + second-moment chain, d=2 random sets
viol={"loc":0,"inc":0,"two":0,"sm":0,"tilt":0}; tested=0
for trial in range(60):
    n=rng.integers(3,7); s=rng.choice([1,0.3,0.05])
    P=rng.normal(size=(n,2)); P=s*P/np.maximum(1,np.linalg.norm(P,axis=1).max())
    rho,Hs=rho2(P); eps=rho*1.002+2/500  # conservative upper estimate of rho
    if eps>=1: continue
    K=math.comb(n,2); d=2; tested+=1
    # v maximising sum |<u,v>| (grid over circle)
    a=np.linspace(0,np.pi,20000); V=np.c_[np.cos(a),np.sin(a)]
    S=np.abs(np.array([u for u,_ in Hs])@V.T).sum(0); v=V[S.argmax()]
    if S.max()*rho < 1-1e-3: viol["tilt"]+=1
    t=P@v; m0=t.mean()
    sF=[];dF=[]
    for F in itertools.combinations(range(n),2):
        h=hyper(P[list(F)]); 
        if h is None: sF.append(1); dF.append(m0); continue
        u,m=h
        if u@v<0: u,m=-u,-m
        c=u@v; sh=math.sqrt(max(0,1-c*c)); tau=m*c; sF.append(sh); dF.append(m0-tau)
        for p in F:
            if abs(t[p]-tau)>sh+1e-9: viol["loc"]+=1
        Y=rng.normal(size=(200,2)); Y/=np.maximum(1,np.linalg.norm(Y,axis=1))[:,None]
        Y=Y[np.abs(Y@u-m)<=eps]
        if np.any(np.abs(Y@v-tau)>sh+eps+1e-9): viol["loc"]+=1
    sF=np.array(sF);dF=np.array(dF); th=(n-d)/(n*(d-1))
    if (dF**2).sum()>(1+th)*(sF**2).sum()+1e-9: viol["inc"]+=1
    # distinct hyperplanes: dedupe
    seen=[];tot=0
    for (u,m),si,di in zip([hyper(P[list(F)]) for F in itertools.combinations(range(n),2)],sF,dF):
        pass
    tot=(sF**2+dF**2).sum()  # upper bound for distinct sum (generic: all distinct)
    if not tot> (1-eps**2-2*eps**3)/(6*eps): viol["two"]+=1
    Ke=K*rho
    if not Ke-1/Ke > (1-rho**2-2*rho**3)/(6*(2+th))-1e-6: viol["sm"]+=1
print("tested",tested,"violations",viol)
# 3. nearcentral w_eps: bound and monotonicity
bad=0
for e in [0.01,0.2,0.5,0.9]:
    mu=np.linspace(0,3,30001); w=np.arccos(np.minimum(1,mu-e))-np.arccos(np.minimum(1,mu+e))
    bad+= (w.min()<-1e-12) + (w.max()>2*np.arcsin(math.sqrt(e))+1e-12)
    seg=w[mu<=1-e]; bad+= np.any(np.diff(seg)<-1e-12); seg2=w[mu>=1-e]; bad+=np.any(np.diff(seg2)>1e-12)
print("w_eps bound/monotonicity violations",bad)
y=np.linspace(0,1,100001); print("2 arcsin y <= pi y:", np.all(2*np.arcsin(y)<=np.pi*y+1e-15))
# 4. square
h=1/math.sqrt(10+4*math.sqrt(2)); P=np.array([[h,h],[h,-h],[-h,h],[-h,-h]])
r,_=rho2(P,1200); print("square h",h,"grid rho",r,"sin(pi/12)",math.sin(math.pi/12),"16h",16*h,"16 sin",16*math.sin(math.pi/12))
# 5. exact (d,n) constant vs 46/45 (bisection on K eps)
def const(d,n):
    K=math.comb(n,d); th=(n-d)/(n*(d-1)); lo,hi=1,3
    for _ in range(100):
        x=(lo+hi)/2; e=x/K
        if x-1/x>(1-e*e-2*e**3)/(6*(2+th)): hi=x
        else: lo=x
    return lo
for d,n in [(2,3),(2,4),(3,4),(2,10),(5,6),(10,11),(2,1000),(10,1000)]:
    print("d,n",d,n,"constant",const(d,n),">46/45",const(d,n)>46/45)
for d in [2,3,10,100]:
    g=(d-1)/(6*(2*d-1)); print("kappa",d,(g+math.sqrt(g*g+4))/2)
