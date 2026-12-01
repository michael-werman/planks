# FLOATING POINT: midpoint of arc k, half-arcs b_1..b_6 (b_k = a_k/2, sum pi).  At the midpoint X of arc k,
# 2*dist to the three lines are
#   P1 = 4 sin(b_k/2) sin(b_k/2 + b_{k+1}+b_{k+2}),  P2 = 4 sin(b_k/2) sin(b_k/2 + b_{k-1}+b_{k-2}),
#   P3 = 4 sin(b_k/2 + b_{k-1}) sin(b_k/2 + b_{k+1}).
import numpy as np
from scipy.optimize import minimize
def midP(b,k):
    b=np.asarray(b); g=lambda j:b[(k+j)%6]; x=g(0)/2
    return np.array([4*np.sin(x)*np.sin(x+g(1)+g(2)),4*np.sin(x)*np.sin(x+g(-1)+g(-2)),4*np.sin(x+g(-1))*np.sin(x+g(1))])
def mid_f(b,k): return midP(b,k).min()/2
def normb(z): a=np.abs(z); return np.pi*a/a.sum()
rules={
 'max b_k':lambda b:int(np.argmax(b)),
 'max b_{k-1}+2b_k+b_{k+1}':lambda b:int(np.argmax([b[k-1]+2*b[k]+b[(k+1)%6] for k in range(6)])),
 'max b_{k-1}+3b_k+b_{k+1}':lambda b:int(np.argmax([b[k-1]+3*b[k]+b[(k+1)%6] for k in range(6)])),
 'max min(T+,T-)':lambda b:int(np.argmax([min(2*b[k]+b[(k+1)%6]+b[(k+2)%6],2*b[k]+b[k-1]+b[k-2]) for k in range(6)])),
 'best (oracle)':None}
if __name__=="__main__":
    rng=np.random.default_rng(7)
    for name,r in rules.items():
        F=(lambda b: max(mid_f(b,k) for k in range(6))) if r is None else (lambda b,r=r: mid_f(b,r(b)))
        res=sorted(((F(b),b) for b in (normb(rng.random(6)**rng.choice([1,2,4,8])) for _ in range(20000))),key=lambda t:t[0])
        best=(9,None)
        for v,z in res[:6]:
            for _ in range(3):
                o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
            if o.fun<best[0]: best=(o.fun,normb(z))
        print('FLOATING POINT %-28s random min %.5f  NM min %.9f at b(deg)=%s'%(name,res[0][0],best[0],np.round(np.degrees(best[1]),3)))
