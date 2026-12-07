# EXACT check of the step "sin phi_* <= theta_M" in Prop flats-constr, for small (j,m,M):
# for many rational v (random + adversarial cell midpoints), min_T sin^2 angle(v, R w_T) <= theta_M^2,
# where w_T ranges over S^i(xi,nu), xi in X^{m-1}, i=0..m-1. Exact rationals.
from fractions import Fraction as Fr
from itertools import product
import random
random.seed(2)

def shift(v, i):  # cyclic shift S^i: (S v)_h = v_{h-1}
    i %= len(v)
    return tuple(v[-i:] + v[:-i]) if i else tuple(v)

def run(j, m, M, trials=400):
    nu = Fr(M**(j+1)-1, 2)
    X = [Fr(k)-nu for k in range(M**(j+1))]
    W = set()
    for i in range(m):
        for xi in product(X, repeat=m-1):
            W.add(shift(list(xi)+[nu], i))
    th2 = Fr(m-1)/(M**(j+1)-1)**2  # theta_M^2
    def sin2(v, w):
        vw = sum(a*b for a,b in zip(v,w)); vv = sum(a*a for a in v); ww = sum(a*a for a in w)
        return 1 - vw*vw/(vv*ww)
    worst = Fr(0)
    vs = []
    for _ in range(trials):
        vs.append([Fr(random.randint(-1000,1000),1000) for _ in range(m)])
    # adversarial: midpoints between grid points in chart coordinates, last coord 1
    mids = [(X[k]+X[k+1])/(2*nu) for k in range(len(X)-1)]
    for p in product(mids[:3]+mids[-3:], repeat=m-1):
        vs.append(list(p)+[Fr(1)])
    for v in vs:
        if all(a == 0 for a in v): continue
        s = min(sin2(v, w) for w in W)
        assert s <= th2, (j,m,M,v)
        worst = max(worst, s)
    return float(worst/th2)

for (j,m,M) in [(1,2,2),(1,2,3),(1,3,2),(2,2,2),(2,3,2),(1,4,2),(3,2,2)]:
    print((j,m,M), "max sampled sin^2/theta^2 (float of exact ratio) =", round(run(j,m,M),4))
print("angle bound: OK")
