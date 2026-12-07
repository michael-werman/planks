# Exact (integer/Fraction) run of the construction in the proof of Prop B-blowup(b),
# and of Lemma box-cosets, on small seeds.
from itertools import combinations, product
from fractions import Fraction
from math import gcd, prod, factorial
import sympy as sp

def lcm(*xs):
    r=1
    for x in xs: r=r*x//gcd(r,x)
    return r

def is_seed(A,N,d):
    return {sum(c)%N for c in combinations(A,d)}==set(range(N))

def run(A,N0,d,nus_extra=2):
    n0=len(A); assert is_seed(A,N0,d)
    J={}
    for c in combinations(range(1,n0+1),d):
        r=sum(A[j-1] for j in c)%N0
        J.setdefault(r,c)
    V={}; DJ=[]
    for r,c in J.items():
        Vm=sp.Matrix(d,d,lambda k,s: c[s]**k)
        V[r]=Vm; DJ.append(abs(Vm.det()))
    W0=lcm(N0,factorial(d-1),*DJ)
    Ups=sp.diag(*range(d))
    C0=1+W0*max(sum(abs(x) for x in (Vm.inv()*Ups*Vm).row(k)) for Vm in V.values() for k in range(d))
    for nu in [1+W0*i for i in range(nus_extra)]:
        a=[nu+k*W0 for k in range(d)]
        assert all(gcd(a[i],a[j])==1 for i in range(d) for j in range(i+1,d))
        M=prod(a); assert gcd(M,N0)==1
        # g_j via CRT
        g={j:int(sp.ntheory.modular.crt(a,[j**k % a[k] for k in range(d)])[0]) if d>1 or True else None for j in range(1,n0+1)}
        T=0
        for r,c in J.items():
            Vm=V[r]; Th=Vm.inv()*sp.diag(*a)*Vm
            assert all(x.is_integer for x in Th) and Th.det()==M
            T=max(T,1+max(sum(abs(x) for x in Th.row(k)) for k in range(d)))
            # kernel check
            for s in range(d):
                col=Th.col(s)
                assert sum(int(col[t])*g[c[t]] for t in range(d))%M==0
        assert T<=nu+C0
        X={j:{(i*g[j])%M for i in range(T)} for j in g}
        for r,c in J.items():
            ss={0}
            for j in c: ss={(u+v)%M for u in ss for v in X[j]}
            assert ss==set(range(M)), (r,c)
        # lift
        S={(A[j-1]%N0,x) for j in X for x in X[j]}
        NM=N0*M
        # map via CRT to Z_{N0 M}
        Sz={int(sp.ntheory.modular.crt([N0,M],[u,v])[0])%NM for (u,v) in S}
        assert len(Sz)==len(S)
        cov=is_seed(sorted(Sz),NM,d) if len(Sz)<=200 else None
        print(f"d={d} seed={A} mod {N0}: W0={W0} C0={C0} nu={nu} a={a} M={M} T={T} |S|={len(S)} n0*T={n0*T} NM={NM} lifted covers:{cov}")

run([0,1,2],3,2,nus_extra=3)
run([0,1,2,3],4,3,nus_extra=1)
run([0,1,3],4,2,nus_extra=2) if is_seed([0,1,3],4,2) else print("[0,1,3] not seed mod 4")
