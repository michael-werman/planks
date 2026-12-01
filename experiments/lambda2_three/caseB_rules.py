# FLOATING POINT: selection rules restricted to case B (all half-arcs b_j < pi/3); midpoint criterion and gap criterion.
import numpy as np
from scipy.optimize import minimize
from gap_conditions import slacks, T, E, P
from mid_rules import mid_f
def gapval(b,k):
    s=slacks(b,k); return -1.0 if not np.isfinite(s).all() else s.min()
def to_caseB(z):
    a=np.abs(z); b=P*a/a.sum(); return b
def sample(rng):
    while True:
        a=rng.random(6)**rng.choice([1,2,4]); b=P*a/a.sum()
        if b.max()<P/3: return b
alpha=lambda b,k:b[k%6]+b[(k+3)%6]
rules={
 'argmax b_k':lambda b:int(np.argmax(b)),
 'argmax b_k+min(b_{k-1},b_{k+1})':lambda b:int(np.argmax([b[k]+min(b[k-1],b[(k+1)%6]) for k in range(6)])),
 'argmax 2b_k+b_{k-1}+b_{k+1}':lambda b:int(np.argmax([2*b[k]+b[k-1]+b[(k+1)%6] for k in range(6)])),
 'largest angle, larger arc':lambda b:(lambda k:k if b[k]>=b[k+3] else k+3)(int(np.argmax([alpha(b,k) for k in range(3)]))),
}
rng=np.random.default_rng(12)
S=[sample(rng) for _ in range(30000)]
for crit,valf in (('midpoint',lambda b,k:mid_f(b,k)-0.5),('gap',gapval)):
    print('FLOATING POINT oracle (%s) over case-B samples: min %.5f'%(crit,min(max(valf(b,k) for k in range(6)) for b in S[:5000])))
    for name,r in rules.items():
        F=lambda b,r=r: valf(b,r(b)) if b.max()<P/3 else 1.0
        res=sorted(((F(b),b) for b in S),key=lambda t:t[0])
        best=(9,None)
        for v,z in res[:6]:
            for _ in range(3):
                o=minimize(lambda z:F(to_caseB(z)),z,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=3000)); z=o.x
            if o.fun<best[0]: best=(o.fun,to_caseB(z))
        print('  %-9s %-34s sample min %.5f  NM min %.3e at b(deg)=%s'%(crit,name,res[0][0],best[0],np.round(np.degrees(best[1]),3)))
