# Exact (integer/Fraction) test of the blow-up construction (app:blowup) and Lemma lem:box-cosets
# on small seeds. Builds S exactly as in the proof and checks that every residue of Z_{N0*M} is a
# sum of d distinct elements of S, and that T <= nu + C0, chi_J(B_T)=Z_M.
import sys
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
def lcm(*xs):
    r=1
    for x in xs: r=r*x//gcd(r,x)
    return r
def det(m):
    n=len(m)
    if n==1: return m[0][0]
    return sum((-1)**c*m[0][c]*det([row[:c]+row[c+1:] for row in m[1:]]) for c in range(n))
def inv(m):
    n=len(m); a=[[Fraction(x) for x in row]+[Fraction(int(i==j)) for j in range(n)] for i,row in enumerate(m)]
    for c in range(n):
        p=next(r for r in range(c,n) if a[r][c]!=0); a[c],a[p]=a[p],a[c]
        pv=a[c][c]; a[c]=[x/pv for x in a[c]]
        for r in range(n):
            if r!=c and a[r][c]!=0:
                f=a[r][c]; a[r]=[x-f*y for x,y in zip(a[r],a[c])]
    return [row[n:] for row in a]
def mm(a,b): return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def crt(res,mods):
    x,m=0,1
    for r,a in zip(res,mods):
        # solve x = r mod a
        t=((r-x)*pow(m,-1,a))%a if a>1 else 0
        x+=m*t; m*=a
    return x%m
def run(seed,N0,d,nu_index):
    n0=len(seed)
    # choose J_r: first d-subset (lexicographic) of indices 1..n0
    J={}
    for c in combinations(range(1,n0+1),d):
        r=sum(seed[j-1] for j in c)%N0
        J.setdefault(r,c)
    assert sorted(J)==list(range(N0)), "not a seed"
    V={r:[[c[s]**k for s in range(d)] for k in range(d)] for r,c in J.items()}
    D={r:abs(det(V[r])) for r in J}
    from math import factorial
    W0=lcm(N0,factorial(d-1),*D.values())
    nu=1+nu_index*W0
    a=[nu+k*W0 for k in range(d)]; M=prod(a)
    assert all(gcd(a[i],a[j])==1 for i in range(d) for j in range(i+1,d)) and gcd(M,N0)==1
    g={j:crt([pow(j,k,a[k]) if a[k]>1 else 0 for k in range(d)],a) for j in range(1,n0+1)}
    Delta=[[k if k==s else 0 for s in range(d)] for k in range(d)]
    Tmax=0; C0=0
    for r,c in J.items():
        Vi=inv(V[r]); R=mm(mm(Vi,Delta),V[r])
        Th=[[Fraction(nu*(i==j))+W0*R[i][j] for j in range(d)] for i in range(d)]
        assert all(x.denominator==1 for row in Th for x in row), "Theta not integral"
        assert det([[int(x) for x in row] for row in Th])==M
        # Theta Z^d in ker chi: chi(Theta e_s)=0
        for s in range(d):
            assert sum(int(Th[i][s])*g[c[i]] for i in range(d))%M==0
        Tmax=max(Tmax,max(sum(abs(x) for x in row) for row in Th))
        C0=max(C0,1+W0*max(sum(abs(x) for x in row) for row in R))
    T=int(Tmax)+1
    assert T<=nu+C0
    # chi_J(B_T)=Z_M
    for r,c in J.items():
        reach={0}
        for s in range(d):
            reach={(x+i*g[c[s]])%M for x in reach for i in range(T)}
        assert len(reach)==M, ("box fails",r)
    # lift: S subset of Z_{N0} x Z_M ~ Z_{N0 M}
    S=set()
    for j in range(1,n0+1):
        for i in range(T): S.add((seed[j-1]%N0,(i*g[j])%M))
    S=sorted(S)
    # check coverage of Z_{N0} x Z_M via sums of d distinct elements, done per J_r (sufficient & as in proof)
    # plus independent brute force when small
    ok="not run (too large); per-J box check passed"
    if len(S)**d<=3_000_000:
        cov=set()
        for c in combinations(S,d):
            cov.add((sum(x[0] for x in c)%N0, sum(x[1] for x in c)%M))
        ok=len(cov)==N0*M
    print(f"d={d} seed={seed} N0={N0} W0={W0} nu={nu} a={a} M={M} T={T} C0={C0} |S|={len(S)} n0*T={n0*T} N0*M={N0*M} brute-force cover={ok}")
run([0,1,2],3,2,1)
run([0,1,2],3,2,2)
run([0,1,2,3],4,3,0)
run([0,1,2,3],4,3,1)
run([0,1,3],5,2,1) if False else None
