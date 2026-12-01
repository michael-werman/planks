# FLOATING POINT: which conditions fail at each gap; statistics of failure patterns.
import numpy as np, collections
from exact_gap import P, rho, Q, normb
def sig(b,i):
    q=Q(b,i); return q-rho(q) if q>=P/3 else np.inf
def status(b,k):
    g=lambda i:b[(k+i)%6]
    if min(Q(b,k-2),Q(b,k-1),Q(b,k))<P/3: return 'N'
    s=''
    if 2*g(0)-sig(b,k)-sig(b,k-2)<0: s+='1'
    if 2*(g(0)+g(1))-sig(b,k)-sig(b,k-1)<0: s+='2'
    if 2*(g(-1)+g(0))-sig(b,k-2)-sig(b,k-1)<0: s+='3'
    return s or 'P'
rng=np.random.default_rng(1); C=collections.Counter(); npass=collections.Counter()
allE1fail=0
for t in range(100000):
    z=rng.random(6)**rng.choice([1,2,4]); z[rng.random(6)<0.1]=0; b=normb(z)
    st=[status(b,k) for k in range(6)]
    npass[sum(s=='P' for s in st)]+=1
    for s in st: C[s]+=1
    if all(('1' in s) or s=='N' for s in st) and all(Q(b,i)>=P/3 for i in range(6)): allE1fail+=1
print('FLOATING POINT number of passing gaps:',sorted(npass.items()))
print('status counts:',C.most_common())
print('all caps nonempty and E1 fails at all gaps:',allE1fail)
