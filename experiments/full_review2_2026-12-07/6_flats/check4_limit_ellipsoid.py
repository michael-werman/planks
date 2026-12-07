from fractions import Fraction as Fr
import random, sympy as sp
random.seed(3)
# (1) EXACT: M = floor((n/(m(j+1)))^{1/(m-1)}) computed by integer root; n_M <= n.
def iroot(a, k):  # floor(a^{1/k}) for Fraction a>=0
    lo, hi = 0, 1
    while hi**k <= a: hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= a: lo = mid
        else: hi = mid
    return lo
for d in range(2,7):
    for j in range(1,d):
        m = d-j+1
        for n in [10**4, 10**6, 10**9, 10**15, 10**30]:
            M = iroot(Fr(n, m*(j+1)), m-1)
            if M < 2: continue
            nM = m*(j+1)*M**(m-1)
            assert nM <= n
# (2) FLOATING POINT (sympy N at 40 digits): n^{(j+1)/(d-j)} theta_M -> U_{d,j}
for (d,j) in [(3,1),(4,1),(4,2),(5,2),(3,2)]:
    m=d-j+1; U = sp.sqrt(d-j)*((d-j+1)*(j+1))**sp.Rational(j+1,d-j)
    vals=[]
    for n in [10**12, 10**24, 10**48]:
        M = iroot(Fr(n, m*(j+1)), m-1)
        th = sp.sqrt(m-1)/(sp.Integer(M)**(j+1)-1)
        vals.append(sp.N(sp.Integer(n)**sp.Rational(j+1,d-j)*th/U, 12))
    print("floating point: (d,j)=",(d,j)," ratio to U:", vals)
# (3) EXACT: ellipsoid remark. dist(Phi(y),H)^2 = |u'|^2 dist(y,Phi^{-1}H)^2 with |u|=1 replaced by
# squared forms (unnormalised u): dist(x,{<u,x>=h}) = |<u,x>-h|/|u|.
def dot(a,b): return sum(x*y for x,y in zip(a,b))
for _ in range(200):
    dd = random.randint(2,4)
    A = sp.Matrix(dd,dd,lambda i,k: sp.Rational(random.randint(-9,9),random.randint(1,5)))
    if A.det()==0: continue
    c = [sp.Rational(random.randint(-9,9),7) for _ in range(dd)]
    u = [sp.Rational(random.randint(-9,9),3) for _ in range(dd)]
    if all(x==0 for x in u): continue
    h = sp.Rational(random.randint(-9,9),4); y=[sp.Rational(random.randint(-9,9),5) for _ in range(dd)]
    up = list(A.T*sp.Matrix(u))
    x = list(sp.Matrix(c)+A*sp.Matrix(y))
    lhs = (dot(u,x)-h)**2/dot(u,u)                     # dist(Phi(y),H)^2
    rhs_unit = dot(up,up)/dot(u,u)                      # |u'|^2 for unit-normalised u
    dist_pre = (dot(up,y)-(h-dot(u,c)))**2/dot(up,up)  # dist(y, Phi^{-1}H)^2
    assert sp.simplify(lhs - rhs_unit*dist_pre) == 0
print("ellipsoid distance identity: OK (exact)")
# (4) EXACT: Theorem (c) gap. Example d=2,n=3,l={0,1,2},N=3; d=3: search a small valid example.
from itertools import combinations
def gapunits(ls, d, N):  # sums of theta in units of pi/(2N): 2*sum l + d ; mod 2N
    pts = sorted({(2*sum(F)+d) % (2*N) for F in combinations(ls,d)})
    gaps = [pts[i+1]-pts[i] for i in range(len(pts)-1)] + [pts[0]+2*N-pts[-1]]
    return max(gaps)
for (ls,d,N) in [((0,1,2),2,3),((0,1,2,4),2,7),((0,1,2,3,5),3,10)]:
    cov = {sum(F)%N for F in combinations(ls,d)} == set(range(N))
    print("l=",ls,"d=",d,"N=",N,"covers Z_N:",cov," largest gap = pi/N:", gapunits(ls,d,N)==2)
