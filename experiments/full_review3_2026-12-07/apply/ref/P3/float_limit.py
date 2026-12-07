# FLOATING POINT sanity check (not a certificate): rho_{Omega',d-1}(P_s) for small s vs R_{E0}(Omega') sin(pi/2N),
# Omega' = box [-A1,A1]x...  containing the unit ball, sampled on a grid (a lower estimate of the max).
import numpy as np, itertools, math
def pts(d,b,N,s,eta=None):
    th=[math.pi*x/N+math.pi/(2*N) for x in b]; xs=[-1/math.tan(t) for t in th]
    if eta is None:
        m=max(sum(x**(2*i) for i in range(1,d-1)) for x in xs) if d>2 else 0
        eta=0.5/math.sqrt(m) if m>0 else 1.0
    P=[]
    for x in xs:
        z=s/(1j-x)
        P.append([eta*x**i for i in range(1,d-1)]+[z.real,z.imag])
    return np.array(P)
def rho(P,grid):
    d=P.shape[1]; best=np.full(len(grid),np.inf)
    for F in itertools.combinations(range(len(P)),d):
        Q=P[list(F)]; M=Q[1:]-Q[0]
        nrm=np.linalg.svd(M)[2][-1]  # normal of hyperplane
        best=np.minimum(best,np.abs((grid-Q[0])@nrm))
    return best.max()
for d,b,N,A in [(2,[0,1,2],3,(1.5,1.0)),(3,[0,1,2,3],4,(2.0,1.2,1.0))]:
    ax=[np.linspace(-a,a,41 if d==3 else 401) for a in A]
    grid=np.array(list(itertools.product(*ax)))
    # E0 = R^{d-2} x {0}: distance = norm of last two coords
    RE0=np.sqrt(A[-1]**2+A[-2]**2)
    for s in [1e-2,1e-3,1e-4]:
        print(d,N,s,round(rho(pts(d,b,N,s),grid),5),"bound",round(RE0*math.sin(math.pi/(2*N)),5))
