# FLOATING POINT. rho(P) = max_{x in unit disc} min_i dist(x, L_i) for the lines spanned by a point set P.
# Exact candidate enumeration (in floating point): f(x)=min_i |u_i.x-c_i| is concave piecewise affine on each cell of
# the arrangement, so its max over the disc is attained at
#   (a) a point equidistant from three lines (vertex of the subdivision of the open disc), or
#   (b) a point of the circle where two distances are equal (circle meets a bisector), or
#   (c) a point of the circle where one affine piece is maximal on the circle: x = +-u_i.
# (Intersections of lines give f=0 and are irrelevant.)  Cross-checked against grids in test_rho().
import numpy as np, itertools

def lines_of(P):
    P=np.asarray(P,float); L=[]
    for j,k in itertools.combinations(range(len(P)),2):
        d=P[k]-P[j]; n=np.hypot(*d)
        if n<1e-15: continue
        u=np.array([-d[1],d[0]])/n; L.append((u,u@P[j]))
    return L

def fmin(L,X):
    X=np.atleast_2d(X)
    return np.min(np.abs(np.stack([X@u-c for u,c in L])),axis=0)

def candidates(L):
    C=[]
    m=len(L)
    for (u,c) in L: C+= [u,-u]
    for i,j in itertools.combinations(range(m),2):
        for s in (1,-1):
            a=L[i][0]-s*L[j][0]; b=L[i][1]-s*L[j][1]
            na=np.hypot(*a)
            if na<1e-14: continue
            a/=na; b/=na
            if abs(b)<=1:
                t=np.array([-a[1],a[0]]); h=np.sqrt(max(0,1-b*b))
                C+=[b*a+h*t,b*a-h*t]
    for i,j,k in itertools.combinations(range(m),3):
        for s2,s3 in itertools.product((1,-1),repeat=2):
            A=np.array([[*L[i][0],-1],[*L[j][0],-s2],[*L[k][0],-s3]]); b=np.array([L[i][1],L[j][1],L[k][1]])
            if abs(np.linalg.det(A))<1e-14: continue
            x=np.linalg.solve(A,b)[:2]
            if x@x<=1+1e-12: C.append(x/max(1,np.hypot(*x)))
    return np.array(C)

def rho(P,return_point=False):
    L=lines_of(P)
    C=candidates(L); v=fmin(L,C); k=np.argmax(v)
    return (v[k],C[k]) if return_point else v[k]

def rho_grid(P,n=1500):
    L=lines_of(P)
    g=np.linspace(-1,1,n); X,Y=np.meshgrid(g,g); M=X**2+Y**2<=1
    pts=np.c_[X[M],Y[M]]; th=np.linspace(0,2*np.pi,20*n,endpoint=False)
    pts=np.r_[pts,np.c_[np.cos(th),np.sin(th)]]
    return fmin(L,pts).max()

def test_rho(N=200,seed=1,n=1200):
    rng=np.random.default_rng(seed); worst=0
    for _ in range(N):
        r=np.sqrt(rng.random(3)); t=rng.random(3)*2*np.pi
        P=np.c_[r*np.cos(t),r*np.sin(t)]
        a=rho(P); b=rho_grid(P,n)
        if b>a+1e-9: print('GRID EXCEEDS CANDIDATES',P,a,b)
        worst=max(worst,a-b)
    print('test_rho: %d random triangles, candidate value - grid value <= %.2e (grid never exceeds candidates by >1e-9)'%(N,worst))

if __name__=='__main__':
    a=np.array([[np.cos(t),np.sin(t)] for t in (np.pi/2,np.pi/2+2*np.pi/3,np.pi/2+4*np.pi/3)])
    print('equilateral inscribed rho =',rho(a))
    test_rho()
