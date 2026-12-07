# FLOATING POINT sanity check (not a certificate): follow the normalisation steps on random
# tetrahedra in B^3 and check the result is a point of D satisfying (F),(N),(O1)-(O3), and that
# the multiset of planes is an orthogonal image of the original (so rho is unchanged).
import numpy as np, itertools
rng=np.random.default_rng(3); tol=1e-9; bad=0
def rand_ball():
    while True:
        v=rng.uniform(-1,1,3)
        if v@v<=1: return v
def planes(V):
    out=[]
    for f in itertools.combinations(range(4),3):
        A,B,C=V[list(f)]; n=np.cross(B-A,C-A); n/=np.linalg.norm(n); out.append((n,n@A,f))
    return out
for trial in range(20000):
    if trial%3==0:   # near-pencil / near-degenerate configurations too
        V=np.array([rand_ball()*rng.uniform(0,1) for _ in range(4)]); V[:,2]*=rng.choice([1,1e-3])
    else: V=np.array([rand_ball() for _ in range(4)])
    pl=[(n,m) for n,m,_ in planes(V)]
    # relabel
    best=min(itertools.combinations(range(4),2), key=lambda ij: abs(pl[ij[0]][0]@pl[ij[1]][0]))
    i1,i2=best; rest=[k for k in range(4) if k not in best]
    if abs(pl[i1][1])<abs(pl[i2][1]): i1,i2=i2,i1
    i3,i4=rest
    if abs(pl[i3][1])<abs(pl[i4][1]): i3,i4=i4,i3
    L=[list(pl[i]) for i in (i1,i2,i3,i4)]
    if L[0][1]<0: L[0]=[-L[0][0],-L[0][1]]
    # rotation sending u1 to e3 (Householder then fix det not needed: O(3) allowed)
    u=L[0][0]; e3=np.array([0,0,1.]); w=u-e3
    R=np.eye(3) if np.linalg.norm(w)<1e-14 else np.eye(3)-2*np.outer(w,w)/(w@w)
    L=[[R@n,m] for n,m in L]
    for k in (1,2,3):
        if L[k][0][2]<0: L[k]=[-L[k][0],-L[k][1]]
    th=np.arctan2(L[1][0][1],L[1][0][0]); c,s_=np.cos(-th),np.sin(-th)
    Rz=np.array([[c,-s_,0],[s_,c,0],[0,0,1]]); L=[[Rz@n,m] for n,m in L]
    if L[2][0][1]<0: L=[[np.array([n[0],-n[1],n[2]]),m] for n,m in L]
    def inv(n): return n[0]/(1+n[2]), n[1]/(1+n[2])
    m=[l[1] for l in L]; a2,b2=inv(L[1][0]); a3,b3=inv(L[2][0]); a4,b4=inv(L[3][0])
    p=[m[0],m[1],m[2],m[3],a2,a3,b3,a4,b4]
    lo=[0,-1,-1,-1,0,-1,0,-1,-1]; hi=[1]*9
    ok = all(lo[i]-tol<=p[i]<=hi[i]+tol for i in range(9)) and abs(b2)<tol
    ok &= np.allclose(L[0][0],e3)
    ok &= a3*a3+b3*b3<=1+tol and a4*a4+b4*b4<=1+tol
    U=[l[0] for l in L]; z=(1-a2*a2)/(1+a2*a2)
    ok &= all(abs(U[i]@U[j])>=z-tol for i in range(4) for j in range(i+1,4))
    ok &= m[0]>=abs(m[1])-tol and abs(m[2])>=abs(m[3])-tol
    # (F): solve each triple, solution within ball
    for T in itertools.combinations(range(4),3):
        A=np.array([U[l] for l in T]); y=np.linalg.solve(A,np.array([m[l] for l in T]))
        ok &= y@y<=1+1e-6
    if not ok: bad+=1
print("floating-point normalisation check: trials 20000, failures", bad)
