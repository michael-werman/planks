# FLOATING POINT: more candidate rules in the six-arc formulation (see six_points.py)
import numpy as np
from scipy.optimize import minimize
from six_points import fval, mids, norm
def best_on_arc(a,k,n=2001):
    th=np.r_[0,np.cumsum(a)[:-1]]
    xs=th[k]+np.linspace(0,a[k],n); return max(fval(a,x) for x in xs)
def rule_pair_mid(a):
    s=[a[k]+a[k+3] for k in range(3)]; k=int(np.argmax(s)); j=k if a[k]>=a[k+3] else k+3
    return fval(a,mids(a)[j])
def rule_pair_bestarc(a):
    s=[a[k]+a[k+3] for k in range(3)]; k=int(np.argmax(s)); j=k if a[k]>=a[k+3] else k+3
    return best_on_arc(a,j,401)
def rule_pair_both_mid(a):
    s=[a[k]+a[k+3] for k in range(3)]; k=int(np.argmax(s))
    return max(fval(a,mids(a)[k]),fval(a,mids(a)[k+3]))
rng=np.random.default_rng(4)
for name,rule in (('largest pair, midpoint of larger arc',rule_pair_mid),('largest pair, both midpoints',rule_pair_both_mid),('largest pair, best point of larger arc',rule_pair_bestarc)):
    res=[]
    for s in range(1500):
        a=norm(rng.random(6)**rng.choice([1,3,8])); res.append((rule(a),a))
    res.sort(key=lambda t:t[0]); out=[]
    for v,z in res[:5]:
        for _ in range(3):
            o=minimize(lambda z:rule(norm(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
        out.append((o.fun,np.round(np.degrees(norm(z)),3)))
    out.sort(key=lambda t:t[0])
    print('FLOATING POINT rule=%s: random min %.6f; NM min %.9f at arcs(deg) %s'%(name,res[0][0],out[0][0],out[0][1]))
