# FLOATING POINT: in case B (all half-arcs b_j < pi/3) test the linear sufficient condition
#   S_k: b_k >= pi/6,  2b_k+b_{k+1}+b_{k+2} >= 2pi/3,  2b_k+b_{k-1}+b_{k-2} >= 2pi/3
# and the third product condition (iii): sin(b_k/2+b_{k-1}) sin(b_k/2+b_{k+1}) >= 1/4.
import numpy as np
from scipy.optimize import minimize
P=np.pi
def slackS(b,k):
    g=lambda j:b[(k+j)%6]
    return min(g(0)-P/6, 2*g(0)+g(1)+g(2)-2*P/3, 2*g(0)+g(-1)+g(-2)-2*P/3)
def slack3(b,k):
    g=lambda j:b[(k+j)%6]; return np.sin(g(0)/2+g(-1))*np.sin(g(0)/2+g(1))-0.25
def caseB(z):
    # map R^6 -> simplex with all b < pi/3 : project by clipping+renormalising, penalise outside
    a=np.abs(z); b=P*a/a.sum(); return b
def F(z,with3):
    b=caseB(z)
    if b.max()>=P/3: return 1.0+ (b.max()-P/3)   # outside case B: not relevant
    return max(min(slackS(b,k), slack3(b,k) if with3 else 9) for k in range(6))
rng=np.random.default_rng(11)
for with3 in (False,True):
    best=(9,None); vals=[]
    for s in range(40000):
        z=rng.random(6)**rng.choice([1,2,4]); v=F(z,with3); vals.append(v)
        if v<best[0]: best=(v,z)
    z=best[1]
    for _ in range(6):
        o=minimize(lambda z:F(z,with3),z,method='Nelder-Mead',options=dict(xatol=1e-13,fatol=1e-15,maxiter=4000)); z=o.x
    print('FLOATING POINT with (iii)=%s: random min of max_k slack %.6f; NM %.3e at b(deg)=%s'%(with3,best[0],o.fun,np.round(np.degrees(caseB(z)),4)))
