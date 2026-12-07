# FLOATING POINT exploration only
import numpy as np, itertools
rng=np.random.default_rng(0)
def ball(n,d):
  x=rng.normal(size=(n,d)); x/=np.linalg.norm(x,axis=1)[:,None]
  return x*rng.random(n)[:,None]**(1/d)
worst=-1
for trial in range(3000):
  d=rng.integers(2,5); n=d+1+rng.integers(0,4)
  P=ball(n,d)
  if trial%3==0 and d==2: # force collinear triples / coincident lines
    P[2]=0.5*(P[0]+P[1]); P[3%n]=0.3*P[0]+0.7*P[1] if n>3 else P[2]
  v=rng.normal(size=d); v/=np.linalg.norm(v)
  t=P@v; m0=t.mean(); th=(n-d)/(n*(d-1))
  Hs={}; sF2=0
  for F in itertools.combinations(range(n),d):
    A=P[list(F)]; M=np.hstack([A,np.ones((d,1))])
    _,S,Vt=np.linalg.svd(M)
    if S[-1]<1e-9*S[0]: sF2+=1; Vf=np.var(t[list(F)]); assert Vf<=1+1e-12; continue
    w=Vt[-1]; u=w[:d]; nu=np.linalg.norm(u)
    if nu<1e-12: sF2+=1; continue
    u/=nu; m=-w[d]/nu
    if u@v<0: u,m=-u,-m
    a=u@v; s=np.sqrt(max(0,1-a*a)); tau=m*a
    assert np.all(np.abs(t[list(F)]-tau)<=s+1e-9)
    Vf=np.var(t[list(F)]); assert Vf<=s*s+1e-9
    sF2+=s*s
    key=tuple(np.round(np.append(u,m),7))
    Hs.setdefault(key,(s,m0-tau))
  lhs=sum(s*s+dl*dl for s,dl in Hs.values())
  worst=max(worst,lhs/((2+th)*sF2) if sF2>0 else 0)
print("max ratio sum_H(s^2+delta^2)/((2+theta) sum_F s_F^2) =",worst)
