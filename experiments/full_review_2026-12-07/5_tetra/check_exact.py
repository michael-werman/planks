# Exact checks (sympy rationals / Python Fractions) for packet 5_tetra.
import random, itertools
from fractions import Fraction as F
import sympy as sp

a,b,a0,b0 = sp.symbols('a b a0 b0', real=True)
def St(a,b):
    d = 1+a**2+b**2
    return (2*a/d, 2*b/d, (1-a**2-b**2)/d)

# 1. St is unit and conformal with factor 2/(1+a^2+b^2)
v = sp.Matrix(St(a,b))
print("1a |St|^2-1 =", sp.simplify(v.dot(v)-1))
J = v.jacobian([a,b])
G = sp.simplify(J.T*J - (2/(1+a**2+b**2))**2*sp.eye(2))
print("1b J^T J - (2/(1+|w|^2))^2 I =", G)
# chordal identity |St(w)-St(w0)|^2 = 4|w-w0|^2/((1+|w|^2)(1+|w0|^2))
w0 = sp.Matrix(St(a0,b0))
diff = sp.simplify((v-w0).dot(v-w0) - 4*((a-a0)**2+(b-b0)**2)/((1+a**2+b**2)*(1+a0**2+b0**2)))
print("1c chordal identity residual =", diff)
# inverse on z>=0: a=x/(1+z), b=y/(1+z), and a^2+b^2<=1 iff z>=0
print("1d a^2+b^2 at St:", sp.simplify((v[0]/(1+v[2]))**2+(v[1]/(1+v[2]))**2 - (a**2+b**2)))

# 2. radius bound r_i on random dyadic boxes, exact (compare squares)
def Stq(a,b):
    d = 1+a*a+b*b
    return (2*a/d, 2*b/d, (1-a*a-b*b)/d)
def minsq(lo,hi):
    return F(0) if lo<=0<=hi else min(lo*lo,hi*hi)
random.seed(1)
worst = F(0); n=0
for _ in range(20000):
    k = random.randint(0,8)
    ha = F(1,2**k)*random.choice([1,F(1,2)]); hb = F(1,2**random.randint(0,8))
    ca = F(random.randint(-2**10,2**10),2**10); cb = F(random.randint(-2**10,2**10),2**10)
    r2 = 4*(ha*ha+hb*hb)/(1+minsq(ca-ha,ca+ha)+minsq(cb-hb,cb+hb))**2
    u0 = Stq(ca,cb)
    for _ in range(5):
        pa = ca + ha*F(random.randint(-64,64),64); pb = cb + hb*F(random.randint(-64,64),64)
        u = Stq(pa,pb)
        d2 = sum((x-y)**2 for x,y in zip(u,u0))
        assert d2 <= r2, (ca,cb,ha,hb,pa,pb)
        if r2>0: worst = max(worst, d2/r2); n+=1
print("2  radius bound holds on", n, "exact samples; max |u-u0|^2/r^2 =", float(worst))

# 3. slack of (caps-G) at the regular pencil (sec:tetra claim), exact with sympy
s = sp.sin(sp.pi/8)
c = [sp.Matrix([sp.cos(k*sp.pi/4), sp.sin(k*sp.pi/4), 0]) for k in range(8)]
t = [s]*8
for k in range(8):
    for j,(g,gp) in [((k+1)%8,(sp.sqrt(2),1)), ((k+2)%8,(1,sp.sqrt(2)))]:
        vec = c[j]-g*c[k]-gp*c[(k+3)%8]
        lhs = g*t[k]+gp*t[(k+3)%8]-sp.sqrt(sp.simplify(vec.dot(vec)))
        sl = sp.nsimplify(sp.simplify(lhs - t[j] - sp.sqrt(2)*s))
        assert sl == 0, (k,j,sl)
print("3  slack = sqrt(2) sin(pi/8) exactly for all k in Z_8, j=k+1,k+2")
# labelling consistency c_k = zeta_k u_{iota(k)} with iota(k)=k mod 4, zeta=+1 (k<4), -1 (k>=4)
assert all(sp.simplify(c[k+4]+c[k]) == sp.zeros(3,1) for k in range(4))
print("3b c_{k+4} = -c_k")

# 4. normalised pencil: min |<ui,uj>| = 0 so a2 = 1 (pencil sits on boundary of D)
print("4  pencil pairwise |<q_i,q_j>|:", sorted(set(sp.nsimplify(abs(c[i].dot(c[j]))) for i in range(4) for j in range(i+1,4))))

# 5. run bookkeeping
tests = [137686,2272016,2923504,68782,8131320]
leaves = 13533308; boxes = 27066615
print("5  sum tests =", sum(tests), "== leaves:", sum(tests)==leaves, "; splits =", boxes-leaves, "; leaves-splits =", leaves-(boxes-leaves))

# 6. Lemma W(a) does not give mu=3/5 for K=4 (so (b) is needed): s+3/5 vs 4/5
print("6  s+3/5 =", sp.N(s+sp.Rational(3,5),20), " 2sqrtK/(K+1) =", sp.Rational(4,5))

# 7. (1-a^2)/(1+a^2) decreasing: derivative
print("7  d/da (1-a^2)/(1+a^2) =", sp.simplify(sp.diff((1-a**2)/(1+a**2),a)))
