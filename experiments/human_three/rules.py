# FLOATING POINT: test selection rules for the exact gap criterion.
import numpy as np
from exact_gap import *
from scipy.optimize import minimize
def sig(b,i):
    q=Q(b,i); return q-rho(q)
def e1(b,k): return 2*b[k%6]-sig(b,k)-sig(b,k-2)
rules={
 'argmax b':lambda b:int(np.argmax(b)),
 'argmax E1 slack':lambda b:int(np.argmax([e1(b,k) for k in range(6)])),
 'argmax b_k-1+2b_k+b_k+1':lambda b:int(np.argmax([b[k-1]+2*b[k]+b[(k+1)%6] for k in range(6)])),
 'argmax min(Q_k-2,Q_k)':lambda b:int(np.argmax([min(Q(b,k-2),Q(b,k)) for k in range(6)])),
 'argmax Q_k-2+Q_k':lambda b:int(np.argmax([Q(b,k-2)+Q(b,k) for k in range(6)])),
}
rng=np.random.default_rng(5)
for name,r in rules.items():
    f=lambda b,r=r: slack(b,r(b))
    worst=(9,None)
    for t in range(20000):
        z=rng.random(6)**rng.choice([1,2,4,8]); z[rng.random(6)<0.15]=0
        b=normb(z); v=f(b)
        if v<worst[0]: worst=(v,b)
    print('FLOATING POINT rule %-28s worst slack %.4f at b(deg)=%s'%(name,worst[0],np.round(np.degrees(worst[1]),1)))
