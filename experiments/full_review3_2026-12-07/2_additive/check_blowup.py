# Exact checks for Prop B-blowup (a), Lemma box-cosets, and the construction in the proof of (b).
import itertools, random, math
from fractions import Fraction as F
from math import comb, gcd, prod
random.seed(1)
# (a): sums of d distinct elements of {0..n-1} = full interval [d(d-1)/2, d(d-1)/2+d(n-d)]
for d in range(1,6):
    for n in range(d+1,13):
        S={sum(c) for c in itertools.combinations(range(n),d)}
        lo=d*(d-1)//2
        assert S==set(range(lo,lo+d*(n-d)+1)) and d*(n-d)+1>=n
print("(a) interval claim ok for d<=5, n<=12")

def det(Mx):
    Mx=[[F(x) for x in r] for r in Mx]; n=len(Mx); D=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if Mx[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: Mx[i],Mx[p]=Mx[p],Mx[i]; D=-D
        D*=Mx[i][i]
        for r in range(i+1,n):
            f=Mx[r][i]/Mx[i][i]
            Mx[r]=[Mx[r][c]-f*Mx[i][c] for c in range(n)]
    return D
def inv(Mx):
    n=len(Mx); A=[[F(x) for x in r]+[F(int(i==j)) for j in range(n)] for i,r in enumerate(Mx)]
    for i in range(n):
        p=next(r for r in range(i,n) if A[r][i]!=0); A[i],A[p]=A[p],A[i]
        piv=A[i][i]; A[i]=[x/piv for x in A[i]]
        for r in range(n):
            if r!=i and A[r][i]!=0:
                f=A[r][i]; A[r]=[A[r][c]-f*A[i][c] for c in range(2*n)]
    return [r[n:] for r in A]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

# Lemma box-cosets: random integral Theta, chi(z)=sum z_s g_s mod M with Theta Z^d in ker chi.
# Construct: M=|det Theta|, chi = Z^d -> Z^d/Theta Z^d only when cyclic; instead test the stronger statement:
# box b+B_T meets every coset of Theta Z^d (enumerate cosets via Smith-free check: count distinct classes).
def coset_key(z,Ti):  # z in Theta Z^d iff Theta^{-1} z integral; key = fractional part of Theta^{-1} z
    v=[sum(Ti[i][j]*z[j] for j in range(len(z))) for i in range(len(z))]
    return tuple(x-math.floor(x) for x in v)
cnt=0
for trial in range(300):
    d=random.choice([1,2,3])
    Th=[[random.randint(-4,4) for _ in range(d)] for _ in range(d)]
    D=det(Th)
    if D==0: continue
    Ti=inv(Th); T=1+max(sum(abs(x) for x in r) for r in Th)
    keys={coset_key(z,Ti) for z in itertools.product(range(T),repeat=d)}
    assert len(keys)==abs(D), (Th,T,len(keys),D)
    cnt+=1
print("box-cosets: B_T meets all |det| cosets of Theta Z^d in",cnt,"random cases")

# Construction in proof of (b), exact, for small seeds.
def seed_ok(S,N,d):
    S=sorted(set(x%N for x in S)); return {sum(c)%N for c in itertools.combinations(S,d)}==set(range(N))
def construct(l,N0,d,nu):
    n0=len(l); J={}
    for c in itertools.combinations(range(1,n0+1),d):
        r=sum(l[j-1] for j in c)%N0
        J.setdefault(r,c)
    assert len(J)==N0
    V={c:[[c[s]**k for s in range(d)] for k in range(d)] for c in J.values()}
    D={c:abs(int(det(V[c]))) for c in V}
    W0=N0
    for x in [math.factorial(d-1)]+list(D.values()): W0=W0*x//gcd(W0,x)
    assert nu%W0==1%W0 and nu>=1
    a=[nu+k*W0 for k in range(d)]; M=prod(a)
    assert all(gcd(a[i],a[j])==1 for i in range(d) for j in range(i+1,d)) and gcd(M,N0)==1
    def crt(res):
        x=0
        for ak,rk in zip(a,res):
            Mk=M//ak; x+=rk*Mk*pow(Mk,-1,ak)
        return x%M
    g={j:crt([j**k % a[k] for k in range(d)]) for j in range(1,n0+1)}
    Ups=[[F(k) if k==s else F(0) for s in range(d)] for k in range(d)]
    T=0; C0=0
    for c in V:
        Vi=inv(V[c]); Q=mm(mm(Vi,Ups),V[c])
        Th=[[nu*(k==s)+W0*Q[k][s] for s in range(d)] for k in range(d)]
        assert all(x.denominator==1 for r in Th for x in r) and det(Th)==M
        # Theta Z^d in ker chi: columns of Theta map to 0
        for s in range(d):
            assert sum(int(Th[k][s])*g[c[k]] for k in range(d))%M==0
        T=max(T,1+max(sum(abs(x) for x in r) for r in Th))
        C0=max(C0,1+W0*max(sum(abs(x) for x in r) for r in Q))
    T=int(T); C0=int(C0) if C0.denominator==1 else C0
    assert T<=nu+C0
    X={j:{(i*g[j])%M for i in range(T)} for j in g}
    for c in J.values():
        sums={0}
        for j in c: sums={(s+x)%M for s in sums for x in X[j]}
        assert sums==set(range(M))
    Sset={( (l[j-1]%N0)*M*pow(M,-1,N0) + x*N0*pow(N0,-1,M) )%(N0*M) for j in X for x in X[j]} if N0>1 else {x for j in X for x in X[j]}
    assert len(Sset)<=n0*T
    assert seed_ok(Sset,N0*M,d)
    return W0,M,T,C0,len(Sset)
print("d=2 seed {0,1,2} in Z_3, nu=1:",construct([0,1,2],3,2,1))
print("d=2 seed {0,1,2} in Z_3, nu=1+W0:",construct([0,1,2],3,2,1+6))
print("d=2 seed {0,1,2,4} in Z_6? ok:",seed_ok([0,1,2,4],6,2))
if seed_ok([0,1,2,4],6,2): print(construct([0,1,2,4],6,2,1))
print("d=3 seed {0,1,2,3} in Z_4:",seed_ok([0,1,2,3],4,3), construct([0,1,2,3],4,3,1))
