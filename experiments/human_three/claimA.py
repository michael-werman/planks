# FLOATING POINT: region all Q_i in [pi/3,2pi/3] (all caps nonempty). Test: does the E1-argmax gap pass?
import numpy as np
from exact_gap import P, rho, Q, normb, slack
def sig(b,i):
    q=Q(b,i); return q-rho(q)
rng=np.random.default_rng(2); n=0; worst=(9,None); worstE1=(9,None)
for t in range(400000):
    z=rng.random(6)**rng.choice([1,2,3]); z[rng.random(6)<0.1]=0; b=normb(z)
    if min(Q(b,i) for i in range(6))<P/3: continue
    n+=1
    e1=[2*b[k]-sig(b,k)-sig(b,k-2) for k in range(6)]
    k=int(np.argmax(e1)); v=slack(b,k)
    if v<worst[0]: worst=(v,b)
    if max(e1)<worstE1[0]: worstE1=(max(e1),b)
print('FLOATING POINT samples in region:',n)
print('worst slack of E1-argmax gap: %.5f at b(deg)=%s'%(worst[0],np.round(np.degrees(worst[1]),2)))
print('min of max E1 slack: %.5f at b(deg)=%s'%(worstE1[0],np.round(np.degrees(worstE1[1]),2)))
