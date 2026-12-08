# Lemma B-random instance d=3, delta=1/4: pick n0, largest N with hyp1, check hyps (floating logs), then
# sample random x and check coverage exactly (integer arithmetic via numpy int64).
import numpy as np
from math import comb, log
d=3; delta=0.25; n0=1000; B=comb(n0,3)
N=max(n for n in range(1,B) if B/n>=(1+2*delta)*log(2*n)) if False else None
lo,hi=1,B
while lo<hi:
    m=(lo+hi+1)//2
    if B/m>=(1+2*delta)*log(2*m): lo=m
    else: hi=m-1
N=lo; mu=B/N
print("N",N,"mu",mu,"hyp2",mu*d*d<=delta*(n0-d+1),"hyp3",n0*n0<=N)
rng=np.random.default_rng(0)
for t in range(3):
    x=rng.integers(0,N,n0,dtype=np.int64)
    distinct=len(set(x.tolist()))==n0
    mark=np.zeros(N,dtype=bool)
    for k in range(2,n0):
        # pairs i<j<k
        xi=x[:k]
        ps=(xi[:,None]+xi[None,:])
        iu=np.triu_indices(k,1)
        mark[(ps[iu]+x[k])%N]=True
    print("trial",t,"distinct",distinct,"covered",mark.all(),"uncovered",int((~mark).sum()))
