# FLOATING POINT: where does "gap = argmax b_k" fail, and which gaps work there?
import numpy as np
from gap_conditions import slacks, T, E, P
def val(b,k):
    s=slacks(b,k); return -1.0 if not np.isfinite(s).all() else s.min()
rng=np.random.default_rng(1); N=200000; fails=0; rel={}; maxb=[]
for _ in range(N):
    a=rng.random(6)**rng.choice([1,2,4]); b=P*a/a.sum()
    k=int(np.argmax(b))
    if val(b,k)<0:
        fails+=1; maxb.append(b[k])
        good=tuple(sorted(((j-k)%6) for j in range(6) if val(b,j)>=0)); rel[good]=rel.get(good,0)+1
print('FLOATING POINT: %d samples, argmax-b fails in %d; max b in failures ranges %.1f..%.1f deg'%(N,fails,np.degrees(min(maxb)),np.degrees(max(maxb))))
for g,c in sorted(rel.items(),key=lambda t:-t[1])[:12]: print('  working gaps relative to argmax:',g,c)
