# FLOATING POINT. Exact characterisation (derived in NOTES.md) of "some point of the gap arc k is good":
# half-arcs b_j (sum pi), T_j=b_j+b_{j+1}+b_{j+2}, E(l)=(l-arccos(1/2+cos l))/2 on [pi/3,pi], e_j=E(T_j).
# gap k good  <=>  T_{k-2},T_{k-1},T_k >= pi/3 and
#   (1) e_k+e_{k-2} <= b_k, (3) e_k+e_{k-1} <= b_k+b_{k+1}, (8) e_{k-2}+e_{k-1} <= b_{k-1}+b_k.
# Cross-checked here against brute force over the gap (fine grid of sigma).
import numpy as np
P=np.pi
def E(l): return (l-np.arccos(np.clip(0.5+np.cos(l),-1,1)))/2 if l>=P/3 else np.inf
def T(b,j): return b[j%6]+b[(j+1)%6]+b[(j+2)%6]
def slacks(b,k):
    e=lambda j:E(T(b,j)); g=lambda j:b[(k+j)%6]
    return np.array([g(0)-e(k)-e(k-2), g(0)+g(1)-e(k)-e(k-1), g(-1)+g(0)-e(k-2)-e(k-1)])
def gap_good(b,k): return slacks(b,k).min()>=0
def brute(b,k,n=4001):
    th=2*np.r_[0,np.cumsum(b)[:-1]]   # full angles of X_1..X_6
    xs=th[k]+np.linspace(0,2*b[k],n); best=-9
    for x in xs:
        v=min(2*abs(np.sin((x-th[j])/2)*np.sin((x-th[j+3])/2)) for j in range(3))
        best=max(best,v)
    return best
if __name__=='__main__':
    rng=np.random.default_rng(2); bad=0; N=3000
    for _ in range(N):
        a=rng.random(6)**rng.choice([1,2,4]); b=P*a/a.sum(); k=rng.integers(6)
        g=gap_good(b,k); v=brute(b,k)
        if g and v<0.5-1e-9: bad+=1; print('pred good, brute',v,b,k)
        if (not g) and v>0.5+1e-6: bad+=1; print('pred bad, brute',v,b,k,slacks(b,k))
    print('FLOATING POINT cross-check of gap criterion vs brute force on %d random (b,k): %d disagreements (tolerance 1e-6)'%(N,bad))
