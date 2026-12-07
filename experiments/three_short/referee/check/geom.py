# FLOATING POINT: random triangles in the disc; best arc midpoint (from chord endpoints) vs 1/2
import math,random
random.seed(5)
def rp():
    while True:
        a,b=random.uniform(-1,1),random.uniform(-1,1)
        if a*a+b*b<=1: 
            if random.random()<0.3: r=math.hypot(a,b); return (a/r,b/r) if r>0 else (1,0)
            return (a,b)
def chord(P,Q):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; A=dx*dx+dy*dy; B=2*(P[0]*dx+P[1]*dy); C=P[0]**2+P[1]**2-1
    D=math.sqrt(max(0,B*B-4*A*C)); return [math.atan2(P[1]+s*dy,P[0]+s*dx)%(2*math.pi) for s in ((-B-D)/(2*A),(-B+D)/(2*A))]
def dist(X,P,Q):
    return abs((Q[0]-P[0])*(P[1]-X[1])-(P[0]-X[0])*(Q[1]-P[1]))/math.hypot(Q[0]-P[0],Q[1]-P[1])
worst=9
for _ in range(200000):
    V=[rp() for _ in range(3)]
    area=(V[1][0]-V[0][0])*(V[2][1]-V[0][1])-(V[2][0]-V[0][0])*(V[1][1]-V[0][1])
    if abs(area)<1e-9: continue
    L=[(V[0],V[1]),(V[1],V[2]),(V[2],V[0])]
    ang=sorted(a for P,Q in L for a in chord(P,Q))
    best=0
    for i in range(6):
        a,b=ang[i],ang[(i+1)%6]+(2*math.pi if i==5 else 0)
        m=(a+b)/2; X=(math.cos(m),math.sin(m))
        best=max(best,min(dist(X,P,Q) for P,Q in L))
    worst=min(worst,best)
print("worst best-midpoint distance",worst)
