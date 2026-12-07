# Floating point: in failures of "longest arc", which arcs work (relative to the longest)?
import numpy as np, collections
rng=np.random.default_rng(5)
S=lambda u: np.sin(np.pi*u)
def Fs(t,k):
    T=lambda i:t[(k+i)%6]; tk=T(0); x=tk/2
    return (S(x)*S(tk-x+T(1)+T(2)), S(tk-x)*S(x+T(-1)+T(-2)), S(tk-x+T(1))*S(x+T(-1)))
good=lambda t,k: min(Fs(t,k))>=0.25-1e-12
cnt=collections.Counter(); N=200000; ex=[]
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8)
    if e.sum()==0: continue
    t=e/e.sum(); m=int(np.argmax(t))
    if good(t,m): continue
    rel=tuple(sorted(((k-m)%6) for k in range(6) if good(t,k))); cnt[rel]+=1
    if len(ex)<6: ex.append((np.round(np.roll(t,-m),3),rel))
print(cnt)
for e in ex: print(e)
