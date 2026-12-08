# EXACT (Fractions): polygon vertices of (sixarc-star); piece assignment of normalised t; large-arc case.
from fractions import Fraction as Fr
import itertools, random
random.seed(1)
# constraints a*c + b*s >= e  (as tuples)
cons=[(-1,Fr(1,2),0),(0,-1,-1),(12,0,1),(2,2,1),(6,1,1),(12,-3,-1)]  # c<=s/2, s<=1, 12c>=1, 2c+2s>=1, 6c+s>=1, 12c-3s>=-1
verts=set()
for (a1,b1,e1),(a2,b2,e2) in itertools.combinations(cons,2):
    det=Fr(a1)*b2-Fr(a2)*b1
    if det==0: continue
    c=(Fr(e1)*b2-Fr(e2)*b1)/det; s=(Fr(a1)*e2-Fr(a2)*e1)/det
    if all(a*c+b*s>=e for a,b,e in cons): verts.add((c,s))
print("polygon vertices:",sorted(verts))
def G(t,k):
    tau=t[k%6]
    if 6*tau<1: return False
    for m in (k-2,k-1,k):
        w=t[m%6]+t[(m+1)%6]+t[(m+2)%6]
        if not(3*w<=6*tau+1 and tau+2*w>=1 and 3*tau+w>=1): return False
    return True
def randT(D=60):
    cuts=sorted(random.randint(0,D) for _ in range(5))
    pts=[0]+cuts+[D]
    return [Fr(pts[i+1]-pts[i],D) for i in range(6)]
bad=0; counts={}
for it in range(300000):
    t=randT(random.choice([6,12,24,30,60,120]))
    if max(t)>=Fr(1,3):
        k=t.index(max(t))
        if not G(t,k): bad+=1; print("large arc fail",t)
        counts['L']=counts.get('L',0)+1
        continue
    # normalise: shift so w0 max, then reverse if t0<t2
    W=[t[i]+t[(i+1)%6]+t[(i+2)%6] for i in range(6)]
    i0=W.index(max(W)); u=t[i0:]+t[:i0]
    if u[0]<u[2]: u=[u[(2-i)%6] for i in range(6)]
    p,q,r,x,y,z=u
    Wu=[u[i]+u[(i+1)%6]+u[(i+2)%6] for i in range(6)]
    assert Wu[0]==max(Wu) and p>=r
    h=3*p+2*(y+z)-1
    pieces=[]
    if q>=p: pieces.append(('I',1))
    if p>=q and h>=0: pieces.append(('II',0))
    if p>=q>=r and h<=0: pieces.append(('III',1))
    if p>=r>=q and h<=0: pieces.append(('IV',2))
    assert pieces
    for nm,k in pieces:
        counts[nm]=counts.get(nm,0)+1
        if not G(u,k): bad+=1; print("fail",nm,u)
print("counts",counts,"failures",bad)
# remark points
for t in [[Fr(1,3),0,Fr(1,3),0,Fr(1,3),0],[Fr(1,6)]*6,[Fr(1,3),Fr(1,6),Fr(1,6),Fr(1,3),0,0]]:
    p,q,r,x,y,z=t; print(t,"h=",3*p+2*(y+z)-1,[k for k in range(6) if G(t,k)])
