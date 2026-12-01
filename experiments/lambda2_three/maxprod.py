# FLOATING POINT: test the conjecture "at a point X of the circle maximising prod_j |X-X_j| (six chord endpoints),
# all three pair products |XX_k||XX_{k+3}| are >= 1", i.e. f(X) >= 1/2.
import numpy as np
from scipy.optimize import minimize
P=np.pi
def pts(b): return 2*np.r_[0,np.cumsum(b)[:-1]]
def pairs(th,x): return np.array([4*abs(np.sin((x-th[j])/2)*np.sin((x-th[j+3])/2)) for j in range(3)])
def argmax_prod(th,n=20000):
    xs=np.linspace(0,2*P,n,endpoint=False)
    lp=np.sum(np.log(np.abs(np.sin((xs[:,None]-th[None,:])/2))+1e-300),axis=1)
    i=np.argmax(lp); x=xs[i]
    # refine by golden section on neighbourhood
    from scipy.optimize import minimize_scalar
    r=minimize_scalar(lambda x:-np.sum(np.log(np.abs(np.sin((x-th)/2))+1e-300)),bounds=(x-2*P/n,x+2*P/n),method='bounded',options=dict(xatol=1e-13))
    return r.x
def F(b):
    th=pts(b); x=argmax_prod(th,4000); return pairs(th,x).min()/2
def normb(z): a=np.abs(z); return P*a/a.sum()
rng=np.random.default_rng(3)
res=sorted(((F(b),b) for b in (normb(rng.random(6)**rng.choice([1,2,4,8])) for _ in range(6000))),key=lambda t:t[0])
print('FLOATING POINT: random min of f(argmax prod) = %.6f at b(deg) %s'%(res[0][0],np.round(np.degrees(res[0][1]),2)))
best=(9,None)
for v,z in res[:6]:
    for _ in range(3):
        o=minimize(lambda z:F(normb(z)),z,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=2000)); z=o.x
    if o.fun<best[0]: best=(o.fun,normb(z))
print('FLOATING POINT: NM min %.9f at b(deg) %s'%(best[0],np.round(np.degrees(best[1]),3)))
