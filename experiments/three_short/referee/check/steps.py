# EXACT check of every intermediate inequality stated in the common paragraph and the four pieces
import random
from fractions import Fraction as Fr
random.seed(3)
exec(open('cases.py').read().split('cnt=')[0])
fails={}
def chk(name,cond):
    if not cond: fails[name]=fails.get(name,0)+1
for it in range(300000):
    t=rand_t(it%3)
    if max(t)>=Fr(1,3): continue
    p,q,r,x,y,z=normalise(t); h=3*p+2*(y+z)-1
    W=[w([p,q,r,x,y,z],i) for i in range(6)]
    chk('w0>=1/2',W[0]>=Fr(1,2))
    if q>=p:
        tau=q; chk('I tau',tau==max(p,q,r)); chk('I 6tau',6*tau>=1)
        chk('I w1 a',p+y+z<=q+(q+r)); chk('I w1 b',r<=min(q,r+x))
        chk('I w5 a',r+x+y<=p+(p+q)<=2*q+p); chk('I w5 b',p<=min(q,z+p))
    elif h>=0:
        chk('II tau',p==max(p,q,r))
        chk('II w4 a',q+r+x<=3*p); chk('II w4 b',(q+r+x<=2*p+y+z)==(h>=0))
        chk('II w5 a',r+x+y<=p+(p+q)); chk('II w5 b',q<=min(p,z+q))
    else:
        tau=max(q,r)
        chk('h<=0 form',q+r+x>=2*p+y+z); chk('1-w1<=w1-p',p+y+z<=W[1]-p); chk('w1>=1/2',W[1]>=Fr(1,2))
        chk('q+r>=p+y+z>=x+y+z',q+r>=p+y+z>=x+y+z); chk('1-p<=4tau',1-p<=2*(q+r)<=4*tau)
        chk('6tau>1',6*tau>1); chk('3w0<=3p+6tau<6tau+1',3*W[0]<=3*p+6*tau<6*tau+1)
        if q>=r:
            chk('III z+p>=q',z+p>=q); chk('III v',r+x+y<=r+(q+r)<=3*q); chk('III x+y',x+y<=x+y+z<=q+r)
        else:
            v=p+q+z
            chk('IV a',v<=2*q+r-y<=3*r); chk('IV b',v<=2*q+r+x-p-y<=2*r+x+y); chk('IV 2q',2*q<=p+r)
print("failures:",fails)
