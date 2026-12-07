# Exact check of the key step of Lemma box-cosets: the box b+B_T (b_k = sum of negative entries
# of row k, T = 1+max row l1-norm) meets every coset of Theta Z^d. Cosets are identified by the
# fractional part of Theta^{-1} z (sympy rationals). Also tests that column norms would NOT suffice.
import random
import sympy as sp
from itertools import product
random.seed(1)
def cosets_hit(Th,b,T):
    d=Th.shape[0]; inv=Th.inv(); seen=set()
    for z in product(range(T),repeat=d):
        w=inv*sp.Matrix([b[k]+z[k] for k in range(d)])
        seen.add(tuple(x-sp.floor(x) for x in w))
    return len(seen)
bad=0; colfail=0; trials=0
for trial in range(300):
    d=random.choice([2,2,3])
    Th=sp.Matrix(d,d,lambda i,j: random.randint(-3,3))
    if Th.det()==0: continue
    trials+=1
    M=abs(Th.det())
    rows=[sum(abs(x) for x in Th.row(k)) for k in range(d)]
    b=[sum(x for x in Th.row(k) if x<0) for k in range(d)]
    T=1+max(rows)
    if cosets_hit(Th,b,T)!=M: bad+=1
    cols=[sum(abs(x) for x in Th.col(k)) for k in range(d)]
    bc=[sum(x for x in Th.col(k) if x<0) for k in range(d)]
    Tc=1+max(cols)
    if Tc**d<=4000 and cosets_hit(Th,bc,Tc)!=M: colfail+=1
print("trials",trials,"row-version failures",bad,"column-version failures",colfail)
