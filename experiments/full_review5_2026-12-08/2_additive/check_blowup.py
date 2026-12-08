# EXACT: Prop B-blowup (a) small cases; Appendix A construction for small seeds; Lemma box-cosets random tests
from itertools import combinations
from math import comb, gcd, lcm, factorial, prod
from fractions import Fraction as F
import random
def covers(S,N,d): return len({sum(c)%N for c in combinations(S,d)})==N
# (a): {0..n-1}
for d in range(2,6):
    for n in range(d+1,15):
        s={sum(c) for c in combinations(range(n),d)}
        assert s==set(range(d*(d-1)//2, d*(d-1)//2+d*(n-d)+1)) and covers(range(n),n,d)
print("(a) interval & cover ok")
def p(d,n):
    best=None
    for N in range(n,comb(n,d)+1):
        if any(covers((0,)+c,N,d) for c in combinations(range(1,N),n-1)): best=N
    return best
for d,n in [(2,3),(2,4),(2,5),(3,4),(3,5)]:
    print("p",d,n,"=",p(d,n))
# Lemma box-cosets
def det(Mx):
    Mx=[[F(x) for x in r] for r in Mx]; n=len(Mx); D=F(1)
    for i in range(n):
        piv=next((r for r in range(i,n) if Mx[r][i]!=0),None)
        if piv is None: return 0
        if piv!=i: Mx[i],Mx[piv]=Mx[piv],Mx[i]; D=-D
        D*=Mx[i][i]
        for r in range(i+1,n):
            f=Mx[r][i]/Mx[i][i]; Mx[r]=[a-f*b for a,b in zip(Mx[r],Mx[i])]
    return D
def adj(V):
    n=len(V)
    return [[(-1)**(i+j)*det([[V[r][c] for c in range(n) if c!=i] for r in range(n) if r!=j]) if n>1 else 1 for j in range(n)] for i in range(n)]
def construct(seed,N0,d,nu_index=1):
    n0=len(seed)
    J={}
    for c in combinations(range(1,n0+1),d):
        r=sum(seed[j-1] for j in c)%N0
        J.setdefault(r,c)
    assert len(J)==N0
    V={c:[[c[s]**k for s in range(d)] for k in range(d)] for c in J.values()}
    D={c:abs(int(det(V[c]))) for c in V}
    W0=lcm(N0,factorial(d-1),*D.values())
    nu=1+nu_index*W0
    a=[nu+k*W0 for k in range(d)]; M=prod(a)
    assert all(gcd(a[i],a[j])==1 for i in range(d) for j in range(i+1,d)) and gcd(M,N0)==1
    def crt(res):
        x=0
        for r,m in zip(res,a):
            Mi=M//m; x+=r*Mi*pow(Mi,-1,m)
        return x%M
    g={j:crt([j**k % a[k] for k in range(d)]) for j in range(1,n0+1)}
    Tmax=0; C0=0
    for c in V:
        Vc=V[c]; dt=det(Vc); A=adj(Vc)
        Vinv=[[F(A[i][j])/dt for j in range(d)] for i in range(d)]
        Y=[[sum(Vinv[i][k]*k*Vc[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
        Th=[[ (nu if i==j else 0)+W0*Y[i][j] for j in range(d)] for i in range(d)]
        assert all(x.denominator==1 for r in Th for x in r)
        assert det(Th)==M
        # kernel check
        for col in range(d):
            assert sum(Th[s][col]*g[c[s]] for s in range(d))%M==0
        Tmax=max(Tmax,max(sum(abs(x) for x in r) for r in Th))
        C0=max(C0,max(sum(abs(x) for x in r) for r in Y))
    T=int(Tmax)+1; C0=1+W0*C0
    assert T<=nu+C0
    S=set()
    for j in range(1,n0+1):
        for i in range(T):
            x=(i*g[j])%M
            S.add(crt2(seed[j-1],x,N0,M))
    return S,N0*M,T,nu,C0,W0
def crt2(r,x,N0,M):
    return (r*M*pow(M,-1,N0)+x*N0*pow(N0,-1,M))%(N0*M)
def check(seed,N0,d):
    S,NN,T,nu,C0,W0=construct(seed,N0,d)
    # check every residue is d-sum of distinct elements of S (S may be large; use DP over d)
    Sl=sorted(S)
    reach=[set() for _ in range(d+1)]
    if d==2:
        ok=covers(Sl,NN,2) if len(Sl)<=800 else None
    else:
        ok=covers(Sl,NN,d) if len(Sl)<=120 else None
    print("seed",seed,"N0",N0,"d",d,"W0",W0,"nu",nu,"T",T,"C0",C0,"M",NN//N0,"|S|",len(S),"n0*T",len(seed)*T,"covers",ok)
check([0,1,2,4],6,2)
check([0,1,2],3,2)
check([0,1,2,3],4,3)
# Lemma box-cosets random
random.seed(1)
cnt=0
for trial in range(300):
    d=random.choice([1,2,3])
    Th=[[random.randint(-3,3) for _ in range(d)] for _ in range(d)]
    D=det(Th)
    if D==0: continue
    Mm=abs(int(D))
    # chi: Z^d -> Z_M with kernel containing Theta Z^d: take chi(z)= h.z with h.Theta ≡0 mod M and surjective
    A=adj(Th)  # Th*adj = det I ; rows of adj(Th)... use h = row of adj with gcd condition
    found=False
    for i in range(d):
        h=[int(A[i][j]) % Mm if Mm>1 else 0 for j in range(d)]
        # h^T Theta: (adj*Th)[i] = det e_i ≡0
        if gcd(Mm,*h)==1: found=True;break
    if not found: continue
    T=1+max(sum(abs(x) for x in r) for r in Th)
    from itertools import product
    img={sum(hh*z for hh,z in zip(h,zz))%Mm for zz in product(range(T),repeat=d)}
    assert len(img)==Mm, (Th,h)
    cnt+=1
print("box-cosets random tests passed:",cnt)
