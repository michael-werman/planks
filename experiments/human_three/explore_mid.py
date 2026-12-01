# FLOATING POINT exploration: six-point (half-arc) formulation, gap-midpoint rule.
# b_0..b_5 >= 0, sum pi (half-arcs between consecutive chord endpoints X_0..X_5; chord k = X_k X_{k+3}).
# Midpoint of gap j: 2*dist to the three chords:
#  I_j  = cos(b_{j+1}+b_{j+2}) - cos(b_j+b_{j+1}+b_{j+2})
#  II_j = cos(b_{j-1}+b_{j-2}) - cos(b_j+b_{j-1}+b_{j-2})
#  III_j= cos(b_{j-1}-b_{j+1}) - cos(b_{j-1}+b_j+b_{j+1})
# good iff all >= 1/2.
import numpy as np, sys
from scipy.optimize import minimize
def terms(b,j):
    g=lambda i:b[(j+i)%6]
    return np.array([np.cos(g(1)+g(2))-np.cos(g(0)+g(1)+g(2)),
                     np.cos(g(-1)+g(-2))-np.cos(g(0)+g(-1)+g(-2)),
                     np.cos(g(-1)-g(1))-np.cos(g(-1)+g(0)+g(1))])
def F(b): return max(terms(b,j).min() for j in range(6))
def normb(z): a=np.abs(z); return np.pi*a/a.sum()
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    found=[]
    for t in range(4000):
        z=rng.random(6)**rng.choice([1,2,4,8])
        z[rng.random(6)<0.2]=0
        v=F(normb(z))
        if v<0.56: 
            for _ in range(3):
                o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=4000)); z=o.x
            found.append((o.fun,np.round(np.degrees(normb(z)),2)))
    found.sort(key=lambda t:t[0])
    print("FLOATING POINT: min over starts of max_j F_j (should be >= 1/2):",found[0][0] if found else None)
    seen=[]
    for v,b in found:
        key=tuple(b)
        print('%.9f'%v,b)
        if len(seen)>40: break
        seen.append(key)
