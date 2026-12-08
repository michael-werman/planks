from fractions import Fraction as Fr
import itertools, random
from math import sin,pi
# polygon: c<=s/2, s<=1, 12c>=1, 2c+2s>=1, 6c+s>=1, 3s<=12c+1   as a*c+b*s<=r
H=[(1,Fr(-1,2),0),(0,1,1),(-12,0,-1),(-2,-2,-1),(-6,-1,-1),(-12,3,1)]
V=set()
for (a1,b1,r1),(a2,b2,r2) in itertools.combinations(H,2):
    det=a1*b2-a2*b1
    if det==0: continue
    c=Fr(r1*b2-r2*b1,1)/det; s=Fr(a1*r2-a2*r1,1)/det
    if all(a*c+b*s<=r for a,b,r in H): V.add((c,s))
print(sorted(V))
S=lambda u: sin(pi*u)
def F(t,k):
    g=lambda i:t[i%6]
    tk=g(k)
    return (S(tk/2)*S(tk/2+g(k+1)+g(k+2)), S(tk/2)*S(tk/2+g(k-1)+g(k-2)), S(tk/2+g(k-1))*S(tk/2+g(k+1)))
def inG(t,k): return min(F(t,k))>=0.25-1e-12
def lin(t,k):
    tau=t[k%6]; w=lambda i: t[i%6]+t[(i+1)%6]+t[(i+2)%6]
    if 6*tau<1-1e-12: return False
    for W in (w(k-2),w(k-1),w(k)):
        if not (3*W<=6*tau+1+1e-12 and tau+2*W>=1-1e-12 and 3*tau+W>=1-1e-12): return False
    return True
random.seed(1); bad=0; worst=1
for it in range(300000):
    x=[random.expovariate(1) for _ in range(6)]
    if random.random()<0.3:
        for i in random.sample(range(6),random.randint(1,3)): x[i]=0
    sm=sum(x); t=[y/sm for y in x]
    best=max(min(F(t,k)) for k in range(6)); worst=min(worst,best)
    if max(t)>=1/3: continue
    # normalise: rotate so w0 max, then reflect if t0<t2
    ws=[t[i]+t[(i+1)%6]+t[(i+2)%6] for i in range(6)]
    i0=ws.index(max(ws)); t=t[i0:]+t[:i0]
    if t[0]<t[2]: t=[t[(2-i)%6] for i in range(6)]
    p,q,r,x_,y,z=t; h=3*p+2*(y+z)-1
    if q>=p: k=1
    elif h>=0: k=0
    elif q>=r: k=1
    else: k=2
    if not lin(t,k): bad+=1
    if not inG(t,k): bad+=1000
print("bad",bad,"worst max_k min F",worst)
