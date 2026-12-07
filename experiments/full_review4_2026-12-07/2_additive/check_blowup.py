# Exact check of the blow-up construction (App. proof of Prop B-blowup(b)) on small seeds,
# and of Lemma box-cosets on random integer matrices. Integers/Fractions only.
import sympy as sp, random, math
from itertools import combinations, product
from functools import reduce
def lcm(*xs): return reduce(lambda a,b:a*b//math.gcd(a,b),xs,1)
def blowup(seed,N0,d,nus):
    n0=len(seed); Jr={}
    for J in combinations(range(1,n0+1),d):
        r=sum(seed[j-1] for j in J)%N0; Jr.setdefault(r,J)
    assert len(Jr)==N0
    V={J:sp.Matrix(d,d,lambda k,s:J[s]**k) for J in Jr.values()}
    D={J:abs(V[J].det()) for J in V}
    W0=lcm(N0,math.factorial(d-1),*D.values())
    Ups=sp.diag(*range(d))
    C0=1+W0*max(sum(abs(x) for x in (V[J].inv()*Ups*V[J]).row(k)) for J in V for k in range(d))
    out=[]
    for nu in nus:
        assert nu%W0==1
        a=[nu+k*W0 for k in range(d)]; M=math.prod(a)
        assert all(math.gcd(a[i],a[j])==1 for i in range(d) for j in range(i+1,d)) and math.gcd(M,N0)==1
        g={j:sp.ntheory.modular.crt(a,[j**k for k in range(d)])[0]%M for j in range(1,n0+1)}
        Th={J:V[J].inv()*sp.diag(*a)*V[J] for J in V}
        assert all(all(x.is_integer for x in Th[J]) and Th[J].det()==M for J in Th)
        T=1+max(sum(abs(x) for x in Th[J].row(k)) for J in Th for k in range(d))
        assert T<=nu+C0
        # kernel check and surjectivity of chi_J on B_T
        for J in Th:
            for col in range(d):
                assert sum(Th[J][s,col]*g[J[s]] for s in range(d))%M==0
            img=set()
            for z in product(range(T),repeat=d):
                img.add(sum(z[s]*g[J[s]] for s in range(d))%M)
            assert len(img)==M,(J,len(img),M)
        # full lift: S in Z_{N0 M} via CRT, check d-distinct sums cover
        X={j:{(i*g[j])%M for i in range(T)} for j in g}
        S={sp.ntheory.modular.crt([N0,M],[seed[j-1],x])[0]%(N0*M) for j in X for x in X[j]}
        assert len(S)<=n0*T
        if N0*M<=5000:
            cov={sum(c)%(N0*M) for c in combinations(sorted(S),d)}
            assert len(cov)==N0*M
        out.append((nu,M,T,C0,W0,len(S)))
    return out

# Lemma box-cosets on random instances: chi(z)=c.z mod M with Theta columns in kernel.
random.seed(1); cnt=0
for trial in range(300):
    d=random.choice([1,2,3])
    Th=sp.Matrix(d,d,lambda i,j:random.randint(-4,4))
    if Th.det()==0: continue
    # kernel lattice containing Theta Z^d: take chi = projection Z^d -> Z^d/Theta Z^d composed with a cyclic quotient.
    # Simple: M=|det|, chi(z)=c.z mod M with c a row s.t. c*Theta == 0 mod M: use c = row of adj(Theta) combination
    M=abs(int(Th.det())); A=Th.adjugate()
    r=[random.randint(-3,3) for i in range(d)]
    c=[sum(r[i]*A[i,j] for i in range(d))%M for j in range(d)]
    if M==0: continue
    g=math.gcd(M,*c)
    if g!=1: continue  # need surjectivity
    assert all(sum(c[s]*Th[s,col] for s in range(d))%M==0 for col in range(d))
    T=1+max(sum(abs(x) for x in Th.row(k)) for k in range(d))
    img={sum(c[s]*z[s] for s in range(d))%M for z in product(range(T),repeat=d)}
    assert len(img)==M; cnt+=1
print("box-cosets random instances passed:",cnt)
print(blowup([0,1,2,4],6,2,[7,13,19]))
print(blowup([0,1,2,3],4,3,[13]))
