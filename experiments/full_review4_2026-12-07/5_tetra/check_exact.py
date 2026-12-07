# EXACT (Fractions/ints): s bracket, r_i bound on random boxes, ORD/INF/WIT inequalities on random points,
# and WIN on boxes at the extremal pencil (imports the certificate's exact.py read-only).
import sys, random
from fractions import Fraction as F
sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
import exact as E
random.seed(1)
# 1. s bracket: S_LO <= s <= S_HI using s^2=(2-sqrt2)/4 :  y<=s iff 2-4y^2>=0 and (2-4y^2)^2>=2
def le_s(y): w=2-4*y*y; return w>=0 and w*w>=2
def ge_s(y): w=2-4*y*y; return w<=0 or w*w<=2
print('S_LO<=s:',le_s(E.S_LO),' S_HI>=s:',ge_s(E.S_HI),' S_HI-S_LO<1e-30:',E.S_HI-E.S_LO<F(1,10**30),
      ' S_HI-S_LO>1e-31:',E.S_HI-E.S_LO>F(1,10**31))
# 2. r_i bound: random dyadic boxes, random rational points p in box: |St(p)-St(p0)|^2 <= r^2
def rnd(lo,hi): return lo+(hi-lo)*F(random.randint(0,1<<20),1<<20)
bad=0; worst=F(0)
for t in range(3000):
    c=[F(random.randint(-1<<12,1<<12),1<<12) for _ in range(2)]
    h=[F(1,1<<random.randint(1,10)) for _ in range(2)]
    if t%3==0: h[1]=F(0); c[1]=F(0)
    lo=[c[k]-h[k] for k in range(2)]; hi=[c[k]+h[k] for k in range(2)]
    den=1+E.minsq(lo[0],hi[0])+E.minsq(lo[1],hi[1])
    r=2/den*E.sqrt_up(h[0]**2+h[1]**2)
    u0=E.st(c[0],c[1])
    for _ in range(5):
        p=[rnd(lo[k],hi[k]) for k in range(2)]
        u=E.st(p[0],p[1]); d=[u[k]-u0[k] for k in range(3)]
        n2=E.dot(d,d)
        if n2>r*r: bad+=1
        if r>0: worst=max(worst,n2/(r*r))
print('r_i bound violations:',bad,' max |du|^2/r^2 =',float(worst))
# 3. WIN at the extremal pencil: p* = (0,0,0,0, 1, sqrt2-1, 0, -(sqrt2-1), 0) (a corner region of D).
# labelling c_k=q_k: c0=u1(+), c1=u3(+), c2=u2(+), c3=-u4  -> perm (0,2,1,3), signs (1,1,1,-1)
DEN=E.DEN
def box_at(pt,hw):
    lo=[];hi=[]
    LO=[0,-1,-1,-1,0,-1,0,-1,-1]
    for k,x in enumerate(pt):
        l=max(F(LO[k]),x-hw); h=min(F(1),x+hw)
        lo.append(int(l*DEN)//1); hi.append(-(-h*DEN//1))
    return lo,hi
g=F(14142135623,10**10)
ab=[]
for k in range(8):
    ab.append((g,F(1))); ab.append((F(1),g))
for (a3,lab) in ((F(4142135623,10**10),'u3=St(+a),u4=St(-a)'),):
    pt=[F(0)]*4+[F(1),a3,F(0),-a3,F(0)]
    for e in range(3,10):
        lo,hi=box_at(pt,F(1,1<<e))
        C=E.Cell(lo,hi)
        print('pencil box half-width 2^-%d (clipped to D): check_win ='%e, E.check_win(C,[0,2,1,3],[1,1,1,-1],ab),
              ' check_wit at centre x=0 :',E.check_wit(C,[F(0)]*3))
