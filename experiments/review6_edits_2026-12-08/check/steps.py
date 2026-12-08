# Exact check of each intermediate inequality stated in the proof of Lemma "Six arcs", on normalised t with all t_i<1/3.
from fractions import Fraction as Fr
import random, itertools
def W(t,i): return t[i%6]+t[(i+1)%6]+t[(i+2)%6]
def norm(t):
    s=max(range(6),key=lambda i:W(t,i)); tt=[t[(i+s)%6] for i in range(6)]
    if tt[0]<tt[2]: tt=[tt[(2-i)%6] for i in range(6)]
    return tt
random.seed(2); n=0
def pts():
    for M in (9,12,15,18):
        for c in itertools.combinations(range(M+5),5):
            a=[c[0]]+[c[i]-c[i-1]-1 for i in range(1,5)]+[M+4-c[4]]
            yield [Fr(x,M) for x in a]
    for _ in range(300000):
        a=[random.randint(0,1000) for _ in range(6)]; S=sum(a)
        if S: yield [Fr(x,S) for x in a]
for t in pts():
    if max(t)>=Fr(1,3): continue
    p,q,r,x,y,z=norm(t); h=3*p+2*(y+z)-1; w0=p+q+r
    assert p>=x and p+q>=x+y and w0>=Fr(1,2)>=x+y+z and q+r>=y+z and r>=z
    if q>=p:   # I
        tau=q; assert 3*tau>=w0 and 9*tau<6*tau+1
        assert p+y+z<=q+(q+r) and r<=min(q,r+x)
        assert r+x+y<=p+(p+q)<=2*q+p and p<=min(q,z+p)
    elif h>=0: # II
        assert q+r+x<=3*p and q+r+x<=2*p+y+z
        assert r+x+y<=p+(p+q) and q<=min(p,z+q)
    else:
        assert q+r+x>=2*p+y+z
        w1=q+r+x; assert 1-w1<=w1-p and w1>=Fr(1,2)
        assert q+r>=p+y+z>=x+y+z
        tau=max(q,r); assert 1-p<=2*(q+r)<=4*tau and 6*tau>1 and 3*w0<=3*p+6*tau<6*tau+1
        if q>=r: # III
            assert z+p>=q and r+x+y<=r+(q+r)<=3*q
        else:    # IV
            v=p+q+z; assert v<=2*q+r-y<=3*r and v<=2*q+r+x-p-y<=2*r+x+y and 2*q<=p+r
    n+=1
print("intermediate steps verified on",n,"points")
