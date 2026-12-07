# FLOATING POINT exploration of Lemma lem:tilt, plus an exact (Fraction) check of the bookkeeping identity.
import itertools, math, random
from fractions import Fraction
import numpy as np
random.seed(1); np.random.seed(1)

def hyperplane(F):
    F=np.array(F,float); d=F.shape[1]
    M=F[1:]-F[0]
    if np.linalg.matrix_rank(M,tol=1e-12)<d-1: return None
    _,_,Vt=np.linalg.svd(M); u=Vt[-1]; u/=np.linalg.norm(u)
    return u, float(u@F[0])

def rho(P,d,N):
    X=np.random.randn(N,d); X/=np.linalg.norm(X,axis=1)[:,None]
    X*=np.random.rand(N,1)**(1/d)
    X=np.vstack([X, np.eye(d), -np.eye(d)])
    Hs=[h for F in itertools.combinations(P,d) if (h:=hyperplane(F))]
    D=np.min(np.abs(np.array([X@u-m for u,m in Hs])),axis=0)
    return D.max(), Hs

def test(P,d):
    K=math.comb(len(P),d)
    eps,Hs=rho(P,d,200000)
    V=np.random.randn(200000,d); V/=np.linalg.norm(V,axis=1)[:,None]
    U=np.array([u for u,_ in Hs]); S=np.abs(V@U.T).sum(1); i=S.argmax(); v=V[i]
    for vv in (v,-v):
        g=[1-abs(u@vv) for u in U]+[1.0]*(K-len(Hs))
        print(f"d={d} n={len(P)} K={K} indep={len(Hs)} eps~{eps:.4f} maxS*eps~{S[i]*eps:.4f} "
              f"sum_gamma={sum(g):.4f} K-1/eps={K-1/eps:.4f} ok={sum(g)<=K-1/eps+1e-9}")

for n in (3,4,6):
    P=[tuple(x) for x in np.random.randn(n,2)/3]; test(P,2)
P=[(0,0,0),(0.3,0,0),(0.6,0,0),(0,0.5,0),(0,0,0.5),(0.2,-0.4,0.1)]; test(P,3)
# exact identity sum_F gamma_F = K - sum_indep cos psi, with rational cosines
cos=[Fraction(3,5),Fraction(0),Fraction(1),Fraction(7,9)]; ndep=3; K=len(cos)+ndep
assert sum(1-c for c in cos)+ndep == K-sum(cos); print("exact identity ok")
