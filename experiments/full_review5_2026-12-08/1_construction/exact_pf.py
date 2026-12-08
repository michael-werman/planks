# EXACT check (Fractions, Gaussian rationals): partial-fraction identity eq:pf,
# vanishing moments sum c_k x_k^e = 0 for e<=d-2, and divided-difference weights.
from fractions import Fraction as Fr
import itertools, random
random.seed(1)
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cinv(a):
    n=a[0]**2+a[1]**2; return (a[0]/n, -a[1]/n)
bad=0; tests=0
for d in range(2,8):
    for trial in range(30):
        xs=set()
        while len(xs)<d: xs.add(Fr(random.randint(-50,50),random.randint(1,9)))
        xs=list(xs)
        c=[]
        for k in range(d):
            p=Fr(1)
            for l in range(d):
                if l!=k: p*=xs[k]-xs[l]
            c.append(1/p)
        for e in range(0,d-1):
            if sum(ck*xk**e for ck,xk in zip(c,xs))!=0: bad+=1
        # e=d-1 should be 1 (leading coefficient)
        if sum(ck*xk**(d-1) for ck,xk in zip(c,xs))!=1: bad+=1
        lhs=(Fr(0),Fr(0))
        for ck,xk in zip(c,xs):
            t=cinv((-xk,Fr(1)))
            lhs=(lhs[0]+ck*t[0], lhs[1]+ck*t[1])
        prod=(Fr(1),Fr(0))
        for xk in xs: prod=cmul(prod,(-xk,Fr(1)))
        rhs=cinv(prod)
        if lhs!=rhs: bad+=1
        # |1/(i-x)|^2 = 1/(1+x^2) = sin^2 theta when x=-cot theta
        tests+=1
print("exact pf/moment tests:",tests,"failures:",bad)
