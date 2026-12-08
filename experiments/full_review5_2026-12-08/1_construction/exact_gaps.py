# EXACT check: gaps of d-sums for Construction Theorem proof and Corollary simplex.
# Angles measured in units of pi as Fractions; gap computed on R/Z (i.e. R/pi Z in units of pi).
from fractions import Fraction as Fr
from itertools import combinations
def gap(vals):
    v=sorted(set(x%1 for x in vals))
    g=[v[i+1]-v[i] for i in range(len(v)-1)]+[1-v[-1]+v[0]]
    return max(g)
fails=0
# Corollary: theta_k=(k-1/2)/(d+1) (units of pi)
for d in range(2,12):
    th=[Fr(2*k-1,2*(d+1)) for k in range(1,d+2)]
    assert all(0<t<1 for t in th)
    G=gap([sum(F) for F in combinations(th,d)])
    if G!=Fr(1,d+1): fails+=1; print("cor fail",d,G)
# Construction Thm: bases from small brute force; theta_k=b_k/N+theta0, 0<theta0<1/N
def is_basis(B,N,d):
    return len({sum(F)%N for F in combinations(B,d)})==N
import itertools
cnt=0
for d,n,N in [(2,4,6),(2,5,9),(3,5,10),(2,6,13)]:
    for B in itertools.combinations(range(N),n):
        if 0 not in B or not is_basis(B,N,d): continue
        for th0 in [Fr(1,3*N),Fr(1,2*N),Fr(N-1,N*N)]:
            th=[Fr(b,N)+th0 for b in B]
            assert all(0<t<1 for t in th) and len(set(th))==n
            G=gap([sum(F) for F in combinations(th,d)])
            if G!=Fr(1,N): fails+=1
            cnt+=1
        break
    else: print("no basis found",d,n,N)
print("checked construction cases",cnt,"failures",fails)
# the 5-point example of the intro: {0,1,2,4,7} in Z_9, d=2
print("{0,1,2,4,7} basis of Z_9 (d=2):",is_basis((0,1,2,4,7),9,2))
print("{0,1,2,4} basis of Z_6 (d=2):",is_basis((0,1,2,4),6,2))
