# FLOATING POINT: (1) sixarc-G => F^j_k >= 1/4; (2) distance formulas vs direct geometry; (3) random triangles:
# best arc midpoint >= 1/2; (4) equality set exploration: min over t of phi(t)=max_k min_j 4F^j_k.
import math, random
random.seed(2)
S=lambda u: math.sin(math.pi*u)
def F(t,k):
    g=lambda i:t[i%6]
    return (S(g(k)/2)*S(g(k)/2+g(k+1)+g(k+2)), S(g(k)/2)*S(g(k)/2+g(k-1)+g(k-2)), S(g(k)/2+g(k-1))*S(g(k)/2+g(k+1)))
def Gcond(t,k):
    tau=t[k%6]
    if 6*tau<1: return False
    for m in (k-2,k-1,k):
        w=t[m%6]+t[(m+1)%6]+t[(m+2)%6]
        if not(3*w<=6*tau+1+1e-15 and tau+2*w>=1-1e-15 and 3*tau+w>=1-1e-15): return False
    return True
def rT():
    c=sorted(random.random() for _ in range(5)); p=[0]+c+[1]; return [p[i+1]-p[i] for i in range(6)]
worst=9
for _ in range(200000):
    t=rT()
    for k in range(6):
        if Gcond(t,k): worst=min(worst,min(F(t,k)))
print("(1) min F over sixarc-G region sampled:",worst)
def dist_line(X,A,B):
    ax,ay=A;bx,by=B;x,y=X
    return abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/math.hypot(bx-ax,by-ay)
def chords(tri):
    res=[]
    for i in range(3):
        A=tri[i];B=tri[(i+1)%3]
        dx,dy=B[0]-A[0],B[1]-A[1]
        a=dx*dx+dy*dy;b=2*(A[0]*dx+A[1]*dy);c=A[0]**2+A[1]**2-1
        r=math.sqrt(b*b-4*a*c);l1=(-b-r)/(2*a);l2=(-b+r)/(2*a)
        res.append(((A[0]+l1*dx,A[1]+l1*dy),(A[0]+l2*dx,A[1]+l2*dy)))
    return res
def rdisc():
    while True:
        x,y=random.uniform(-1,1),random.uniform(-1,1)
        if x*x+y*y<=1: return (x,y)
worst2=9; maxerr=0
for _ in range(20000):
    tri=[rdisc() for _ in range(3)]
    if random.random()<0.3: tri=[(0.3*x+0.7*math.cos(1),0.3*y+0.7*math.sin(1)) for x,y in tri]
    ch=chords(tri)
    angs=sorted(math.atan2(P[1],P[0])%(2*math.pi) for c in ch for P in c)
    best=0
    for i in range(6):
        a=angs[i];b=angs[(i+1)%6]+(2*math.pi if i==5 else 0)
        m=(a+b)/2;M=(math.cos(m),math.sin(m))
        best=max(best,min(dist_line(M,c[0],c[1]) for c in ch))
    worst2=min(worst2,best)
print("(3) min over random triangles of best arc-midpoint distance:",worst2)
# (2) formula check: build t from triangle and compare 2F with direct distances
def tfrom(tri):
    ch=chords(tri)
    # find ordering as in proof: chord A, others D,E
    ang=lambda P: math.atan2(P[1],P[0])%(2*math.pi)
    A,Ap=ch[0]; a0=ang(A); rel=lambda P:(ang(P)-a0)%(2*math.pi); ra=rel(Ap)
    o=[]
    for c in ch[1:]:
        P,Q=c
        if rel(P)<=ra: o.append((rel(P),rel(Q),c))
        else: o.append((rel(Q),rel(P),c))
    o.sort()
    pos=[0,o[0][0],o[1][0],ra,o[0][1],o[1][1]]
    assert all(pos[i]<=pos[i+1]+1e-12 for i in range(5)), pos
    t=[(pos[(i+1)]-pos[i])/(2*math.pi) for i in range(5)]+[(2*math.pi-pos[5])/(2*math.pi)]
    return t,[ (math.cos(a0+p),math.sin(a0+p)) for p in pos]
for _ in range(5000):
    tri=[rdisc() for _ in range(3)]
    t,P=tfrom(tri)
    for k in range(6):
        m=2*math.pi*(sum(t[:k])+t[k]/2); 
        A=math.atan2(P[0][1],P[0][0]); M=(math.cos(A+m),math.sin(A+m))
        d=[dist_line(M,P[k%6],P[(k+3)%6]),dist_line(M,P[(k+1)%6],P[(k-2)%6]),dist_line(M,P[(k+2)%6],P[(k-1)%6])]
        maxerr=max(maxerr,max(abs(d[j]-2*F(t,k)[j]) for j in range(3)))
print("(2) max |direct distance - 2F|:",maxerr)
