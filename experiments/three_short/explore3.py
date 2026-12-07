# Floating point: allow any point x in the chosen arc (not just the midpoint).
import numpy as np
rng=np.random.default_rng(3)
S=lambda u: np.sin(np.pi*u)
def Fmin(t,k,x):
    T=lambda i:t[(k+i)%6]; tk=T(0)
    return np.minimum.reduce([S(x)*S(tk-x+T(1)+T(2)), S(tk-x)*S(x+T(-1)+T(-2)), S(tk-x+T(1))*S(x+T(-1))])
def goodopt(t,k):
    xs=np.linspace(0,t[k],401); return Fmin(t,k,xs).max()>=0.25-1e-12
N=30000; fails=0; ex=[]
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8)
    if e.sum()==0: continue
    t=e/e.sum(); k=int(np.argmax(t))
    if not goodopt(t,k): fails+=1; ex.append(t)
print(fails); 
for t in ex[:5]: print(np.round(t,3))
print('--- max in max block, optimal x')
fails=0; ex=[]
for it in range(N):
    e=rng.exponential(size=6)*(rng.random(6)<0.8)
    if e.sum()==0: continue
    t=e/e.sum(); i=int(np.argmax([t[j]+t[(j+1)%6]+t[(j+2)%6] for j in range(6)]))
    k=max([i,(i+1)%6,(i+2)%6],key=lambda k:t[k])
    if not goodopt(t,k): fails+=1; ex.append(np.roll(t,-i))
print(fails)
for t in ex[:8]: print(np.round(t,3))
