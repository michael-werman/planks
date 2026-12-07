from fractions import Fraction as F
from itertools import combinations
from math import comb
import random
# Corollary arithmetic
r=F(42,125); val=1-r**2-2*r**3
print(val, val==F(1584449,1953125), val>F(108,134), 3*r, 3*r>1+F(1,134))
# (2) second inequality, exact for several rho
for rho in [F(1,2),F(1,3),F(42,125),F(1,7),F(2,9),F(9,10),F(1,100),F(99,100),F(1,5)]:
    J=max(j for j in range(1,1000) if (2*j-1)*rho<1)
    S=sum((1-(2*j-1)*rho)**2 for j in range(1,J+1))
    print(rho, J, S>(1-rho**2-2*rho**3)/(6*rho))
# Step 4 identities exact on random rationals
random.seed(1)
for (n,d) in [(3,2),(5,2),(6,3),(7,4),(5,4)]:
    t=[F(random.randint(-100,100),100) for _ in range(n)]
    K=comb(n,d); tb=sum(t)/n; V=sum((x-tb)**2 for x in t)/n
    Sx=sum((sum(t[i] for i in S)/d-tb)**2 for S in combinations(range(n),d))
    assert Sx==K*V*(n-d)/(d*(n-1))
    Svar=sum(sum((t[i]-sum(t[k] for k in S)/d)**2 for i in S)/d for S in combinations(range(n),d))
    assert V==F(d*d)*Svar/(n*n*comb(n-2,d-2))
    assert comb(n-2,d-1)*n*(n-1)==K*d*(n-d) and comb(n-2,d-2)*n*(n-1)==K*d*(d-1)
print("identities ok")
