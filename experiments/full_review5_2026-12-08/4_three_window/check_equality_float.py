# FLOATING POINT: explore the set of t in T where the three chord lines have circle-covering radius = 1/2
# (max over unit circle of min distance), i.e. equality cases of Prop 5.1; and check Remark's three lines through b.
import math, random
random.seed(3)
def lines(t):
    pos=[0]
    for x in t[:5]: pos.append(pos[-1]+2*math.pi*x)
    P=[(math.cos(a),math.sin(a)) for a in pos]
    return [(P[k],P[k+3]) for k in range(3)]
def dl(X,A,B):
    return abs((B[0]-A[0])*(A[1]-X[1])-(A[0]-X[0])*(B[1]-A[1]))/math.hypot(B[0]-A[0],B[1]-A[1])
TH=[2*math.pi*i/1500 for i in range(1500)]
CS=[(math.cos(a),math.sin(a)) for a in TH]
def rho(t):
    W=[t[k]+t[k+1]+t[k+2] for k in range(3)]
    if min(W)<1e-9 or max(W)>1-1e-9: return 9
    L=lines(t); return max(min(dl(X,*l) for l in L) for X in CS)
def proj(t):
    t=[max(0,x) for x in t]; s=sum(t); return [x/s for x in t]
found=[]
for trial in range(60):
    c=sorted(random.random() for _ in range(5)); p=[0]+c+[1]; t=[p[i+1]-p[i] for i in range(6)]
    r=rho(t); step=0.05
    while step>1e-4:
        imp=False
        for _ in range(30):
            t2=proj([x+random.gauss(0,step) for x in t]); r2=rho(t2)
            if r2<r: t,r=t2,r2; imp=True
        if not imp: step/=2
    found.append((round(r,4),[round(x,3) for x in t]))
found.sort()
for f in found[:25]: print(f)
# Remark lines through b
b=(1,0); L=[(b,(b[0]+math.cos(a),math.sin(a))) for a in (0,math.pi/6,-math.pi/6)]
best=0
for i in range(400):
    for j in range(400):
        x,y=-1+2*i/399,-1+2*j/399
        if x*x+y*y<=1: best=max(best,min(dl((x,y),*l) for l in L))
print("lines through b, covering radius in disc (grid):",best)
X=(0.5,math.sqrt(3)/2); print([dl(X,*l) for l in L])
