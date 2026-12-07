# FLOATING POINT (exploration only): follow the paper's Normalisation text literally on random tetrahedra in B^3,
# check the result lies in D and satisfies (N), (O1)-(O3), (F).
import numpy as np, itertools
rng=np.random.default_rng(3)
def rand_ball():
    while True:
        x=rng.uniform(-1,1,3)
        if x@x<=1: return x
def inv_st(u):  # u with u3>=0 -> (a,b)
    return u[0]/(1+u[2]), u[1]/(1+u[2])
bad=0
for t in range(5000):
    V=np.array([rand_ball() for _ in range(4)])
    if t%5==0: V=V/np.linalg.norm(V,axis=1)[:,None]          # vertices on the sphere
    U=[];M=[]
    for i in range(4):
        A=np.delete(V,i,axis=0); n=np.cross(A[1]-A[0],A[2]-A[0]); n/=np.linalg.norm(n)
        U.append(n); M.append(n@A[0])
    U=np.array(U); M=np.array(M)
    # relabel
    best=min(itertools.combinations(range(4),2),key=lambda p:abs(U[p[0]]@U[p[1]]))
    rest=[i for i in range(4) if i not in best]
    i1,i2=sorted(best,key=lambda i:-abs(M[i])); i3,i4=sorted(rest,key=lambda i:-abs(M[i]))
    U=U[[i1,i2,i3,i4]]; M=M[[i1,i2,i3,i4]]
    if M[0]<0: U[0]=-U[0]; M[0]=-M[0]
    # rotate u1 to e3 (Householder-free: Rodrigues)
    e3=np.array([0,0,1.]); v=np.cross(U[0],e3); c=U[0]@e3
    if np.linalg.norm(v)<1e-14: R=np.eye(3) if c>0 else np.diag([1,-1,-1])
    else:
        K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); R=np.eye(3)+K+K@K/(1+c)
    U=U@R.T
    for i in (1,2,3):
        if U[i,2]<0: U[i]=-U[i]; M[i]=-M[i]
    ph=np.arctan2(U[1,1],U[1,0]); Rz=np.array([[np.cos(-ph),-np.sin(-ph),0],[np.sin(-ph),np.cos(-ph),0],[0,0,1]])
    U=U@Rz.T
    if U[2,1]<0: U[:,1]=-U[:,1]
    a2,_=inv_st(U[1]); a3,b3=inv_st(U[2]); a4,b4=inv_st(U[3])
    p=np.array([M[0],M[1],M[2],M[3],a2,a3,b3,a4,b4])
    lo=np.array([0,-1,-1,-1,0,-1,0,-1,-1]); hi=np.ones(9); e=1e-9
    ok=np.all(p>=lo-e)&np.all(p<=hi+e)
    ok&= a3*a3+b3*b3<=1+e and a4*a4+b4*b4<=1+e
    c12=(1-a2*a2)/(1+a2*a2)
    ok&= all(abs(U[i]@U[j])>=c12-e for i,j in itertools.combinations(range(4),2))
    ok&= M[0]>=abs(M[1])-e and abs(M[2])>=abs(M[3])-e
    if not ok: bad+=1
print('FLOAT: normalisation failures:',bad,'of 5000')
