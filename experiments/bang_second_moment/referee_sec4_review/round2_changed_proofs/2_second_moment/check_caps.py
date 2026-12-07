# FLOATING POINT exploration: two-caps claim, d=2, eps' = upper bound on rho(P)
import numpy as np, itertools, math
rng=np.random.default_rng(3)
h=0.01
g=np.arange(-1,1+h,h); G=np.array([(x,y) for x in g for y in g])
nr=np.linalg.norm(G,axis=1); G=G/np.maximum(1,nr)[:,None]
checked=0; mins=[]
for trial in range(300):
    n=int(rng.integers(3,9))
    th=rng.uniform(0,2*np.pi,n); r=np.sqrt(rng.uniform(0,1,n)); P=np.c_[r*np.cos(th),r*np.sin(th)]
    if trial%3==0: P=P/np.linalg.norm(P,axis=1)[:,None]
    Hs=[]
    for i,j in itertools.combinations(range(n),2):
        dvec=P[j]-P[i]; u=np.array([-dvec[1],dvec[0]]); u/=np.linalg.norm(u); Hs.append((u,u@P[i]))
    D=np.min(np.abs(np.stack([G@u-m for u,m in Hs])),axis=0)
    eps=D.max()+h/math.sqrt(2)
    for _ in range(5):
        v=rng.normal(size=2); v/=np.linalg.norm(v); t=P@v; m0=t.mean()
        for sgn in (1,-1):
            Ls=[]
            for u,m in Hs:
                if u@v<0: u,m=-u,-m
                a=u@v; s=math.sqrt(max(0,1-a*a)); tau=m*a
                Ls.append(s+sgn*(m0-tau))
            Ls=sorted(Ls,reverse=True); A=1+sgn*m0
            j=1
            while (2*j-1)*eps<A:
                assert len(Ls)>=j and Ls[j-1]>=A-(2*j-1)*eps-1e-9,(trial,j)
                mins.append(Ls[j-1]-(A-(2*j-1)*eps)); j+=1; checked+=1
print("caps claims checked:",checked,"min slack",min(mins))
