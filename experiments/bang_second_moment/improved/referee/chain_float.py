# FLOAT exploration (not a certificate): test Steps 1', 3', 3'', 4', (**) on random planar/3D configurations.
import numpy as np, itertools, math
from math import comb
from fractions import Fraction as Q
from scipy.optimize import minimize
rng=np.random.default_rng(1)

def F(a,rho):
    s=0.0;k=1
    while k*rho<a: s+=(a-k*rho)**2; k+=2
    return s
def f(rho): return rho*F(1,rho)

def hyperplanes(P):
    n,d=P.shape; H=[]; subsets=[]
    for S in itertools.combinations(range(n),d):
        X=P[list(S)]
        A=np.hstack([X,np.ones((d,1))])
        _,sv,Vt=np.linalg.svd(A)
        if sv[-1]<1e-9*sv[0]: subsets.append((S,None)); continue
        w=Vt[-1]; u=w[:d]; c=-w[d]; nu=np.linalg.norm(u)
        H.append((u/nu,c/nu,S)); subsets.append((S,len(H)-1))
    return H,subsets

def rho_of(P,H):
    d=P.shape[1]
    U=np.array([h[0] for h in H]); m=np.array([h[1] for h in H])
    def g(x): return np.min(np.abs(U@x-m))
    best=(-1,None)
    for _ in range(4000 if d==2 else 20000):
        x=rng.normal(size=d); x*=rng.random()**(1/d)/np.linalg.norm(x)
        val=g(x)
        if val>best[0]: best=(val,x)
    # refine with penalty
    cands=[]
    x0=best[1]
    obj=lambda x: -g(x)+1e3*max(0,np.linalg.norm(x)-1)
    r=minimize(obj,x0,method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':5000})
    x=r.x; 
    if np.linalg.norm(x)>1: x=x/np.linalg.norm(x)
    return max(best[0],g(x))

def M_and_v(H,d):
    U=np.array([h[0] for h in H])
    best=(-1,None)
    if d==2:
        for t in np.linspace(0,np.pi,20001):
            v=np.array([math.cos(t),math.sin(t)]); val=np.abs(U@v).sum()
            if val>best[0]: best=(val,v)
    else:
        for _ in range(20000):
            v=rng.normal(size=d); v/=np.linalg.norm(v); val=np.abs(U@v).sum()
            if val>best[0]: best=(val,v)
    return best

worst={}
def upd(k,val):
    if k not in worst or val<worst[k]: worst[k]=val
for trial in range(120):
    d=2 if trial<90 else 3
    n=rng.integers(d+1, 8 if d==2 else 6)
    kind=trial%3
    if kind==0:
        P=rng.normal(size=(n,d)); P/= np.maximum(1,np.linalg.norm(P,axis=1))[:,None]*1.0001
        P*=rng.random()
    elif kind==1:  # near-collinear / clustered off-centre
        base=rng.normal(size=d); base=base/np.linalg.norm(base)*rng.uniform(0,0.9)
        P=base+0.05*rng.normal(size=(n,d)); P[:,0]+=np.linspace(-0.6,0.6,n)
    else:
        P=rng.uniform(-1,1,size=(n,d))
    P/= np.maximum(1,np.linalg.norm(P,axis=1))[:,None]
    H,subs=hyperplanes(P)
    if not H: continue
    K=comb(n,d); th=(n-d)/(n*(d-1))
    rho=rho_of(P,H)
    if rho>=1: continue
    M,v=M_and_v(H,d)
    for vv,lab in [(v,'vM'),(rng.normal(size=d),'vrand')]:
        vv=vv/np.linalg.norm(vv)
        t=P@vv; tb=t.mean()
        a=[];s=[];tau=[]
        for (u,mm,S) in H:
            if u@vv<0: u=-u; mm=-mm
            aa=u@vv; a.append(aa); s.append(math.sqrt(max(0,1-aa*aa))); tau.append(mm*aa)
        a=np.array(a);s=np.array(s);tau=np.array(tau)
        sS2=[]; 
        for S,hi in subs: sS2.append(s[hi]**2 if hi is not None else 1.0)
        sig2=np.mean(sS2)
        delta=tb-tau; L=s+delta; U=s-delta
        lhs3=(np.maximum(L,0)**2).sum()+(np.maximum(U,0)**2).sum()
        rhoS=rho*(1+1e-6)
        upd(lab+" step3' slack",lhs3-(F(1+tb,rhoS)+F(1-tb,rhoS)))
        upd(lab+" step3'' slack",2*(s**2+delta**2).sum()-lhs3)
        upd(lab+" step4' slack",(2+th)*K*sig2-(s**2+delta**2).sum())
        if lab=='vM':
            kap=K*rho; eps=1-1/kap
            upd("step1' slack",eps*(2-eps)-sig2)
            upd("(**) slack",(kap-1/kap)-f(rho)/(2+th))
            upd("Kρ-1 - 1/36", kap-1-1/36)
for k,vv in sorted(worst.items()): print(f"{k:28s} min slack {vv:.3e}")
