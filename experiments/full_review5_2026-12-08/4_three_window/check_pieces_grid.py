# EXACT (Fractions): exhaustive grid t in (1/D)Z^6 on simplex; every t lies in some G_k via the stated route
# (large arc -> k=argmax; else normalise and use the stated piece's k). Also checks the piece-wise
# intermediate claims (tau bounds, w1>=1/2 in III/IV).
from fractions import Fraction as Fr
import sys
from itertools import product
def G(t,k):
    tau=t[k%6]
    if 6*tau<1: return False
    for m in (k-2,k-1,k):
        w=t[m%6]+t[(m+1)%6]+t[(m+2)%6]
        if not(3*w<=6*tau+1 and tau+2*w>=1 and 3*tau+w>=1): return False
    return True
def comps(n,parts):
    if parts==1: yield (n,); return
    for i in range(n+1):
        for rest in comps(n-i,parts-1): yield (i,)+rest
for D in map(int,sys.argv[1:]):
    bad=0;cnt={}
    for c in comps(D,6):
        t=[Fr(ci,D) for ci in c]
        if 3*max(c)>=D:
            k=t.index(max(t)); ok=G(t,k); cnt['L']=cnt.get('L',0)+1
            if not ok: bad+=1;print('L',t)
            continue
        W=[t[i]+t[(i+1)%6]+t[(i+2)%6] for i in range(6)]
        i0=W.index(max(W)); u=t[i0:]+t[:i0]
        if u[0]<u[2]: u=[u[(2-i)%6] for i in range(6)]
        p,q,r,x,y,z=u; h=3*p+2*(y+z)-1
        for nm,k,cond in [('I',1,q>=p),('II',0,p>=q and h>=0),('III',1,p>=q>=r and h<=0),('IV',2,p>=r>=q and h<=0)]:
            if cond:
                cnt[nm]=cnt.get(nm,0)+1
                if not G(u,k): bad+=1; print(nm,u)
                if nm in('III','IV'):
                    assert q+r+x>=1-(q+r+x), u
    print("D=",D,cnt,"failures",bad)
