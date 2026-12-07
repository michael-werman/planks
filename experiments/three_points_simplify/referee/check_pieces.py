# Exact vertex enumeration of pieces I-IV (in the simplex, normalised) and check of eq:sixarc-G at all vertices.
from fractions import Fraction as F
from itertools import combinations
def solve(A,b):
    n=len(A[0]); M=[[F(x) for x in row]+[F(bb)] for row,bb in zip(A,b)]
    r=0; piv=[]
    for col in range(n):
        p=next((i for i in range(r,len(M)) if M[i][col]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        M[r]=[x/M[r][col] for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][col]!=0:
                f=M[i][col]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(col); r+=1
    if r<n: return None
    if any(all(x==0 for x in row[:-1]) and row[-1]!=0 for row in M): return None
    return [M[i][-1] for i in range(n)]
def e(i): v=[0]*6; v[i%6]=1; return v
def add(*vs): return [sum(x) for x in zip(*vs)]
def neg(v): return [-x for x in v]
def w(i): return add(e(i),e(i+1),e(i+2))
p,q,r,x,y,z=[e(i) for i in range(6)]
one=[1]*6
base=[(e(i),0) for i in range(6)]+[(add(w(0),neg(w(i))),0) for i in range(1,6)]+[(add(p,neg(r)),0)]
# h = 3p+2(y+z)-1 = 3p+2y+2z - sum t
h=add([3*a for a in p],[2*a for a in y],[2*a for a in z],neg(one))
pieces={
 'I':(base+[(add(q,neg(p)),0)],1),
 'II':(base+[(add(p,neg(q)),0),(h,0)],0),
 'III':(base+[(add(p,neg(q)),0),(add(q,neg(r)),0),(neg(h),0)],1),
 'IV':(base+[(add(p,neg(r)),0),(add(r,neg(q)),0),(neg(h),0)],2)}
dot=lambda a,t: sum(F(ai)*ti for ai,ti in zip(a,t))
def condG(t,k):
    tau=t[k%6]; out=[6*tau>=1]
    for j in (k-2,k-1,k):
        W=sum(t[(j+m)%6] for m in range(3))
        out+= [3*W<=6*tau+1, tau+2*W>=1, 3*tau+W>=1]
    return all(out)
allok=True
for name,(cons,k) in pieces.items():
    verts=set()
    for S in combinations(cons,5):
        A=[one]+[a for a,_ in S]; b=[1]+[bb for _,bb in S]
        t=solve(A,b)
        if t is None: continue
        if all(dot(a,t)>=bb for a,bb in cons): verts.add(tuple(t))
    ok=all(condG(t,k) for t in verts)
    allok&=ok
    print(name,'k=',k,'#verts',len(verts),'all satisfy eq:sixarc-G:',ok)
print('ALL OK',allok)
