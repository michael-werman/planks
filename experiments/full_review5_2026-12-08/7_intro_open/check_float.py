# FLOATING POINT checks
import math, random, itertools
import numpy as np
k2=(1+math.sqrt(1297))/36; kinf=(1+math.sqrt(577))/24
print('kappa2',k2,'2kappa2',2*k2,'kinf',kinf,'9pi/7',9*math.pi/7)
for d in range(2,8):
    k=lambda d:(lambda c:(c+math.sqrt(c*c+4))/2)((d-1)/(6*(2*d-1)))
    print(d,k(d),end='; ')
print()
h=1/math.sqrt(10+4*math.sqrt(2)); print('square h',h,16*h,16*math.sin(math.pi/12),math.sin(math.pi/12))
print('sin pi/18',math.sin(math.pi/18),'ratios',0.38307/math.sin(math.pi/8),0.31170/math.sin(math.pi/10))
# n^d sin(pi/2K) -> pi/2 d!
for d in (2,3):
    for n in (d+1,10,100,1000):
        K=math.comb(n,d); print(d,n,n**d*math.sin(math.pi/(2*K))/(math.pi/2*math.factorial(d)))
# chord identity dist(X,YZ) = |XY||XZ|/2 on unit circle
mx=0
for _ in range(10000):
    a,b,c=[random.uniform(0,2*math.pi) for _ in range(3)]
    X,Y,Z=[np.array([math.cos(t),math.sin(t)]) for t in (a,b,c)]
    u=Z-Y; n=np.array([-u[1],u[0]])/np.linalg.norm(u)
    mx=max(mx,abs(abs(np.dot(X-Y,n))-np.linalg.norm(X-Y)*np.linalg.norm(X-Z)/2))
print('chord identity max err',mx)
# covering radius of central lines on sphere (by dense sampling)
def covrad_lines(dirs,dim,N=400000):
    x=np.random.randn(N,dim); x/=np.linalg.norm(x,axis=1)[:,None]
    D=np.stack([np.sqrt(np.maximum(0,1-(x@e)**2)) for e in dirs],1)
    return D.min(1).max()
tet=[np.array(v)/math.sqrt(2) for v in [(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]]
print('FM regular tetrahedron 6 edge lines covrad ~',covrad_lines(tet,3),1/math.sqrt(2))
# lambda2(5) cluster: limit central lines
P=np.array([(0,0),(10**6,0),(686808,111689),(134167,-477248),(619207,-873598)],float)
ang=sorted((math.atan2(*(q-p)[::-1]))%math.pi for p,q in itertools.combinations(P,2))
gaps=[(ang[(i+1)%10]-ang[i])%math.pi for i in range(10)]
print('5-cluster largest gap',max(gaps),'sin(G/2)',math.sin(max(gaps)/2))
