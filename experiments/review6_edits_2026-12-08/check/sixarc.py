# Exact-arithmetic check of Lemma "Six arcs" and of the piece-wise choice of k in its proof.
from fractions import Fraction as Fr
import itertools, random, sys
def W(t,i): return t[i%6]+t[(i+1)%6]+t[(i+2)%6]
def G(t,k):
    tau=t[k%6]
    if 6*tau<1: return False
    for w in (W(t,k-2),W(t,k-1),W(t,k)):
        if not (3*w<=6*tau+1 and tau+2*w>=1 and 3*tau+w>=1): return False
    return True
def proofk(t):
    # returns (piece,k) after normalisation, mapped back to original index; follows the proof literally
    if max(t)>=Fr(1,3):
        return ('L',t.index(max(t)))
    # shift so w_0 max
    s=max(range(6),key=lambda i:W(t,i))
    tt=[t[(i+s)%6] for i in range(6)]
    rev=False
    if tt[0]<tt[2]:
        tt=[tt[(2-i)%6] for i in range(6)]; rev=True
    p,q,r,x,y,z=tt
    assert p>=r and all(W(tt,0)>=W(tt,i) for i in range(6))
    h=3*p+2*(y+z)-1
    if q>=p: pc,k='I',1
    elif h>=0: pc,k='II',0
    elif q>=r: pc,k='III',1
    else: pc,k='IV',2
    assert G(tt,k),(pc,tt)
    kk=(2-k)%6 if rev else k
    return pc,(kk+s)%6
cnt={}
for M in (6,7,9,10,12,13,15,18,20):
    for c in itertools.combinations(range(M+5),5):
        a=[c[0]]+[c[i]-c[i-1]-1 for i in range(1,5)]+[M+4-c[4]]
        t=[Fr(x,M) for x in a]
        pc,k=proofk(t)
        assert G(t,k),(t,pc,k)
        cnt[pc]=cnt.get(pc,0)+1
random.seed(1)
for _ in range(200000):
    a=[random.randint(0,10**6) for _ in range(6)]; S=sum(a)
    if S==0: continue
    t=[Fr(x,S) for x in a]
    pc,k=proofk(t); assert G(t,k)
    cnt[pc]=cnt.get(pc,0)+1
print("all passed", cnt)
