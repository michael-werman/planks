# FLOATING-POINT: minimise max_k min_j F^j_k(t) over the simplex T (random + local search); claim: >= 1/4.
import numpy as np, math
rng=np.random.default_rng(7); S=lambda u: math.sin(math.pi*u)
def val(t):
    best=-9
    for k in range(6):
        tk=t[k]; a=lambda i: t[(k+i)%6]
        F1=S(tk/2)*S(tk/2+a(1)+a(2)); F2=S(tk/2)*S(tk/2+a(-1)+a(-2)); F3=S(tk/2+a(-1))*S(tk/2+a(1))
        best=max(best,min(F1,F2,F3))
    return best
mn=9;arg=None
for trial in range(4000):
    t=rng.dirichlet(np.ones(6)*rng.choice([0.2,1,3])); v=val(t); step=0.05
    for it in range(300):
        c=np.clip(t+step*rng.normal(size=6),0,None); c/=c.sum(); vc=val(c)
        if vc<v: t,v=c,vc
        else: step*=0.98
    if v<mn: mn,arg=v,t
print("min found %.12f at"%mn, np.round(arg,4))
