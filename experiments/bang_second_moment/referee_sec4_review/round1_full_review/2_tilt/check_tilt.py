# Floating-point exploration (NOT a certificate): d=2 sanity check of lem:tilt.
import random, math, itertools
from fractions import Fraction as Fr
random.seed(1)
def run(n):
    P=[]
    while len(P)<n:
        x,y=random.uniform(-1,1),random.uniform(-1,1)
        if x*x+y*y<=1: P.append((x,y))
    lines=[]
    for a,b in itertools.combinations(P,2):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
        u=(-dy/L,dx/L); m=u[0]*a[0]+u[1]*a[1]; lines.append((u,m))
    K=len(lines)
    # rho by grid + boundary (lower estimate of true rho)
    pts=[(r*math.cos(t),r*math.sin(t)) for r in [i/60 for i in range(61)] for t in [2*math.pi*j/720 for j in range(720)]]
    eps=max(min(abs(u[0]*x+u[1]*y-m) for u,m in lines) for x,y in pts)
    best=max((sum(abs(u[0]*math.cos(t)+u[1]*math.sin(t)) for u,m in lines),t) for t in [2*math.pi*j/20000 for j in range(20000)])
    S,t=best; v=(math.cos(t),math.sin(t))
    kap=[1-abs(u[0]*v[0]+u[1]*v[1]) for u,m in lines]
    return n,K,eps,eps*S,sum(kap),K-1/eps
for n in [3,4,5,7,10]:
    print(run(n))
# exact identity check: sum kappa_F = K - sum_indep cos  (with dependent F counted as 1)
cos=[Fr(1,3),Fr(0),Fr(5,7)]; dep=2; K=len(cos)+dep
assert sum(1-c for c in cos)+dep == K-sum(cos)
print("identity ok")
