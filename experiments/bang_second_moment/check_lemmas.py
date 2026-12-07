# FLOATING POINT checks of Lemma 2 (slab localisation) and Lemma 4 (cap counting) on larger n.
import numpy as np, itertools
from math import comb
import importlib.util, sys
spec = importlib.util.spec_from_file_location("c2", "./check2d.py")
src = open("./check2d.py").read().split("allok=True")[0]
ns = {}; exec(src, ns)
rng = np.random.default_rng(7)
# Lemma 2: random hyperplane meeting B, random unit v, random y in B with dist<=rho
worst = -1
for trial in range(200000):
    d = rng.integers(2,6)
    u = rng.normal(size=d); u/=np.linalg.norm(u); m = rng.uniform(-1,1)
    v = rng.normal(size=d); v/=np.linalg.norm(v)
    if u@v<0: u,m=-u,-m
    a=u@v; s=np.sqrt(1-a*a); tau=m*a; rho=rng.uniform(0,0.5)
    y = rng.normal(size=d); y/=np.linalg.norm(y); y*=rng.random()**(1/d)
    y = y - (y@u-m)*u + rng.uniform(-rho,rho)*u
    if np.linalg.norm(y)>1: continue
    worst = max(worst, abs(y@v-tau) - (s+rho))
print("Lemma 2 max violation (should be <=0):", worst)
# Lemma 4 on larger configurations: j-th largest D >= 1-(2j-1)rho
for n in [10,12,14]:
  for kind in ["random","grid-ish","near-parallel"]:
    if kind=="random":
        P = rng.normal(size=(n,2)); P/=np.linalg.norm(P,axis=1)[:,None]; P*=rng.random(n)[:,None]**0.5
    elif kind=="grid-ish":
        k=int(np.ceil(np.sqrt(n))); g=np.array([(i,j) for i in range(k) for j in range(k)][:n],float)
        P=(g-g.mean(0))/(k)*1.3; P/=np.maximum(1,np.linalg.norm(P,axis=1))[:,None]
    else:
        x=rng.uniform(-0.9,0.9,n); y=0.05*rng.normal(size=n)+0.3; P=np.stack([x,y],1)
    Hs, subs = ns['hyperplanes'](P)
    r = ns['rho'](P,Hs,nsamp=60000); M,v = ns['Mmax'](Hs,2)
    t=P@v
    if t.mean()<0: v=-v;t=-t
    D=[]
    for u,m in Hs:
        a=u@v
        if a<0: u,m,a=-u,-m,-a
        D.append(abs(m*a-t.mean())+np.sqrt(max(0,1-a*a)))
    D=np.sort(D)[::-1]
    J=[j for j in range(1,len(D)+1) if (2*j-1)*r<1]
    marg=min(D[j-1]-(1-(2*j-1)*r) for j in J)
    K=comb(n,2)
    print(f"n={n} {kind:13s} K={K} rho~{r:.4f} Krho~{K*r:.3f} K/M={K/M:.3f} min margin Lemma4={marg:.4f}")
