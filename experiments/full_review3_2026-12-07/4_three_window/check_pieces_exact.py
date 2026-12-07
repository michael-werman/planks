# EXACT check (Fractions): vertex enumeration of pieces I-IV of Prop three, and of the sine-product polygon.
from fractions import Fraction as F
from itertools import combinations
def solve(A,b):
    n=len(A); M=[row[:]+[bb] for row,bb in zip(A,b)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]/M[c][c]; M[r]=[a-f*bq for a,bq in zip(M[r],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
def vertices(ineqs,eqs,n):
    # ineqs: list of (a,b) meaning a.x >= b ; eqs: (a,b) a.x == b
    V=set()
    for S in combinations(range(len(ineqs)),n-len(eqs)):
        A=[e[0] for e in eqs]+[ineqs[i][0] for i in S]; b=[e[1] for e in eqs]+[ineqs[i][1] for i in S]
        x=solve([list(map(F,r)) for r in A],list(map(F,b)))
        if x is None: continue
        if all(sum(F(a)*xi for a,xi in zip(aa,x))>=bb for aa,bb in ineqs): V.add(tuple(x))
    return V
# sine-product polygon in (c,s): c<=s/2, s<=1, 12c>=1, 2c+2s>=1, 6c+s>=1, 3s<=12c+1
P=[((-2,1),0),((0,-1),-1),((12,0),1),((2,2),1),((6,1),1),((12,-3),-1)]
Vp=vertices(P,[],2); print("polygon vertices:",sorted(Vp))
claimed={(F(1,6),F(1,3)),(F(1,10),F(2,5)),(F(1,12),F(1,2)),(F(1,12),F(2,3)),(F(1,6),F(1)),(F(1,2),F(1))}
print("match claimed:",Vp==claimed, "0<c<=s-c<1 at all:",all(0<c<=s-c<1 for c,s in Vp))
import sympy as sp
for c,s in sorted(Vp):
    val=sp.nsimplify(sp.sin(sp.pi*sp.Rational(c))*sp.sin(sp.pi*sp.Rational(s-c)))
    print((c,s),sp.simplify(sp.expand_trig(val)-sp.Rational(1,4))==0 or sp.simplify(val))
# pieces. t=(p,q,r,x,y,z), indices 0..5
def e(i): v=[0]*6; v[i%6]=1; return v
def add(*vs): return [sum(c) for c in zip(*vs)]
def neg(v): return [-a for a in v]
def blk(i): return add(e(i),e(i+1),e(i+2))
base=[(e(i),0) for i in range(6)]+[(add(blk(0),neg(blk(i))),0) for i in range(1,6)]+[(add(e(0),neg(e(2))),0)]
eqs=[([1]*6,1)]
h=[3,0,0,0,2,2]  # h = 3p+2(y+z)-1 ; h>=0 <=> h.x>=1
pieces={'I':(base+[(add(e(1),neg(e(0))),0)],1),
        'II':(base+[(add(e(0),neg(e(1))),0),(h,1)],0),
        'III':(base+[(add(e(0),neg(e(1))),0),(add(e(1),neg(e(2))),0),(neg(h),-1)],1),
        'IV':(base+[(add(e(0),neg(e(2))),0),(add(e(2),neg(e(1))),0),(neg(h),-1)],2)}
dot=lambda a,x: sum(F(ai)*xi for ai,xi in zip(a,x))
for name,(ineq,k) in pieces.items():
    V=vertices(ineq,eqs,6); ok=True; minslack=None
    for x in V:
        tau=x[k]
        for wi in (k,k-1,k-2):
            w=dot(blk(wi),x)
            sl=[6*tau-1, 6*tau+1-3*w, tau+2*w-1, 3*tau+w-1]
            m=min(sl); minslack=m if minslack is None else min(minslack,m)
            if m<0: ok=False; print("FAIL",name,x,wi,sl)
    print(f"piece {name}: k={k}, {len(V)} vertices, eq(sixarc-G) holds at all: {ok}, min slack {minslack}")
# Sub-claims in III/IV: w1>=1/2, p<=1/3, q+r>=x+y+z
for name in ('III','IV'):
    V=vertices(pieces[name][0],eqs,6)
    print(name,"w1>=1/2:",all(dot(blk(1),x)>=F(1,2) for x in V),"p<=1/3:",all(x[0]<=F(1,3) for x in V),
          "q+r>=x+y+z:",all(x[1]+x[2]>=x[3]+x[4]+x[5] for x in V))
# Remark points
for t,names in [((F(1,3),0,F(1,3),0,F(1,3),0),'II'),((F(1,6),)*6,'I,II'),((F(1,3),F(1,6),F(1,6),F(1,3),0,0),'II,III,IV')]:
    t=tuple(map(F,t)); inn=[n for n,(ineq,k) in pieces.items() if all(dot(a,t)>=b for a,b in ineq)]
    print("remark point",t,"in",inn,"claimed",names)
