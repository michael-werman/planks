# FLOATING POINT cross-check of the reduction (NOTES.md Sections 2-3) on random triangles in the disc:
# (i) the parametrisation (alpha,tau) computed from the actual lines satisfies |t2-t1|<=a1, |t3-t2|<=a2, |t1+t3|<=a3;
# (ii) whenever a triple passes the cap test, the point max(left endpoints) of the lifted arcs is a circle point at
#      distance >= 1/2 from all three lines (computed directly);
# (iii) some triple passes (oracle) for every sampled triangle.
import numpy as np, itertools
rng=np.random.default_rng(42); P=np.pi
def R(t): return np.arccos(0.5-np.sin(t)) if t>=-P/6 else None
bad=0; N=200000; none=0
for it in range(N):
    r=np.sqrt(rng.random(3)); th=rng.random(3)*2*P
    if it%4==1: r=np.ones(3)
    if it%4==2: r=r*10**rng.uniform(-4,0)
    V=np.c_[r*np.cos(th),r*np.sin(th)]
    lines=[]
    for i,j in ((0,1),(1,2),(0,2)):
        d=V[j]-V[i]; u=np.array([-d[1],d[0]])/np.hypot(*d); lines.append((u,u@V[i]))
    # orient normals into [psi1, psi1+pi)
    ang=[np.arctan2(u[1],u[0])%P for u,_ in lines]   # direction mod pi
    order=np.argsort(ang); psi=[ang[k] for k in order]
    L=[]
    for k,ps in zip(order,psi):
        u,c=lines[k]; e=np.array([np.cos(ps),np.sin(ps)]); s=np.sign(e@u); L.append((ps,c*s))
    a=[psi[1]-psi[0],psi[2]-psi[1],psi[0]+P-psi[2]]
    t=[np.arcsin(np.clip(-p,-1,1)) for _,p in L]
    if abs(t[1]-t[0])>a[0]+1e-9 or abs(t[2]-t[1])>a[1]+1e-9 or abs(t[0]+t[2])>a[2]+1e-9: bad+=1; print('constraint violated',V); continue
    T=t+[-x for x in t]; PS=psi+[x+P for x in psi]; A=a+a
    found=False
    for c in range(6):
        idx=[(c-1)%6,c,(c+1)%6]; rr=[R(T[k]) for k in idx]
        if None in rr: continue
        c0=PS[idx[0]]; c1=c0+A[idx[0]]; c2=c1+A[idx[1]]
        if rr[0]+rr[1]>=A[idx[0]] and rr[1]+rr[2]>=A[idx[1]] and rr[0]+rr[2]>=A[idx[0]]+A[idx[1]]:
            x=max(c0-rr[0],c1-rr[1],c2-rr[2]); X=np.array([np.cos(x),np.sin(x)])
            f=min(abs(u@X-cc) for u,cc in lines)
            if f<0.5-1e-9: bad+=1; print('triple passes but f=',f,V)
            found=True
    if not found: none+=1; print('no triple',V)
print('FLOATING POINT check_param: %d triangles, %d inconsistencies, %d with no passing triple'%(N,bad,none))
