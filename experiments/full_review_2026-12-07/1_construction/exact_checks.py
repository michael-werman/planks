# Exact checks (sympy rationals / Fractions) for packet 1_construction.
import itertools, sympy as sp
from fractions import Fraction as Fr
I=sp.I
# 1. Partial fractions + moment conditions + w_F = 1/prod(i-x_k), exact, rational x_k.
def check_pf(xs):
    d=len(xs)
    c=[sp.Integer(1)/sp.prod([xs[k]-xs[l] for l in range(d) if l!=k]) for k in range(d)]
    for e in range(d-1):
        assert sp.simplify(sum(c[k]*xs[k]**e for k in range(d)))==0, ("moment",e)
    # the e=d-1 moment must be 1 (so the O(z^-d) claim is sharp, not needed)
    assert sp.simplify(sum(c[k]*xs[k]**(d-1) for k in range(d)))==1
    w=sp.nsimplify(sum(c[k]/(I-xs[k]) for k in range(d)))
    rhs=1/sp.prod([I-x for x in xs])
    assert sp.simplify(sp.expand_complex(w-rhs))==0
    return True
xsets=[[sp.Rational(1,2),sp.Rational(-3)],[0,1,sp.Rational(-2,3)],[sp.Rational(1,3),-1,2,sp.Rational(5,7)],[0,1,2,3,-5]]
print("pf/moments:",[check_pf(x) for x in xsets])
# 2. i + cot t = e^{it}/sin t (symbolic)
t=sp.symbols('t',real=True)
print("i+cot = e^{it}/sin:",sp.simplify(sp.expand_complex(I+sp.cot(t)-sp.exp(I*t)/sp.sin(t)))==0)
# 3. Affine independence of moment-curve clusters (Lemma 1(i) conclusion) exactly, for small s, all d-subsets
def lifts(x): return (sp.re(1/(I-x)),sp.im(1/(I-x)))
def check_indep(xs,d,s,eta):
    pts=[]
    for x in xs:
        a=lifts(sp.Rational(x))
        pts.append([eta*sp.Rational(x)**e for e in range(1,d-1)]+[s*a[0],s*a[1]])
    for F in itertools.combinations(range(len(xs)),d):
        M=sp.Matrix([[*pts[k],1] for k in F])  # d x (d+1)
        assert M.rank()==d, F
    return True
print("indep d=3:",check_indep([0,1,-2,Fr(1,3)],3,sp.Rational(1,1000),sp.Rational(1,10)))
print("indep d=4:",check_indep([0,1,-2,Fr(1,3),3],4,sp.Rational(1,1000),sp.Rational(1,100)))
# 4. Projection identity in Lemma 1(ii) (symbolic, generic vectors)
n=3
X=sp.Matrix(sp.symbols('x0:3')); Y=sp.Matrix(sp.symbols('y0:3')); Pp=sp.Matrix(sp.symbols('p0:3'))
A=sp.Matrix(3,3,sp.symbols('a0:9')); Bm=sp.Matrix(3,3,sp.symbols('b0:9')); Id=sp.eye(3)
lhs=(Id-A)*(X-Y)-(Id-Bm)*(X-Pp); rhs=(Bm-A)*(X-Y)+(Id-Bm)*(Pp-Y)
print("proj identity:",sp.simplify(lhs-rhs)==sp.zeros(3,1))
# 5. Construction theorem: theta_k = pi b_k/N + theta0 in (0,pi), d-sums mod pi equally spaced.
def restricted_basis(A,N,d):
    return {sum(F)%N for F in itertools.combinations(A,d)}==set(range(N))
def check_constr(A,N,d):
    assert restricted_basis(A,N,d)
    th0=Fr(1,2*N)  # theta in units of pi; 0<th0<1/N
    th=[Fr(b,N)+th0 for b in A]
    assert all(0<x<1 for x in th) and len(set(th))==len(th)
    sums=sorted({(sum(F))%1 for F in itertools.combinations(th,d)})
    gaps=[sums[i+1]-sums[i] for i in range(len(sums)-1)]+[sums[0]+1-sums[-1]]
    return max(gaps)==Fr(1,N) and len(sums)==N
# brute force p_d(n) small and check
def p(d,n,Nmax):
    best=None
    for N in range(n,Nmax+1):
        for A in itertools.combinations(range(N),n):
            if restricted_basis(A,N,d): best=(N,A);break
    return best
for d,n in [(2,3),(2,4),(2,5),(3,4),(3,5),(2,6)]:
    N,A=p(d,n,sp.binomial(n,d))
    print("d,n,p_d(n),A,constr ok:",d,n,N,A,check_constr(A,N,d))
# 6. Corollary simplex spacing, exact in units of pi
for d in range(2,9):
    th=[Fr(2*k-1,2*(d+1)) for k in range(1,d+2)]
    assert all(0<x<1 for x in th)
    sums=sorted({sum(F)%1 for F in itertools.combinations(th,d)})
    gaps=[sums[i+1]-sums[i] for i in range(len(sums)-1)]+[sums[0]+1-sums[-1]]
    assert max(gaps)==Fr(1,d+1)==min(gaps), d
print("simplex spacing ok d=2..8")
# 7. ball membership: |1/(i-x)|^2 = sin^2 theta = 1/(1+x^2) <=1, exact
for x in [Fr(0),Fr(3),Fr(-7,2)]:
    v=1/(I-sp.Rational(x)); assert sp.simplify(sp.Abs(v)**2-1/(1+sp.Rational(x)**2))==0
print("lift norms ok")
