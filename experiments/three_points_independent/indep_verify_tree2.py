# FLOATING POINT validation of the proof's decision tree on random triangles in the unit disc.
# Not part of the proof. For each triangle: compute angles A,B,C, signed offsets c_j, theta_j=asin(c_j);
# run the case tree; check (i) the chosen region's inequalities hold (parametric), (ii) an explicit
# point x on the circle realises distance >= 1/2 - 1e-9 to all three side lines.
import math, random, sys
PI=math.pi
def r(t):
    if t>PI/6+1e-13: return None
    return math.acos(max(-1,min(1,0.5+math.sin(t))))
# labels: 0=A,1=B,2=C; side j opposite vertex j.
def reg_conds(g,th,V,s):
    # region E_V (s=+1) or W_V (s=-1); formulas of E_A with cyclic relabel V->0
    a=V;b=(V+1)%3;c=(V+2)%3
    ra=r(s*th[a]); rb=r(-s*th[b]); rc=r(-s*th[c])
    if None in (ra,rb,rc): return None
    return [ra+rb-g[c], ra+rc-g[b], rb+rc-(g[b]+g[c])]
def ok(g,th,V,s,tol=1e-12):
    cs=reg_conds(g,th,V,s)
    return cs is not None and min(cs)>=-tol
# --- tree on parameters (g,th); returns (V,s) in ORIGINAL labels
def perm_apply(p,g,th):
    # new label i corresponds to old label p[i]
    return [g[p[i]] for i in range(3)],[th[p[i]] for i in range(3)]
def tree_OinT(g,th):
    # all th>=0
    A=max(range(3),key=lambda i:g[i])
    # relabel so A->0 with cyclic order kept? need B,C both orders; use reflection-symmetric logic directly
    B=(A+1)%3; C=(A+2)%3
    t=th
    if g[B]<=PI/3+1e-15 and g[C]<=PI/3+1e-15:
        if t[A]<=PI/6: return (A,1),'T-I-a'
        return ((B,1) if t[B]<=t[C] else (C,1)),'T-I-b'
    # two angles > pi/3: A and the larger of B,C
    X=B if g[B]>PI/3 else C; Y=C if X==B else B   # Y has angle < pi/3
    if t[A]<=PI/6 and t[X]<=PI/6:
        if ok(g,th,A,1): return (A,1),'T-II-a'
        return (X,1),'T-II-a2'
    if t[A]>PI/6: return (X,1),'T-II-b'
    return (A,1),'T-II-c'
def tree_oneneg(g,th,a):
    # th[a]<0<=others ; b,c the others (cyclic)
    b=(a+1)%3;c=(a+2)%3
    eta=-th[a]; p,q=th[b],th[c]
    if g[a]>=PI/3: return (a,1),'N-I'
    def caseII(Bb,qq):   # angle at the other vertex <= pi/3 ; qq = theta of side opposite the third vertex
        if qq>PI/6: return (a,1)
        if ok(g,th,Bb,-1): return (Bb,-1)
        if ok(g,th,a,1): return (a,1)
        return (Bb,1)
    if g[c]<=PI/3: return caseII(b,q),'N-II'
    if g[b]<=PI/3: return caseII(c,p),'N-IIm'
    if p>PI/6 or q>PI/6: return (a,1),'N-III-big'
    if ok(g,th,a,1): return (a,1),'N-III-EA'
    if eta>=max(p,q):
        return ((b,-1) if ok(g,th,b,-1) else (c,-1)),'N-III-1'
    if eta<=min(p,q):
        return ((b,1) if ok(g,th,b,1) else (c,1)),'N-III-2'
    if p<eta<q:
        return ((b,1) if ok(g,th,b,1) else (c,-1)),'N-III-3'
    return ((c,1) if ok(g,th,c,1) else (b,-1)),'N-III-3m'
def tree(g,th):
    neg=[i for i in range(3) if th[i]<0]; pos=[i for i in range(3) if th[i]>0]
    if not neg: return tree_OinT(g,th)
    if not pos:
        (V,s),lab=tree_OinT(g,[-x for x in th]); return (V,-s),lab+'*'
    if len(neg)==1: return tree_oneneg(g,th,neg[0])
    (V,s),lab=tree_oneneg(g,[-x for x in th],pos[0]); return (V,-s),lab+'*'
# --- geometry
def tri_params(P):
    # make ccw
    (x1,y1),(x2,y2),(x3,y3)=P
    if (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1)<0: P=[P[0],P[2],P[1]]
    A,B,C=P
    def ang(V,U,W):
        u=(U[0]-V[0],U[1]-V[1]); w=(W[0]-V[0],W[1]-V[1])
        return math.acos(max(-1,min(1,(u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w))))
    g=[ang(A,B,C),ang(B,C,A),ang(C,A,B)]
    sides=[(B,C,A),(C,A,B),(A,B,C)]  # side opposite vertex j: endpoints, opposite vertex
    n=[];cc=[]
    for (U,W,V) in sides:
        dx,dy=W[0]-U[0],W[1]-U[1]; L=math.hypot(dx,dy)
        nx,ny=dy/L,-dx/L   # outward for ccw
        if nx*(V[0]-U[0])+ny*(V[1]-U[1])>0: nx,ny=-nx,-ny
        n.append((nx,ny)); cc.append(nx*U[0]+ny*U[1])
    return P,g,n,cc
def point_for(n,cc,V,s):
    sig=[0,0,0]; sig[V]=s; sig[(V+1)%3]=-s; sig[(V+2)%3]=-s
    cen=[(sig[j]*n[j][0],sig[j]*n[j][1]) for j in range(3)]
    rad=[math.acos(max(-1,min(1,sig[j]*cc[j]+0.5))) for j in range(3)]
    best=None
    for ref in range(3):
        a0=math.atan2(cen[ref][1],cen[ref][0])
        ths=[]
        for j in range(3):
            t=math.atan2(cen[j][1],cen[j][0])
            while t<=a0-PI: t+=2*PI
            while t>a0+PI: t-=2*PI
            ths.append(t)
        Lft=max(ths[j]-rad[j] for j in range(3))
        x=(math.cos(Lft),math.sin(Lft))
        m=min(abs(n[j][0]*x[0]+n[j][1]*x[1]-cc[j]) for j in range(3))
        if best is None or m>best: best=m
    return best
def rand_pt():
    while True:
        mode=random.random()
        if mode<0.3:
            t=random.random()*2*PI; return (math.cos(t),math.sin(t))
        x,y=random.uniform(-1,1),random.uniform(-1,1)
        if x*x+y*y<=1: return (x,y)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
N=int(sys.argv[2]) if len(sys.argv)>2 else 200000
worst=9; labs={}; badparam=0
for it in range(N):
    m=random.random()
    if m<0.25:   # small triangle somewhere
        c=rand_pt(); s=10**random.uniform(-6,-1)
        P=[]
        for _ in range(3):
            while True:
                q=(c[0]+s*random.uniform(-1,1),c[1]+s*random.uniform(-1,1))
                if q[0]**2+q[1]**2<=1: break
            P.append(q)
    else:
        P=[rand_pt() for _ in range(3)]
    area=abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[1][1]-P[0][1])*(P[2][0]-P[0][0]))
    if area<1e-14: continue
    P,g,n,cc=tri_params(P)
    th=[math.asin(max(-1,min(1,x))) for x in cc]
    (V,s),lab=tree(g,th)
    labs[lab]=labs.get(lab,0)+1
    if not ok(g,th,V,s,1e-9): badparam+=1; print('PARAM FAIL',lab,g,th,reg_conds(g,th,V,s))
    d=point_for(n,cc,V,s)
    if d<worst: worst=d; wl=(lab,P)
print('worst realised min distance',worst,wl)
print('param failures',badparam)
print(labs)
