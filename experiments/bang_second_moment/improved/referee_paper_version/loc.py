# floating point: localisation and cap geometry
import numpy as np
rng=np.random.default_rng(0)
worst=-1
for _ in range(20000):
    d=rng.integers(2,6)
    v=rng.normal(size=d); v/=np.linalg.norm(v)
    u=rng.normal(size=d); u/=np.linalg.norm(u)
    if u@v<0: u=-u
    m=rng.uniform(-1,1); a=u@v; s=np.sqrt(max(0,1-a*a)); tau=m*a
    eps=rng.uniform(0,0.5)
    y=rng.normal(size=d); y*=rng.uniform()**(1/d)/np.linalg.norm(y)
    dist=abs(y@u-m)
    if dist<=eps:
        worst=max(worst,abs(y@v-tau)-(s+eps))
    p=y-(y@u-m)*u
    if np.linalg.norm(p)<=1: worst=max(worst,abs(p@v-tau)-s)
print("max violation",worst)
# Q geometry
for _ in range(10000):
    m0=rng.uniform(-1,1); eps=rng.uniform(0.01,1); j=rng.integers(1,6)
    A=1+m0-(2*j-1)*eps
    if A<=0: continue
    w=rng.uniform(0,A); r=(1+m0-w-eps)/2
    assert (j-1)*eps<r<=1, (m0,eps,j,w,r)
    assert abs(2*r-1-(m0-w-eps))<1e-12
print("Q ok")
