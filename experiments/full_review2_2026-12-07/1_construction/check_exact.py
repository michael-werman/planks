# Exact checks (sympy rationals / Fractions) for packet 1_construction.
import itertools, random
from fractions import Fraction as Fr
import sympy as sp
random.seed(1)
I=sp.I
# 1. eq:pf and moment conditions, exact Gaussian rationals
for d in range(2,8):
    for trial in range(5):
        xs=set()
        while len(xs)<d: xs.add(sp.Rational(random.randint(-50,50),random.randint(1,9)))
        xs=list(xs)
        c=[1/sp.prod([xk-xl for xl in xs if xl!=xk]) for xk in xs]
        for e in range(d-1): assert sum(ck*xk**e for ck,xk in zip(c,xs))==0
        assert sum(ck*xk**(d-1) for ck,xk in zip(c,xs))==1
        lhs=sp.nsimplify(sp.expand(sum(ck/(I-xk) for ck,xk in zip(c,xs))))
        rhs=1/sp.prod([I-xk for xk in xs])
        assert sp.simplify(lhs-rhs)==0
print("1 ok: partial fractions + moment conditions, d=2..7")
# 2. i + cot t = e^{it}/sin t  (symbolic)
t=sp.symbols('t',real=True)
assert sp.simplify(sp.expand_complex(I+sp.cot(t)-sp.exp(I*t)/sp.sin(t)))==0
print("2 ok: i+cot = e^{i t}/sin")
# 3. Lemma (i): affine independence iff w != 0 (random rational data)
def rank_aff(pts):
    M=sp.Matrix([list(p-pts[0]) for p in pts[1:]]); return M.rank()
for (d,j) in [(3,2),(4,3),(4,2),(5,2),(3,1),(5,4)]:
    m=d-j+1
    for trial in range(4):
        ts=[sp.Matrix(j-1,1,[sp.Rational(random.randint(-9,9),random.randint(1,5)) for _ in range(j-1)]) for _ in range(j+1)]
        A=sp.Matrix.hstack(*[sp.Matrix([1]).col_join(tt) for tt in ts])  # (j) x (j+1)
        if A.rank()<j: continue
        c=A.nullspace()[0]
        a=[sp.Matrix([sp.Rational(random.randint(-9,9),random.randint(1,5)) for _ in range(m)]) for _ in range(j+1)]
        w=sum((c[i]*a[i] for i in range(j+1)),sp.zeros(m,1))
        s=sp.Rational(1,7)
        ys=[tt.col_join(s*aa) for tt,aa in zip(ts,a)]
        r=rank_aff(ys)
        assert (r==j)==(w!=sp.zeros(m,1)),(d,j)
        # force w=0: replace a_j so that sum c_i a_i = 0 (if c_j != 0)
        if c[j]!=0:
            a2=a[:j]+[-(sum((c[i]*a[i] for i in range(j)),sp.zeros(m,1)))/c[j]]
            ys2=[tt.col_join(s*aa) for tt,aa in zip(ts,a2)]
            assert rank_aff(ys2)<j
print("3 ok: (i) independence holds when w!=0, fails when w=0")
# 4. Lemma (ii): dist^2(x,M_s) -> dist^2(x,L_w), exact rational distances
def dist2(x,p,Bm):
    P=Bm*(Bm.T*Bm).inv()*Bm.T; r=(sp.eye(len(x))-P)*(x-p); return (r.T*r)[0]
d,j=4,3; m=2
ts=[sp.Matrix([0,0]),sp.Matrix([1,0]),sp.Matrix([0,1]),sp.Matrix([2,3])]
A=sp.Matrix.hstack(*[sp.Matrix([1]).col_join(tt) for tt in ts]); c=A.nullspace()[0]
a=[sp.Matrix([1,2]),sp.Matrix([-1,3]),sp.Matrix([2,-5]),sp.Matrix([1,1])]
w=sum((c[i]*a[i] for i in range(4)),sp.zeros(2,1)); assert w!=sp.zeros(2,1)
Lw=sp.Matrix([[1,0,0],[0,1,0],[0,0,w[0]],[0,0,w[1]]])
x=sp.Matrix([sp.Rational(1,3),-sp.Rational(1,2),sp.Rational(2,5),sp.Rational(1,7)])
lim=dist2(x,sp.zeros(4,1),Lw)
prev=None
for k in range(1,7):
    s=sp.Rational(1,10**k)
    ys=[tt.col_join(s*aa) for tt,aa in zip(ts,a)]
    Bm=sp.Matrix.hstack(*[ys[i]-ys[0] for i in range(1,4)])
    err=abs(dist2(x,ys[0],Bm)-lim)
    assert prev is None or err<prev; prev=err
print("4 ok: (ii) exact dist^2 error decreasing in s=10^-k; last err =",sp.N(prev,3))
# 5. Corollary: sums omitting one index, spacing pi/(d+1) mod pi (units of pi)
def maxgap(vals):  # vals in units of pi, mod 1
    v=sorted(set(Fr(x)%1 for x in vals));
    if len(v)==1: return Fr(1)
    gaps=[v[i+1]-v[i] for i in range(len(v)-1)]+[v[0]+1-v[-1]]; return max(gaps)
for d in range(2,12):
    th=[Fr(2*k-1,2*(d+1)) for k in range(1,d+2)]
    assert all(0<x<1 for x in th)
    sums=[sum(F) for F in itertools.combinations(th,d)]
    assert maxgap(sums)==Fr(1,d+1) and len(set(x%1 for x in sums))==d+1
print("5 ok: corollary gap pi/(d+1), d=2..11")
# 6. Construction theorem: brute-force largest N with n distinct residues whose
#    restricted d-sumset is Z_N; then theta_k=pi b_k/N+theta0 gives gap pi/N.
for d in (2,3):
    for n in range(d+1,d+5):
        best=None
        for N in range(1,len(list(itertools.combinations(range(n),d)))+1):
            for B in itertools.combinations(range(N),n) if n<=N else []:
                if len({sum(F)%N for F in itertools.combinations(B,d)})==N: best=(N,B);break
        N,B=best
        th0=Fr(1,2*N)  # in units of pi, 0<th0<1/N
        th=[Fr(b,N)+th0 for b in B]; assert all(0<x<1 for x in th) and len(set(th))==n
        sums=[sum(F) for F in itertools.combinations(th,d)]
        assert maxgap(sums)==Fr(1,N)
        print("  d=%d n=%d  N=p_d(n)=%d  B=%s  gap=pi/%d"%(d,n,N,B,N))
print("6 ok")
