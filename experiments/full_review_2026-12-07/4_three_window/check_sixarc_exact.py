# EXACT checks for Proposition prop:three (Fractions / sympy).
from fractions import Fraction as Fr
from itertools import combinations
import sympy as sp

def solve(A, b):
    # exact Gaussian elimination, returns solution or None if singular
    n = len(A); M = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [a - f*bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def vertices(ineqs, eqs, dim):
    # ineqs: list of (a, b) meaning a.x >= b ; eqs: list of (a,b) a.x == b
    V = set()
    need = dim - len(eqs)
    for S in combinations(range(len(ineqs)), need):
        A = [e[0] for e in eqs] + [ineqs[i][0] for i in S]
        b = [e[1] for e in eqs] + [ineqs[i][1] for i in S]
        x = solve(A, b)
        if x is None: continue
        if all(sum(Fr(a)*xx for a, xx in zip(ai, x)) >= bi for ai, bi in ineqs):
            V.add(tuple(x))
    return V

# 1. polygon of (eq:sixarc-star) plus c <= s/2, s <= 1, in (c,s)
ine = [((12,0),1), ((2,2),1), ((6,1),1), ((12,-3),-1), ((-2,1),0), ((0,-1),-1)]
V = vertices(ine, [], 2)
print("polygon vertices:", sorted(V))
claimed = {(Fr(1,6),Fr(1,3)),(Fr(1,10),Fr(2,5)),(Fr(1,12),Fr(1,2)),(Fr(1,12),Fr(2,3)),(Fr(1,6),1),(Fr(1,2),1)}
print("matches claimed:", V == claimed)
print("0<c<=s-c<1 at all vertices:", all(0 < c <= s-c < 1 for c, s in V))
for c, s in sorted(V):
    val = sp.nsimplify(sp.sin(sp.pi*sp.Rational(c))*sp.sin(sp.pi*sp.Rational(s-c)))
    print("  vertex", (c, s), "sigma(c)sigma(s-c) =", sp.simplify(sp.expand_trig(val)), sp.N(val, 20))

# 2. formal check of F^j_k formulas and symmetry claims (exact symbolic)
T = sp.symbols('t0:6')
def t(i): return T[i % 6]
def F(j, k, tt):
    tk = tt(k)
    if j == 1: return (tk/2, tk/2 + tt(k+1) + tt(k+2))
    if j == 2: return (tk/2, tk/2 + tt(k-1) + tt(k-2))
    return (tk/2 + tt(k-1), tk/2 + tt(k+1))
# argument sums are windows w_k, w_{k-2}, w_{k-1}
w = lambda i, tt=t: tt(i)+tt(i+1)+tt(i+2)
ok = all(sp.simplify(sum(F(1,k,t)) - w(k)) == 0 and sp.simplify(sum(F(2,k,t)) - w(k-2)) == 0
         and sp.simplify(sum(F(3,k,t)) - w(k-1)) == 0 for k in range(6))
print("argument sums = windows:", ok)
# arcs from M_k: direct computation with positions
for k in range(6):
    pos = [sum(T[:i]) for i in range(7)]  # P_i at position pos[i] (units of full turn), P_6 = P_0 + 1
    def P(i):
        i %= 6
        return pos[i]
    Mk = P(k) + T[k]/2
    def arc(i):  # ccw arc from M_k to P_i, reduced
        a = sp.expand(P(i) - Mk)
        return a
    # line P_k P_{k+3}: distances |M P_k| uses arc t_k/2, |M P_{k+3}|
    a1 = sp.expand((P(k+3) - Mk) % 1) if False else None
# reversal t_i -> t_{2-i}: F^1_k(t') == F^2_{2-k}(t) etc.
tr = lambda i: T[(2 - i) % 6]
ok2 = True
for k in range(6):
    for j, jj in [(1,2),(2,1),(3,3)]:
        A = sorted(map(sp.expand, F(j, k, tr)), key=str); B = sorted(map(sp.expand, F(jj, (2-k) % 6, t)), key=str)
        if A != B: ok2 = False; print("reversal mismatch", j, k, A, B)
print("reversal maps G_k to G_{2-k}:", ok2)
print("reversal maps w_i to w_{-i}:", all(sp.expand(w(i, tr) - w(-i)) == 0 for i in range(6)))

# 3. the four pieces: exact vertex enumeration, every linear condition of (eq:sixarc-G)
p,q,r,x,y,z = range(6)
def lin(coef):  # coef dict -> tuple
    v = [0]*6
    for i, c in coef.items(): v[i] += c
    return tuple(v)
base = [(lin({i:1}), 0) for i in range(6)]               # t >= 0
base += [(lin({p:1, x:-1}),0), (lin({p:1,q:1,x:-1,y:-1}),0), (lin({p:1,q:1,r:1,x:-1,y:-1,z:-1}),0),
         (lin({q:1,r:1,y:-1,z:-1}),0), (lin({r:1,z:-1}),0), (lin({p:1,r:-1}),0)]
eq = [(lin({i:1 for i in range(6)}), 1)]
h = (lin({p:3, y:2, z:2}), 1)  # h>=0  <=> 3p+2y+2z >= 1
hneg = (lin({p:-3, y:-2, z:-2}), -1)
pieces = {
 'I':   (base + [(lin({q:1,p:-1}),0)], 1),
 'II':  (base + [(lin({p:1,q:-1}),0), h], 0),
 'III': (base + [(lin({p:1,q:-1}),0), (lin({q:1,r:-1}),0), hneg], 1),
 'IV':  (base + [(lin({p:1,r:-1}),0), (lin({r:1,q:-1}),0), hneg], 2),
}
for name, (ine, k) in pieces.items():
    V = vertices(ine, eq, 6)
    bad = []
    for v in V:
        tau = v[k]
        conds = [6*tau >= 1]
        for i in [(k-2) % 6, (k-1) % 6, k]:
            W = v[i] + v[(i+1) % 6] + v[(i+2) % 6]
            conds += [3*W <= 6*tau + 1, tau + 2*W >= 1, 3*tau + W >= 1]
        if not all(conds): bad.append(v)
    print(f"piece {name} -> G_{k}: {len(V)} vertices, failures: {len(bad)}")
# coverage: normalised set minus union of pieces is empty (case split is propositional; sanity on random rationals)
import random
random.seed(1)
cnt = 0
for _ in range(20000):
    a = [Fr(random.randint(0, 30)) for _ in range(6)]
    S = sum(a)
    if S == 0: continue
    v = [ai/S for ai in a]
    # normalise: rotate so w_0 max, then reverse if t0<t2
    ws = [v[i]+v[(i+1)%6]+v[(i+2)%6] for i in range(6)]
    i0 = ws.index(max(ws)); v = v[i0:]+v[:i0]
    if v[0] < v[2]: v = [v[(2-i) % 6] for i in range(6)]
    P_,Q_,R_,X_,Y_,Z_ = v; H = 3*P_+2*(Y_+Z_)-1
    k = 1 if Q_ >= P_ else (0 if H >= 0 else (1 if Q_ >= R_ else 2))
    tau = v[k]
    good = 6*tau >= 1 and all(3*W <= 6*tau+1 and tau+2*W >= 1 and 3*tau+W >= 1
        for W in [v[i%6]+v[(i+1)%6]+v[(i+2)%6] for i in [k-2,k-1,k]])
    cnt += not good
print("random exact rational t (normalised), failures of (eq:sixarc-G):", cnt)
