# FLOATING POINT exploration: random t in simplex; max_k min_j F^j_k >= 1/4 ; and geometric check of distances.
import random, math
s=lambda u: math.sin(math.pi*u)
def Fs(t,k):
    T=lambda i:t[i%6]
    return (s(T(k)/2)*s(T(k)/2+T(k+1)+T(k+2)), s(T(k)/2)*s(T(k)/2+T(k-1)+T(k-2)), s(T(k)/2+T(k-1))*s(T(k)/2+T(k+1)))
worst=9
random.seed(1)
for _ in range(300000):
    a=[random.random()**random.choice([1,3,8]) for _ in range(6)]
    if random.random()<0.3: a[random.randrange(6)]=0
    S=sum(a); t=[x/S for x in a]
    worst=min(worst,max(min(Fs(t,k)) for k in range(6)))
print('min over samples of max_k min_j F (float):',worst)
# geometric check of distance formula
def pt(a): return (math.cos(2*math.pi*a),math.sin(2*math.pi*a))
def dist(X,P,Q):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; return abs((X[0]-P[0])*dy-(X[1]-P[1])*dx)/math.hypot(dx,dy)
err=0
for _ in range(20000):
    a=[random.random() for _ in range(6)]; S=sum(a); t=[x/S for x in a]
    ang=[sum(t[:i]) for i in range(6)]
    P=[pt(u) for u in ang]
    for k in range(6):
        M=pt(ang[k]+t[k]/2)
        d=[dist(M,P[k],P[(k+3)%6]),dist(M,P[(k+1)%6],P[(k-2)%6]),dist(M,P[(k+2)%6],P[(k-1)%6])]
        f=Fs(t,k)
        err=max(err,max(abs(d[j]-2*f[j]) for j in range(3)))
print('max |dist - 2F| (float):',err)
