# FLOATING POINT exploration only. Tests the lemmas of proof.md in d=2 (and d=3).
import numpy as np, itertools, sys
from scipy.optimize import minimize
rng = np.random.default_rng(1)

def hyperplanes(P):
    d = P.shape[1]; Hs = []; subs=[]
    for S in itertools.combinations(range(len(P)), d):
        Q = P[list(S)]
        A = Q[1:] - Q[0]
        # normal = null vector of A
        _,sv,Vt = np.linalg.svd(A.reshape(d-1,d))
        if sv.min() < 1e-12: subs.append((S,None)); continue
        u = Vt[-1]; m = u@Q[0]
        if m < 0: u,m = -u,-m
        subs.append((S,(u,m)))
        if not any(np.allclose(u,h[0]) and abs(m-h[1])<1e-12 for h in Hs): Hs.append((u,m))
    return Hs, subs

def rho(P, Hs, nsamp=40000):
    d = P.shape[1]
    U = np.array([h[0] for h in Hs]); m = np.array([h[1] for h in Hs])
    X = rng.normal(size=(nsamp,d)); X /= np.linalg.norm(X,axis=1)[:,None]
    X *= rng.random(nsamp)[:,None]**(1/d)
    B = rng.normal(size=(nsamp//4,d)); B /= np.linalg.norm(B,axis=1)[:,None]
    X = np.vstack([X,B])
    f = lambda Y: np.min(np.abs(Y@U.T - m),axis=1)
    vals = f(X); idx = np.argsort(-vals)[:30]
    best = vals.max()
    for i in idx:
        def g(z):
            nz = np.linalg.norm(z); y = z/ max(1,nz)
            return -f(y[None])[0]
        r = minimize(g, X[i], method='Nelder-Mead', options={'xatol':1e-10,'fatol':1e-12,'maxiter':4000})
        best = max(best, -r.fun)
    return best

def Mmax(Hs, d):
    U = np.array([h[0] for h in Hs])
    if d==2:
        th = np.linspace(0,np.pi,200001); V = np.stack([np.cos(th),np.sin(th)],1)
    else:
        V = rng.normal(size=(200000,d)); V/=np.linalg.norm(V,axis=1)[:,None]
    s = np.abs(V@U.T).sum(1); i = s.argmax(); v=V[i]
    g = lambda z: -np.abs(U@(z/np.linalg.norm(z))).sum()
    r = minimize(g, v, method='Nelder-Mead', options={'xatol':1e-12,'fatol':1e-12})
    v = r.x/np.linalg.norm(r.x)
    return -r.fun, v

def analyse(P, label):
    n,d = P.shape
    from math import comb
    K = comb(n,d)
    Hs, subs = hyperplanes(P)
    r = rho(P,Hs); M, v = Mmax(Hs,d)
    t = P@v
    if t.mean() < 0: v=-v; t=-t
    tbar = t.mean()
    s2 = []; Ssum=0
    for S,h in subs:
        if h is None: s2.append(1.0); continue
        a = abs(h[0]@v); s2.append(1-a*a)
    sig2 = np.mean(s2)
    # D_H
    D=[]
    for u,m in Hs:
        a=u@v
        if a<0: u,m,a=-u,-m,-a
        tau = m*a; s=np.sqrt(max(0,1-a*a))
        D.append(abs(tau-tbar)+s)
    D = np.sort(np.array(D))[::-1]
    sumD2 = (D**2).sum()
    # checks
    ok1 = r >= 1/M - 1e-6
    ok2 = sumD2 <= 9*K*sig2 + 1e-9
    J = [j for j in range(1,len(D)+1) if (2*j-1)*r < 1]
    ok3 = all(D[j-1] >= 1-(2*j-1)*r - 1e-6 for j in J)
    lhs = K*r; rhs = 1+(1-r*r-2*r**3)/108
    ok4 = lhs >= rhs
    print(f"{label:28s} n={n} d={d} K={K} |H|={len(Hs)} Krho={K*r:.4f} K/M={K/M:.4f} sumD2={sumD2:.4f} 9Ksig2={9*K*sig2:.4f} checks={ok1,ok2,ok3,ok4}")
    return ok1 and ok2 and ok3 and ok4

allok=True
for n in [3,4,5,6,8]:
    for trial in range(3):
        P = rng.normal(size=(n,2)); P/=np.linalg.norm(P,axis=1)[:,None]; P*=rng.random(n)[:,None]**0.5
        allok &= analyse(P, f"random disc")
# near-collinear spread configs
for n in [3,4,5,6,8]:
    for eps in [0.3,0.05,0.01]:
        x = np.linspace(-0.95,0.95,n); y = eps*rng.normal(size=n)
        P = np.stack([x,y],1); P/= np.maximum(1,np.linalg.norm(P,axis=1))[:,None]
        allok &= analyse(P, f"near-collinear eps={eps}")
# regular polygon
for n in [3,4,5,6,7,9]:
    th = 2*np.pi*np.arange(n)/n; P=np.stack([np.cos(th),np.sin(th)],1)
    allok &= analyse(P, "regular polygon")
# two parallel rows
for k in [2,3,4]:
    x = np.linspace(-0.8,0.8,k); P = np.vstack([np.stack([x,0.3+0*x],1), np.stack([x,-0.3+0*x],1)])
    allok &= analyse(P, "two rows")
for n in [4,5,6]:
    for trial in range(2):
        P = rng.normal(size=(n,3)); P/=np.linalg.norm(P,axis=1)[:,None]; P*=rng.random(n)[:,None]**(1/3)
        allok &= analyse(P, "random ball d=3")
print("ALL OK" if allok else "SOME FAIL")
