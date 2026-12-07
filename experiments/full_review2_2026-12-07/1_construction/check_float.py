# FLOATING-POINT exploration (not a certificate): rho(P_s) of the moment-curve
# construction vs the predicted limit sin(G/2). Max over ball estimated by sampling.
import numpy as np, itertools, math
def pts(theta,d,s,eta):
    x=-1/np.tan(theta)
    P=[]
    for xk in x:
        base=[eta*xk**e for e in range(1,d-1)]
        z=s/(1j-xk); P.append(base+[z.real,z.imag])
    P=np.array(P); assert (np.linalg.norm(P,axis=1)<=1).all(); return P
def hyper(Q):
    d=Q.shape[1]; M=Q[1:]-Q[0]; nrm=np.linalg.svd(M)[2][-1]; return nrm, nrm@Q[0]
def rho(P,d,samples):
    H=[hyper(P[list(F)]) for F in itertools.combinations(range(len(P)),d)]
    N=np.array([h[0] for h in H]); b=np.array([h[1] for h in H])
    D=np.abs(samples@N.T-b); return D.min(axis=1).max()
rng=np.random.default_rng(0)
def sample(d,M):
    g=rng.normal(size=(M,d)); g/=np.linalg.norm(g,axis=1)[:,None]
    r=rng.random(M)**(1/d); r[:M//2]=1.0; return g*r[:,None]
cases=[(2,[ (k-0.5)*math.pi/3 for k in (1,2,3)],math.pi/3,"simplex d=2"),
       (3,[ (k-0.5)*math.pi/4 for k in (1,2,3,4)],math.pi/4,"simplex d=3"),
       (2,[math.pi*b/6+math.pi/12 for b in (0,1,2,4)],math.pi/6,"thm d=2 n=4 N=6"),
       (3,[math.pi*b/9+math.pi/18 for b in (0,1,2,3,6)],math.pi/9,"thm d=3 n=5 N=9")]
for d,th,G,name in cases:
    th=np.array(th); x=-1/np.tan(th)
    eta=0.99*math.sqrt(0.5)/max(1e-9,max(np.linalg.norm([xk**e for e in range(1,d-1)]) for xk in x)) if d>2 else 1.0
    S=sample(d,400000 if d==3 else 100000)
    for s in (0.5,0.1,0.01,0.001):
        print(name,"s=",s,"rho~",round(rho(pts(th,d,s,eta),d,S),5),"pred",round(math.sin(G/2),5))
