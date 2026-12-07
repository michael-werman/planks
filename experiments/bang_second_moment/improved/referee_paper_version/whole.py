# floating point sanity check of the final inequality, d=2, grid estimate of rho (lower bound on rho)
import numpy as np, itertools, math
rng=np.random.default_rng(3)
g=np.linspace(-1,1,401); X,Y=np.meshgrid(g,g); M=X**2+Y**2<=1
pts=np.stack([X[M],Y[M]],1)
th=np.linspace(0,2*np.pi,2000,endpoint=False); pts=np.vstack([pts,np.stack([np.cos(th),np.sin(th)],1)])
minmargin=1e9
for trial in range(300):
    n=rng.integers(3,7); d=2
    r=np.sqrt(rng.uniform(size=n)); a=rng.uniform(0,2*np.pi,n)
    P=np.stack([r*np.cos(a),r*np.sin(a)],1)
    D=np.full(len(pts),np.inf)
    for i,j in itertools.combinations(range(n),2):
        t=P[j]-P[i]; nv=np.array([-t[1],t[0]]); nv/=np.linalg.norm(nv)
        D=np.minimum(D,abs((pts-P[i])@nv))
    eps=D.max(); K=math.comb(n,d); theta=(n-d)/(n*(d-1))
    lhs=K*eps-1/(K*eps); rhs=(1-eps**2-2*eps**3)/(6*(2+theta))
    minmargin=min(minmargin,lhs-rhs)
print("min lhs-rhs",minmargin)
